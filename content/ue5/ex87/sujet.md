# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 87

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 29, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2028. ARCAVÈNE Ingénierie est une société coopérative de production (SCOP) constituée en société anonyme, créée en 1979 par douze ingénieurs à Brécéval, une métropole du Sud-Est. Ses salariés associés détiennent la majorité du capital et élisent le conseil d'administration. Bureau d'études spécialisé dans les structures et les ouvrages d'art, elle conçoit des ponts, des passerelles, des murs de soutènement et des structures de bâtiments, et elle inspecte et diagnostique des ouvrages existants pour des collectivités, des gestionnaires de réseaux et des promoteurs. En 2027, ARCAVÈNE a réalisé un chiffre d'affaires de 58 M€ sur 2 400 affaires et employé 480 salariés, dont 310 associés, au siège et dans neuf agences. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ARCAVÈNE 2032 », adopté par l'assemblée générale des associés en décembre 2027, fixe quatre objectifs. Le premier est de transmettre les savoirs des soixante ingénieurs seniors qui partiront à la retraite d'ici 2032. Le deuxième est de ramener de 30 % à 15 % la part des affaires dont les heures dépassent le budget. Le troisième est d'offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages, maquettes et rapports d'inspection compris. Le quatrième est de sécuriser le système d'information et d'en réduire l'empreinte environnementale. Le système d'information s'est construit agence par agence : un progiciel de gestion des affaires commun, des logiciels de calcul et de maquette numérique, une application d'inspection sur tablette, des serveurs de fichiers dans chaque agence et de nombreux tableurs.

Vous êtes directeur (directrice) des systèmes d'information d'ARCAVÈNE depuis janvier 2028, chargé(e) de créer une direction des systèmes d'information commune au siège et aux agences. Vous rendez compte à la présidente-directrice générale, Mme Clémence ORTALIVE. Elle vous demande trois travaux : planifier le SI, l'organiser et préserver les savoirs de l'entreprise (dossier 1) ; organiser, analyser et gouverner les données des ouvrages et des affaires (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ARCAVÈNE Ingénierie et chiffres clés

ARCAVÈNE Ingénierie est une société coopérative de production (SCOP) constituée en société anonyme, créée en 1979 par douze ingénieurs à Brécéval, une métropole du Sud-Est. Les salariés associés détiennent la majorité du capital ; chaque associé dispose d'une voix à l'assemblée générale des associés, quel que soit le capital qu'il détient. Le siège est à Brécéval ; les neuf agences, désignées « agence n° 1 » à « agence n° 9 », sont implantées dans le quart sud-est du pays. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les instances**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale des associés | les 310 salariés associés, selon le principe « une personne, une voix » ; elle a adopté le plan « ARCAVÈNE 2032 » en décembre 2027 |
| Conseil d'administration | 12 membres élus par les associés |
| Présidente-directrice générale | Mme Clémence ORTALIVE, ingénieure, élue en 2024 |
| Comité de direction | la présidente-directrice générale ; Mme Hélène CASTRAVEL, directrice technique ; M. Raphaël DORSANGE, directeur des agences ; Mme Sylvie MONTRABEL, directrice administrative et financière ; M. Patrice LORVEZAN, directeur des ressources humaines ; le directeur (la directrice) des systèmes d'information, depuis janvier 2028 |

**Les métiers et les clients**

- **Conception d'ouvrages neufs** : ponts, passerelles et murs de soutènement (études, calculs, plans, maquettes numériques, suivi des travaux).
- **Inspection et diagnostic d'ouvrages existants** : visites, relevés des désordres, rapports d'inspection, diagnostics, projets de réparation.
- **Structures de bâtiments** : calcul et plans des structures de bâtiments.
- **Clients** : des collectivités, des gestionnaires de réseaux (routes, voies ferrées, voies d'eau), des promoteurs et des entreprises.

**L'activité en 2027**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires | 58 M€ |
| Répartition du chiffre d'affaires par activité | conception d'ouvrages neufs 55 % ; inspection et diagnostic d'ouvrages existants 30 % ; structures de bâtiments 15 % |
| Répartition du chiffre d'affaires par client | collectivités 50 % ; gestionnaires de réseaux 30 % ; promoteurs et entreprises 20 % |
| Affaires en cours ou terminées dans l'année | 2 400 |
| Ouvrages inspectés | 1 800 |
| Heures produites | 620 000 |
| Part des affaires dont les heures ont dépassé le budget | 30 % |

**L'effectif au 31/12/2027**

| Donnée | Valeur |
|---|---|
| Salariés | 480, dont 310 associés |
| Ingénieurs et techniciens (projeteurs compris) | 400 |
| Fonctions administratives et de support | 80, dont 12 informaticiens |
| Ingénieurs seniors qui partiront à la retraite d'ici 2032 | 60 |

**L'informatique**

- **Douze informaticiens** : huit au siège ; quatre dans les agences n° 1, n° 3, n° 5 et n° 8, rattachés aux directeurs de ces agences.
- **Un référent informatique volontaire** dans chacune des neuf agences : un ingénieur ou un technicien qui aide ses collègues en plus de son travail.
- **Dépenses du système d'information en 2027** : environ 3 M€, dont près de la moitié en licences de logiciels de calcul et de maquette numérique.

**Le système d'information en quelques lignes**

- **Gestion des affaires** : le progiciel GESTARC, commun depuis 2016 (temps passés, budgets d'heures, facturation, liaison avec la comptabilité).
- **Conception** : des logiciels de calcul de structures et de maquette numérique, sous licences, installés sur des stations graphiques ; deux serveurs de calcul au siège.
- **Inspection** : l'application OUVRASCOPE, sur tablette, développée en 2015 par un prestataire, qui produit les rapports d'inspection.
- **Documents** : un serveur de fichiers au siège et dans chaque agence (plans, notes de calcul, rapports, photos), sans gestion électronique des documents.
- **Bureautique** : messagerie et bureautique en nuage ; de nombreux tableurs d'agence.
- **Infrastructures** : une salle informatique au siège.
- Les agences ont acheté seules une partie de leurs outils.

**Le plan « ARCAVÈNE 2032 » (décembre 2027)**

1. Transmettre les savoirs des 60 ingénieurs seniors qui partiront à la retraite d'ici 2032.
2. Ramener de 30 % à 15 % la part des affaires dont les heures dépassent le budget.
3. Offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages, maquettes et rapports d'inspection compris.
4. Sécuriser le système d'information et en réduire l'empreinte environnementale.

### ANNEXE 3.1 – La saisie des temps et la facturation (demande du conseil d'administration et note de Mme Nadège FONTCLARE, auditrice interne, avril 2028)

**A. La demande du conseil d'administration (extrait du procès-verbal de la séance du 14 mars 2028)**

« Les heures saisies dans GESTARC servent à facturer nos clients et à mesurer les dépassements de budget d'heures, que le plan « ARCAVÈNE 2032 » veut réduire de moitié. Le conseil doit pouvoir s'y fier. Il demande à l'auditrice interne d'auditer la fiabilité de la saisie des temps et de la facturation, au siège et dans les neuf agences, et de lui présenter ses conclusions à sa séance de septembre 2028. »

**B. Le processus, tel que la note de l'auditrice le décrit**

Mme FONTCLARE est auditrice interne, rattachée à la présidente-directrice générale depuis 2025. Toutes les étapes se déroulent dans GESTARC, sauf mention contraire.

| Étape | Qui | Ce qui se passe |
|---|---|---|
| 1. Ouverture de l'affaire | chef de projet | il crée l'affaire et enregistre le budget d'heures de l'offre acceptée par le client ; ce budget peut être modifié ensuite |
| 2. Saisie des temps | chaque salarié | chaque semaine, avant le lundi midi, il saisit ses heures de la semaine écoulée, affaire par affaire |
| 3. Validation des temps | chef de projet | chaque semaine, il valide les heures saisies sur ses affaires |
| 4. Clôture mensuelle | service comptable du siège | le 5 de chaque mois, il clôture le mois précédent : les heures de ce mois ne peuvent plus être modifiées |
| 5. Facturation à l'avancement | chef de projet, puis directeur d'agence | chaque mois, le chef de projet indique l'avancement de chacune de ses affaires, en pourcentage ; GESTARC calcule la facture à partir des honoraires prévus et de ce qui a déjà été facturé ; le directeur d'agence la valide, puis elle est envoyée au client |
| 6. Liaison avec la comptabilité | automatique | chaque nuit, GESTARC transmet les factures validées au logiciel de comptabilité |

Ordres de grandeur en 2027 : 620 000 heures saisies, dont l'essentiel par les 400 ingénieurs et techniciens ; environ 150 chefs de projet ; environ 12 000 factures.

**C. Les constats préalables de l'auditrice (entretiens et sondages, mars et avril 2028)**

- **Des saisies tardives** : en mars 2028, environ 40 % des heures du mois ont été saisies pendant les trois derniers jours ouvrés du mois. Environ un salarié sur deux saisit ses heures en une seule fois, en fin de mois, de mémoire. GESTARC accepte la saisie d'une semaine passée jusqu'à la clôture, sans aucune alerte.
- **Une validation de pure forme** : environ un chef de projet sur trois valide toutes les heures du mois en une seule fois, la veille de la clôture. Dans deux agences, l'assistante de l'agence valide les heures avec le compte du chef de projet, dont elle connaît le mot de passe.
- **Des heures saisies sur une autre affaire** : sur 60 affaires examinées, 9 ont reçu des heures travaillées sur une autre affaire, le plus souvent une affaire du même client dont le budget d'heures était épuisé. Un chef de projet : « On met les heures là où il reste du budget ; au total, ça ne change rien. »
- **Des droits trop larges sur les budgets d'heures** : en plus des chefs de projet, environ 120 salariés, dont des projeteurs et des assistantes, peuvent modifier le budget d'heures de n'importe quelle affaire de leur agence, sans validation. GESTARC ne conserve que le dernier budget enregistré : on ne sait ni qui l'a modifié, ni quand, ni pourquoi.
- **Des factures établies dans un tableur** : les agences n° 6 et n° 9 extraient chaque mois de GESTARC les heures et les avancements, calculent leurs factures dans un tableur, puis les ressaisissent dans GESTARC pour qu'elles partent en comptabilité. En 2027, l'agence n° 9 a facturé deux fois la même situation de travaux à une collectivité, qui l'a signalé ; la facture a été annulée.
- **Une liaison non contrôlée** : personne ne rapproche les factures validées dans GESTARC de celles que reçoit le logiciel de comptabilité. En janvier 2028, après une mise à jour de GESTARC, 14 factures n'ont pas été transmises ; le service comptable ne s'en est aperçu qu'un mois plus tard.

**D. La convention d'évaluation**

L'auditrice qualifie chaque risque de **fort**, **moyen** ou **faible**, selon sa probabilité, appréciée à partir des constats ci-dessus, et selon son effet sur la fiabilité des heures et des factures. Aucune écriture, aucune règle comptable et aucun audit légal ne sont dans le périmètre de la mission.

### ANNEXE 3.2 – Les risques du système d'information (note de M. Damien ESCALDAS, informaticien du siège chargé de la sécurité du système d'information, et proposition de l'éditeur SENTIVÉA, avril 2028)

M. ESCALDAS est l'un des huit informaticiens du siège ; il consacre la moitié de son temps à la sécurité depuis 2025. Le nom de l'éditeur SENTIVÉA est fictif.

**A. Quatre situations relevées**

- **L'IA générative publique** : un relevé des connexions du siège et des agences n° 1 à n° 3, sur une semaine de mars 2028, montre qu'environ 150 salariés ont utilisé des outils d'IA générative publics et gratuits. Selon les entretiens, des ingénieurs y collent des extraits de notes de calcul et des descriptions de plans d'ouvrages de clients pour faire vérifier un calcul, rédiger une partie de rapport ou traduire un document. Les conditions d'utilisation de ces outils prévoient que les textes saisis peuvent servir à améliorer le service. Un ingénieur de l'agence n° 2 : « L'outil m'a proposé une formule de vérification fausse, mais très bien présentée ; je m'en suis aperçu à temps. » ARCAVÈNE n'a fixé aucune règle et n'a formé personne à ces outils.
- **Des logiciels installés sans validation** : l'inventaire des postes de mars 2028 recense environ 250 logiciels différents, dont environ 90 installés par les agences ou par les salariés eux-mêmes, sans avis du siège ; 25 d'entre eux ne reçoivent plus de mises à jour de sécurité. Tous les salariés disposent des droits d'administrateur sur leur poste, « pour pouvoir installer les logiciels de calcul ».
- **Un fournisseur usurpé** : en janvier et en février 2028, le service comptable a reçu trois courriels qui imitaient la signature et le ton d'un bureau d'études de géotechnique sous-traitant d'ARCAVÈNE et demandaient de changer ses coordonnées bancaires. Le deuxième a été accepté sans vérification : un virement de 40 k€ est parti vers un compte frauduleux, et la banque n'en a récupéré que la moitié. Une seule comptable modifie les coordonnées bancaires des fournisseurs et prépare les virements.
- **Un maître d'ouvrage qui demande des garanties** : en avril 2028, la responsable des ouvrages d'art d'un gestionnaire de réseau routier, client depuis vingt ans, a appris par un écho dans la presse locale l'attaque de l'agence n° 4 (annexe 3.3), dont le serveur contenait des plans de ses ouvrages. Elle demande où sont conservés les plans et les rapports de ses ouvrages, qui y accède, comment ils sont protégés et comment elle serait prévenue d'un incident. Elle annonce que ses prochains contrats comporteront un questionnaire de sécurité et l'engagement de la prévenir de tout incident dans les 24 heures.

**B. La proposition de l'éditeur SENTIVÉA**

- **Le principe** : un outil fondé sur l'apprentissage automatique analyse les journaux de connexion des comptes des salariés (messagerie et bureautique en nuage, GESTARC, serveurs de fichiers, accès à distance) et certaines opérations sensibles (modification des coordonnées bancaires d'un fournisseur, modification d'un budget d'heures, copie d'un grand nombre de fichiers). Il apprend le comportement habituel de chaque compte, puis signale les écarts.
- **L'essai** : pendant quatre semaines, en mars 2028, au siège et à l'agence n° 1 (environ 120 comptes), l'outil a émis environ 600 alertes, soit environ 150 par semaine. M. ESCALDAS en a jugé une vingtaine utiles, dont une connexion à la messagerie depuis l'étranger avec le compte d'une assistante, dont le mot de passe avait été volé, et la copie de 15 000 fichiers de plans sur une clé USB par un projeteur, la veille de son départ de l'entreprise. Beaucoup d'alertes signalaient des calculs lancés la nuit par des ingénieurs, des connexions d'inspecteurs depuis des chantiers ou le travail du service comptable les jours de clôture.
- **Les options proposées** : un « score de risque » de chaque salarié, recalculé chaque jour et affiché aux directeurs d'agence ; le blocage automatique de tout compte dont le score dépasse un seuil ; la conservation des journaux pendant cinq ans par l'éditeur, qui se réserve le droit de les utiliser pour améliorer son outil.
- **Les moyens** : personne d'autre que M. ESCALDAS ne traiterait les alertes, aux heures de bureau. « Je ne peux pas traiter seul, à mi-temps, 150 alertes par semaine. »

### ANNEXE 3.3 – Le rançongiciel de l'agence n° 4 (chronologie établie par la DSI et note de Mme Clémence ORTALIVE, présidente-directrice générale, mars 2028)

**A. La chronologie**

| Date | Fait |
|---|---|
| Vendredi 11 février 2028, 22 h 40 | Un attaquant se connecte à distance au serveur de fichiers de l'agence n° 4 avec le compte d'un stagiaire parti en septembre 2027, resté actif et protégé par un simple mot de passe. Il copie une partie des fichiers, puis les chiffre. |
| Lundi 14 février, 7 h 45 | Les salariés de l'agence découvrent que les plans, les notes de calcul et les rapports sont illisibles ; un message réclame une rançon de 120 000 € et menace de publier les fichiers copiés. |
| Lundi 14 février, 9 h 30 | Le référent informatique de l'agence débranche le serveur. Le directeur de l'agence cherche qui prévenir ; il joint le siège à 10 h 15. La présidente-directrice générale est informée à 11 h. |
| Lundi 14 février, 16 h | Un informaticien du siège arrive à l'agence. Le disque de sauvegarde, relié en permanence au serveur, a été chiffré lui aussi. La dernière copie hors ligne est un disque que le directeur de l'agence emporte une fois par trimestre ; elle date du 15 novembre 2027. |
| Mardi 15 février | La présidente-directrice générale refuse de payer la rançon. Personne ne sait si le serveur contenait des données personnelles ; on découvre ensuite qu'il contenait les comptes rendus des entretiens annuels des salariés de l'agence et le fichier des contacts de ses clients. |
| Du 14 au 25 février | Pendant deux semaines, l'agence travaille sans ses plans ni ses notes de calcul. Les ingénieurs reconstituent ce qu'ils peuvent à partir de leurs stations, de leur messagerie et des documents renvoyés par les clients. |
| Lundi 28 février | Le serveur, réinstallé, est restauré à partir de la copie du 15 novembre 2027. Trois mois de travail sont à reconstituer. |

**Bilan au 31 mars 2028** : environ 2 500 heures consacrées à reconstituer les documents ; six affaires livrées en retard ; une offre non remise.

**B. La note de la présidente-directrice générale**

- **Aucune règle commune** : ARCAVÈNE n'a jamais écrit de politique de sécurité du système d'information. La charte informatique date de 2014 ; elle ne parle ni du nuage ni de l'IA, et seul un tiers des salariés l'a signée.
- **Chaque agence ses règles** : les quatre agences qui ont un informaticien sauvegardent leur serveur chaque nuit sur un disque relié au même réseau ; dans quatre des cinq autres, la sauvegarde dépend du directeur d'agence ou du référent informatique, qui copie le serveur « quand il y pense » ; à l'agence n° 4, la cinquième, un disque relié en permanence au serveur et une copie trimestrielle emportée par le directeur. Trois agences autorisent l'accès à distance à leur serveur avec un simple mot de passe. Les comptes des salariés qui partent ne sont fermés que si l'agence prévient le siège.
- **Personne ne décide** : le 14 février, personne ne savait qui décidait de couper le serveur, de prévenir les clients ou de payer la rançon, ni s'il fallait signaler l'incident.
- **Aucun pilotage** : aucun indicateur de sécurité n'est suivi ; aucune revue de la sécurité n'a jamais eu lieu ; le conseil d'administration n'a jamais entendu parler de sécurité avant février 2028. M. ESCALDAS, chargé de la sécurité à mi-temps, rend compte au responsable de l'informatique du siège.
- **Ce que l'activité supporte** : selon la directrice technique, une agence ne peut pas rester plus de deux jours ouvrés sans ses plans et ses notes de calcul, ni perdre plus d'une journée de travail.
- **Les associés** : lors des réunions d'associés de mars 2028, plusieurs associés ont demandé des engagements écrits : « Qu'est-ce que le siège s'engage à faire, et qu'est-ce qu'on attend de nous dans les agences ? » ; « Nous ne voulons pas d'un classeur de règles que personne ne lit. »
- **Le conseil d'administration** : il demande qu'une politique de sécurité du système d'information lui soit soumise pour approbation à sa séance de septembre 2028, puis qu'un point lui soit présenté chaque année.

### ANNEXE 3.4 – Le calcul et l'environnement (note de M. Fabrice MALVEYRAN, responsable de l'informatique du siège, avril 2028)

**A. Les constats**

- **Les serveurs de calcul** : les deux serveurs de calcul du siège, achetés en 2023, sont occupés à environ 90 % de leur capacité la nuit, quand les ingénieurs y lancent leurs calculs longs, et à environ 10 % le jour. Un ingénieur lance souvent une dizaine de variantes complètes d'un tablier pour n'en retenir qu'une, et relance le calcul complet après chaque petite modification. Les ingénieurs demandent un troisième serveur pour 2029, parce que les calculs de nuit ne sont pas toujours terminés le matin.
- **Les stations graphiques** : ARCAVÈNE compte 240 stations graphiques, renouvelées par tiers tous les trois ans, soit environ 80 par an, quel que soit leur état. Les anciennes sont reprises par le fournisseur pour un prix symbolique, sans que l'on sache ce qu'elles deviennent. Un relevé de mars 2028 montre que 90 des 240 stations ne servent qu'à la bureautique, aux tableurs et à la consultation des plans. Les éditeurs des logiciels de calcul et de maquette indiquent que leurs versions actuelles fonctionnent sur des stations de cinq ans.
- **Les maquettes** : les dix serveurs de fichiers du siège et des agences conservent environ 30 To, dont environ 20 To de maquettes numériques. Une version complète d'une maquette de pont pèse de 2 à 5 Go ; les projeteurs enregistrent une version complète à chaque étape, sur leur station et sur le serveur de leur agence, soit en moyenne 25 versions complètes par ouvrage. La direction technique a fixé en 2027 la destruction des versions intermédiaires des maquettes deux ans après la fin de l'affaire, mais rien n'est jamais supprimé. Chaque serveur est copié en entier chaque semaine, et six agences ont acheté des disques supplémentaires en 2027.
- **La mesure** : ARCAVÈNE n'a jamais mesuré la consommation ni l'empreinte environnementale de son numérique ; aucun chiffre n'est disponible.

**B. Les attentes des associés et des clients**

- **Les associés** : la charte des valeurs de la SCOP, adoptée par l'assemblée générale des associés en 2021, engage ARCAVÈNE à « concevoir des ouvrages durables et sobres en matériaux » et à « partager le travail et ses fruits ». Lors des réunions d'associés de mars 2028, un ingénieur : « Nous calculons des ponts pour cent ans et nous changeons nos stations tous les trois ans. » Un projeteur : « Une station trop lente, ce sont des heures perdues à attendre. » Deux associés proposent de donner les stations réformées à des lycées professionnels de la métropole.
- **Les clients publics** : trois collectivités clientes de plus de 50 000 habitants, dont la métropole de Brécéval, ont adopté une stratégie numérique responsable. Lorsqu'elles demandent une offre à un bureau d'études, elles lui demandent désormais de présenter sa politique de numérique responsable. En 2027 et en 2028, ARCAVÈNE n'a rien eu à présenter, et la métropole le lui a fait remarquer.

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les informations relatives aux salariés (comptes, journaux de connexion, comptes rendus d'entretien) et aux contacts des clients sont des données personnelles. Elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; les personnes sont informées des traitements qui les concernent. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est consignée dans un registre et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel. Aucun classement d'un système n'est attendu. | Application générale depuis le 02/08/2026 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques, l'engagement de la direction et l'amélioration continue ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité. | En vigueur |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores ; stratégie numérique responsable des communes et de leurs groupements de plus de 50 000 habitants depuis le 1er janvier 2025. | En vigueur |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |

### Travail à faire

Le plan « ARCAVÈNE 2032 » veut sécuriser le système d'information et en réduire l'empreinte environnementale. Or le conseil d'administration doute de la fiabilité des heures et des factures, les usages de l'IA générative et des logiciels installés par les agences ne sont pas maîtrisés, le rançongiciel de février 2028 a privé l'agence n° 4 de ses plans pendant deux semaines faute de règles communes, et ARCAVÈNE n'a rien à présenter à ses associés ni à ses clients sur son numérique responsable. Mme ORTALIVE vous demande de préparer l'audit de la saisie des temps et de la facturation, d'analyser les risques du système d'information et l'outil d'IA proposé, de proposer la politique de sécurité du système d'information et son pilotage, puis une stratégie du système d'information responsable. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – L'audit de la saisie des temps et de la facturation (2 points)**

Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, la méthodologie de l'audit du processus de saisie des temps et de facturation : la cartographie du processus (étapes, acteurs, applications), l'évaluation des risques de chaque étape, qualifiés de forts, moyens ou faibles selon la convention de l'annexe 3.1 D, puis trois contrôles internes à tester, en précisant pour chacun sa nature et la façon de le tester. Les étapes de la conduite de la mission ne sont pas demandées ; aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – Les risques du système d'information et l'outil d'IA de SENTIVÉA (3,5 points)**

a) Identifiez, à partir de l'annexe 3.2 A, quatre risques du système d'information, formulés chacun comme un événement redouté, en précisant pour chacun ses dimensions réglementaire, éthique et technologique, puis proposez pour chacun un traitement. Le RGPD et l'AI Act ne sont à citer qu'en principe ; aucun essai technique de sécurité et aucun paramétrage ne sont attendus.

b) Appréciez les apports et les limites de l'outil d'IA proposé par SENTIVÉA pour détecter et prévenir les risques, y compris sur le plan éthique au regard des données des salariés, puis indiquez à quelles conditions vous le retiendriez. Aucun classement de l'outil au regard de l'AI Act n'est attendu.

**3.3 – La politique de sécurité du système d'information et son pilotage (3,5 points)**

a) Après avoir défini la politique de sécurité du système d'information et la résilience organisationnelle, proposez, à partir de l'annexe 3.3, la politique de sécurité du système d'information d'ARCAVÈNE : ses principes, son périmètre, les engagements du siège et ceux des agences, et les dispositions de résilience organisationnelle, chacune justifiée par un fait de l'annexe. Aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus ; l'organisation de la DSI n'est pas à traiter.

b) Proposez le pilotage de cette politique : les instances et leur rôle, deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et la revue de la politique.

**3.4 – La stratégie du système d'information responsable (3 points)**

a) Après avoir défini la sobriété numérique et la durabilité du système d'information, proposez, à partir de l'annexe 3.4, trois principes de durabilité et de sobriété de la stratégie du système d'information responsable d'ARCAVÈNE, appliqués respectivement au calcul, aux stations graphiques et aux maquettes, chacun justifié par un fait de l'annexe.

b) Indiquez comment cette stratégie répond aux attentes des associés et à celles des clients publics, puis précisez les exigences en matière de RSE et de performance environnementale qu'elle peut mobiliser, en principe, à partir de l'annexe 3.5. Aucun calcul d'empreinte, aucun chiffrage et aucun cadre de durabilité appliqué à ARCAVÈNE ne sont attendus.
