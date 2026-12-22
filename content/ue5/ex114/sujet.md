# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 114

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 38, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. TALMARÈNE Habitat est l'office public de l'habitat de la communauté d'agglomération de Talmarène, une ville moyenne du centre-est de la France : c'est un établissement public local à caractère industriel et commercial, dont l'origine remonte à 1929. Il est administré par un conseil d'administration où siègent des élus de l'agglomération, des personnalités qualifiées et des représentants des locataires. Bailleur social, il loue 11 000 logements répartis dans 380 résidences, où vivent environ 24 000 habitants, et il les gère depuis son siège et quatre agences de proximité. En 2027, il a quittancé 58 M€ de loyers, relogé 1 100 ménages et achevé la rénovation énergétique de 350 logements. Il emploie 260 collaborateurs, dont 70 gardiens d'immeubles. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « Talmarène Habitat 2032 », adopté par le conseil d'administration en décembre 2027, fixe quatre objectifs. Le premier est de rénover le patrimoine et de réduire les charges énergétiques des locataires. Le deuxième est d'améliorer le service rendu et la proximité, sans laisser de côté les locataires éloignés du numérique. Le troisième est de maîtriser les coûts de gestion et de sécuriser les données et les systèmes. Le quatrième est de conduire un numérique responsable. Le système d'information comprend un progiciel de gestion locative en mode SaaS (contrats de location, quittancement, encaissements, réclamations), un logiciel de gestion des interventions techniques, un outil de gestion du patrimoine, une gestion électronique des documents, un extranet et une application mobile pour les locataires, des tablettes pour les gardiens, un progiciel de gestion intégré pour la comptabilité et les achats, une messagerie et une bureautique en nuage. Les chaufferies collectives et les ascenseurs sont suivis à distance par les plateformes de leurs exploitants. La direction des systèmes d'information compte neuf personnes ; les serveurs, le réseau, les postes de travail et l'assistance aux utilisateurs sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 3,3 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la directrice générale, Mme Laurence BRISSANDRE ; le président du conseil d'administration est M. Alain HAUTBRIAND, vice-président de l'agglomération chargé de l'habitat. La directrice générale vous confie trois travaux : orienter, gouverner et faire évoluer le système d'information (dossier 1) ; organiser, analyser et valoriser les données et piloter les coûts du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de TALMARÈNE Habitat et chiffres clés

TALMARÈNE Habitat est l'office public de l'habitat de la communauté d'agglomération de Talmarène, ville moyenne du centre-est de la France où se trouve son siège. C'est un établissement public local à caractère industriel et commercial, dont l'origine remonte à 1929. Il est administré par un conseil d'administration où siègent des élus de l'agglomération, des personnalités qualifiées et des représentants des locataires ; ce conseil est présidé par M. Alain HAUTBRIAND, vice-président de l'agglomération chargé de l'habitat. L'office est dirigé par Mme Laurence BRISSANDRE, directrice générale, entourée d'un comité de direction ; le directeur (la directrice) des systèmes d'information, en fonction depuis janvier 2028, en est membre et lui est rattaché(e). L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**TALMARÈNE Habitat en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Patrimoine | 11 000 logements dans 380 résidences (immeubles collectifs et quelques maisons individuelles) ; environ 24 000 habitants |
| Implantations | le siège, à Talmarène, et quatre agences de proximité : l'agence des Coteaux, l'agence du Plateau, l'agence des Rives et l'agence des Forges |
| Loyers quittancés | 58 M€ |
| Ménages relogés (nouvelles locations) | 1 100 |
| Logements dont la rénovation énergétique a été achevée | 350 |
| Collaborateurs au 31 décembre 2027 | 260, dont 70 gardiens d'immeubles |
| Direction des systèmes d'information (DSI) | 9 personnes, au siège |
| Dépenses du système d'information | environ 3,3 M€ |

**Le système d'information en quelques lignes**

- **Les applications** : un progiciel de gestion locative en mode SaaS, édité par BAILORNE (contrats de location, quittancement, encaissements, réclamations) ; un logiciel de gestion des interventions techniques, du même éditeur, dont un module mobile équipe les tablettes des gardiens ; un outil de gestion du patrimoine ; une gestion électronique des documents ; un extranet et une application mobile pour les locataires ; un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ; une messagerie et une bureautique en nuage.
- **Les systèmes techniques des bâtiments** : les chaufferies collectives et les ascenseurs sont suivis à distance par les plateformes de leurs exploitants.
- **L'exploitation** : les serveurs, le réseau, les postes de travail et l'assistance aux utilisateurs sont confiés à l'entreprise de services du numérique (ESN) TRÉVANSYS.

**Le plan « Talmarène Habitat 2032 » (décembre 2027)**

1. Rénover le patrimoine et réduire les charges énergétiques des locataires.
2. Améliorer le service rendu et la proximité, sans laisser de côté les locataires éloignés du numérique.
3. Maîtriser les coûts de gestion et sécuriser les données et les systèmes.
4. Conduire un numérique responsable.

### ANNEXE 3.1 – L'audit de la régularisation des charges (synthèse des constats de Mme Héloïse MARCHEVAL, auditrice interne, février 2028)

**A. Le processus**

Chaque mois, les locataires paient avec leur loyer une provision pour les charges récupérables (chauffage collectif, eau, entretien des parties communes, ascenseurs). Chaque année, le service des charges du siège (quatre gestionnaires et leur responsable) répartit entre les logements de chaque résidence les charges réelles de l'année précédente, environ 14 M€ pour 2026, les compare aux provisions payées et envoie à chaque ménage un décompte de régularisation, qui se traduit par un complément à payer ou par un remboursement. Le calendrier interne prévoit l'envoi des décomptes en juin.

| Étape | Qui | Outil |
|---|---|---|
| Factures des fournisseurs d'énergie et d'eau et des entreprises d'entretien | direction administrative et financière | PGI |
| Relevés des compteurs d'eau et de chaleur des logements (environ 8 000 logements équipés) | l'exploitant des chaufferies, qui les transmet chaque année au service des charges par courriel, dans un fichier tableur | tableur |
| Import des relevés et des montants des charges, par résidence | service des charges | progiciel de gestion locative |
| Clés de répartition de chaque résidence (surface, nombre de logements desservis, consommation relevée) | service des charges | progiciel de gestion locative |
| Calcul et envoi des décomptes | service des charges | progiciel de gestion locative, imprimeur |
| Traitement des réclamations des locataires | agences et service des charges | progiciel de gestion locative |

**B. Les constats de l'auditrice interne**

- **Les relevés** : environ 3 % des relevés importés, soit environ 240 logements, ne se rapprochent d'aucun logement du progiciel (compteur remplacé, logement renuméroté après des travaux). Les gestionnaires les rattachent à la main, sans trace de la correction ; à défaut, la consommation est estimée.
- **Les totaux** : le total des charges réparties entre les logements n'est jamais rapproché du total des factures enregistrées dans le PGI.
- **Les clés de répartition** : six personnes peuvent les modifier dans le progiciel (les quatre gestionnaires, leur responsable et un développeur de la DSI), sans validation par une autre personne et sans que le progiciel garde trace des modifications. En 2027, la clé d'une résidence a été modifiée pendant le calcul ; personne ne sait par qui.
- **Le calendrier** : les décomptes de la régularisation de 2026 ont été envoyés en septembre 2027, avec trois mois de retard ; deux gestionnaires ont passé l'été à corriger les rapprochements.
- **Les réclamations** : environ 900 réclamations ont porté sur la régularisation de 2026, contre environ 500 sur celle de 2025 ; environ un tiers ont donné lieu à un nouveau décompte.
- **Le stockage** : les fichiers des relevés (nom du locataire, logement, consommation), conservés depuis 2016, sont rangés sur un espace partagé du réseau ouvert à tous les salariés du siège et des agences.
- **La transmission à l'exploitant** : chaque année, le service des charges adresse par courriel à l'exploitant des chaufferies la liste des locataires (nom, adresse, numéro du logement, téléphone) pour organiser les relevés. Aucun document écrit ne fixe l'usage que l'exploitant peut faire de ces données, leur protection ni leur suppression.
- **L'avis de la déléguée à la protection des données** : « Le registre des traitements décrit la gestion locative, mais ni les relevés des compteurs ni leur échange avec l'exploitant. Aucune durée de conservation des relevés n'a été fixée. »

Aucune règle de récupération des charges n'est à analyser ; aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

### ANNEXE 3.2 – Une proposition de registre partagé (présentation de PREUVALIS, jeune pousse, et réactions, janvier 2028)

**A. La proposition de PREUVALIS**

- **Un carnet numérique partagé du logement** : PREUVALIS, jeune pousse créée en 2025, propose d'inscrire dans un registre distribué les diagnostics techniques et les interventions de chaque logement (date, nature, équipement concerné, entreprise). Le registre serait partagé entre TALMARÈNE Habitat, trois autres bailleurs sociaux de la région qui ont manifesté leur intérêt, les entreprises de maintenance et les locataires. Les entreprises inscriraient elles-mêmes leurs interventions depuis leur téléphone ; les locataires consulteraient l'historique de leur logement.
- **Le fonctionnement annoncé** : chaque bailleur membre et PREUVALIS exploiteraient un nœud du registre ; chaque inscription serait horodatée, chaînée aux précédentes et impossible à modifier ensuite ; elle serait validée par les nœuds des participants, tous identifiés, sans calcul intensif : selon PREUVALIS, la consommation d'énergie du registre serait faible.
- **Des jetons de récompense** : les locataires dont la consommation d'eau ou de chauffage baisse d'une année sur l'autre recevraient des jetons, échangeables contre des réductions chez des commerçants partenaires du quartier ou, à partir de 2029, contre des cryptoactifs sur une plateforme d'échange partenaire de PREUVALIS, dont le statut n'est pas précisé.
- **Les arguments de PREUVALIS** : « Plus aucune contestation sur les interventions : la preuve est inviolable. » « Les locataires deviennent acteurs de leurs économies d'énergie. »

**B. La situation actuelle**

- Les interventions, environ 35 000 par an, sont enregistrées dans le logiciel de gestion des interventions par le centre d'appels et par les techniciens ; les entreprises signalent la fin de leurs interventions par courriel.
- Environ 400 interventions par an sont contestées par les locataires, qui affirment que l'entreprise n'est pas venue ou que la panne persiste.
- Les autres bailleurs de la région utilisent chacun leur propre logiciel ; aucun n'échange aujourd'hui de données d'interventions avec TALMARÈNE Habitat.

**C. Les réactions**

- **Mme Sylvie ORDANCHE, directrice de la clientèle** : « Beaucoup de nos locataires ont des revenus modestes. Je ne veux pas que l'office les pousse vers des cryptoactifs. »
- **M. Régis CALMONTEIL, directeur du patrimoine** : « Si les entreprises inscrivent elles-mêmes leurs interventions, qui vérifie qu'elles ont été faites ? »
- **La déléguée à la protection des données** : « Une intervention dans un logement renseigne sur le ménage qui y vit. Que devient cette donnée quand il déménage ? »

Aucun développement et aucun chiffrage du projet ne sont attendus ; aucun jeton n'est à classer dans une catégorie juridique.

### ANNEXE 3.3 – Le quittancement mensuel (note de Mme Isabelle VALPRÉAU, directrice administrative et financière, et de Mme Sylvie ORDANCHE, directrice de la clientèle, février 2028)

**A. Le calendrier d'un mois**

| Date | Étape | Outil |
|---|---|---|
| du 20 au 25 du mois précédent | calcul des loyers et des provisions de charges du mois ; prise en compte des nouveaux contrats et des départs | progiciel de gestion locative |
| le 1er | avis d'échéance mis en ligne sur l'extranet et l'application ; fichier des avis papier transmis à l'imprimeur | progiciel, extranet |
| le 3, avant midi | fichier des prélèvements remis à la banque de l'office, au plus tard deux jours ouvrés avant l'échéance ; il ne peut être produit que par le progiciel | progiciel |
| le 5 | prélèvements sur les comptes des locataires | banque |
| du 1er au 10 | paiements par carte sur l'extranet et l'application ; virements ; chèques et espèces à l'accueil des agences | extranet, progiciel |
| chaque nuit | rapprochement des paiements reçus avec les comptes des locataires ; envoi des montants quittancés et encaissés au PGI | progiciel, PGI |
| le 10 | paiement des échéances des emprunts de l'office, environ 1,5 M€ | banque |
| le 15 | relances automatiques des locataires en impayé (SMS et courriers), environ 1 200 ménages par mois | progiciel |
| tout le mois | consultation du compte des locataires par le centre d'appels, les agences et les gardiens ; enregistrement des réclamations ; signature des nouveaux contrats (environ 90 par mois) | progiciel |

**B. Les chiffres d'un mois ordinaire (sommes rondes)**

| Donnée | Valeur |
|---|---|
| Loyers et charges quittancés | environ 4,8 M€ |
| Prélèvements (environ 5 800 ménages) | 55 %, soit environ 2,6 M€ |
| Cartes sur l'extranet et l'application | 20 %, soit environ 1,0 M€ |
| Virements | 15 %, soit environ 0,7 M€ |
| Chèques et espèces à l'accueil des agences | 10 %, soit environ 0,5 M€ |
| Appels reçus par le centre d'appels | environ 280 par jour ouvré, environ 500 par jour du 1er au 6 du mois |
| Nouveaux contrats signés du 1er au 6 du mois | une vingtaine |

**C. Le scénario étudié par le comité de direction**

- **L'hypothèse** : une panne de l'hébergement de BAILORNE rend le progiciel de gestion locative indisponible du 1er au 6 du mois, soit six jours ; il revient le 7 au matin avec toutes les données enregistrées avant la panne. L'extranet et l'application, qui lisent les comptes dans le progiciel, sont indisponibles pendant la même durée ; le logiciel des interventions reste disponible.
- **Le centre d'appels** estime qu'il recevrait environ 1 500 appels par jour pendant la panne.
- **Aujourd'hui** : l'office ne conserve aucune copie des données du progiciel ; aucune procédure de fonctionnement en mode dégradé n'existe ; le contrat de BAILORNE engage l'éditeur sur un taux de disponibilité mensuel, mais ne fixe ni durée maximale de rétablissement ni restitution d'une copie des données en cas de panne.
- **Mme Isabelle VALPRÉAU** : « En début janvier, ce scénario tomberait pendant la préparation des comptes annuels : les loyers quittancés, les paiements et les impayés de décembre servent à arrêter les créances sur les locataires au 31 décembre. »

Additions simples seulement ; aucune écriture, aucune règle comptable et aucun plan de continuité complet ne sont attendus.

### ANNEXE 3.4 – Les systèmes techniques des bâtiments (état des lieux de M. Régis CALMONTEIL, directeur du patrimoine, et de la DSI, février 2028)

**A. Les systèmes connectés**

| Système | Exploité par | Ce qui est connecté | Accès à distance |
|---|---|---|---|
| Télégestion des 120 chaufferies collectives | l'exploitant des chaufferies (contrat de 2021 à 2029) | automates de régulation de chaque chaufferie, reliés à la plateforme de l'exploitant par une liaison mobile ; alarmes de panne | une quarantaine de techniciens de l'exploitant se connectent avec un compte unique, dont le mot de passe n'a pas changé depuis 2021 ; l'exploitant installe à distance les mises à jour du logiciel de régulation, sans en informer l'office |
| Télésurveillance de plus de 200 ascenseurs | l'exploitant des ascenseurs | boîtiers de téléalarme des cabines (appel des personnes bloquées) et de signalement des pannes | techniciens de l'exploitant ; le même code d'accès protège les boîtiers de tous les ascenseurs |
| Agences des Rives et des Forges | — | installées au rez-de-chaussée de résidences, ces deux agences abritent les automates de la chaufferie et les boîtiers des ascenseurs de leur résidence, raccordés au même réseau que les postes de travail de l'agence | personne ne sait qui s'y connecte |
| Capteurs d'humidité et de température (envisagés) | une jeune pousse | un essai est en cours dans 200 logements ; une généralisation à plusieurs milliers de logements est envisagée ; les mesures seraient transmises à la plateforme de la jeune pousse | — |

**B. La nuit du vendredi 15 au samedi 16 janvier 2027**

À 22 h, l'exploitant des chaufferies installe à distance une mise à jour du logiciel de régulation sur les chaufferies de l'agence du Plateau. La chaufferie d'une résidence de 180 logements s'arrête : les locataires restent sans chauffage ni eau chaude jusqu'à 8 h, par une température extérieure de − 8 °C. L'astreinte de l'office est alertée vers 1 h par les appels des locataires ; l'exploitant ne parvient pas à revenir à distance à la version précédente et dépêche un technicien au petit matin. Aucune analyse commune des causes n'a été menée.

**C. Les constats**

- TALMARÈNE Habitat n'a aucune politique de sécurité du système d'information écrite, et personne n'est désigné comme responsable de la sécurité.
- Il n'existe aucune liste des systèmes dont l'arrêt mettrait en cause le service aux locataires ou leur sécurité.
- La DSI estime que « les chaufferies et les ascenseurs relèvent du patrimoine » ; la direction du patrimoine, que « le numérique relève de la DSI ». TRÉVANSYS, qui exploite le réseau de l'office, ignore ce qui est raccordé dans les deux agences.
- Les contrats des deux exploitants ne disent rien des accès à distance, des mises à jour, de la sécurité ni de l'information de l'office en cas d'incident.
- **Mme Laurence BRISSANDRE, directrice générale** : « Une nuit sans chauffage en hiver, c'est pour moi un incident aussi grave qu'une fuite de données. »

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus ; aucun assujettissement n'est à déterminer.

### ANNEXE 3.5 – Le numérique de TALMARÈNE Habitat (constats de la DSI et témoignages, février 2028)

**A. Les constats de la DSI**

| Élément | Situation |
|---|---|
| Extranet et application des locataires (développés en 2016) | page d'accueil de l'extranet d'environ 6 Mo, avec une vidéo de présentation en lecture automatique et un carrousel de photographies ; note EcoIndex de la page d'accueil, mesurée par la DSI : F ; application d'environ 150 Mo à télécharger, mise à jour chaque mois, qui ne fonctionne plus sur les téléphones de plus de cinq ans ; selon l'enquête de satisfaction de 2027, environ un tiers des locataires interrogés utilisent un téléphone de plus de cinq ans |
| Tablettes des 70 gardiens | renouvelées toutes ensemble tous les trois ans ; les tablettes reprises sont détruites par un recycleur ; une quinzaine d'écrans cassés chaque année sont remplacés par des tablettes neuves, faute de réparation prévue |
| 300 postes de travail | renouvelés tous les quatre ans par TRÉVANSYS, comme le prévoit son contrat ; deux écrans par poste au siège |
| Serveurs | 35 serveurs physiques exploités par TRÉVANSYS : 27 dans la salle informatique du siège, climatisée jour et nuit, et 8 dans les agences (deux par agence, pour les fichiers et les impressions) ; ceux des agences des Rives et des Forges sont utilisés en moyenne à environ 10 % de leur capacité ; au siège, une dizaine de serveurs n'hébergent chacun qu'une application ancienne ou peu utilisée |
| Impressions | environ 1,5 million de pages par an au siège et dans les agences ; 110 imprimantes individuelles et 12 copieurs partagés ; impression en couleur et sur une seule face par défaut ; des documents imprimés et jamais retirés s'accumulent chaque semaine près des copieurs |

L'office ne mesure pas l'empreinte environnementale de son numérique et ses achats informatiques ne comportent aucun critère environnemental.

**B. Témoignages**

- **Mme Josiane PELLEVRAT, représentante des locataires au conseil d'administration** : « Beaucoup d'entre nous ont un vieux téléphone : l'application ne s'ouvre plus, alors on vient à l'agence pour un simple avis d'échéance. »
- **Un gardien** : « Ma tablette marche très bien ; on va pourtant me la changer en juin. »
- **Une assistante d'agence** : « Nous avons chacune notre imprimante, mais les dossiers finissent dans la gestion électronique des documents. »

Aucun calcul d'empreinte, aucune analyse de coûts et aucun chiffre d'étude nationale ne sont attendus.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des locataires, des demandeurs et des salariés sont des données personnelles ; elles sont collectées pour une finalité déterminée, limitées à ce qui est nécessaire, exactes, conservées pendant une durée définie et protégées par des mesures de sécurité appropriées ; le responsable du traitement tient un registre des traitements et encadre par un contrat écrit les prestataires qui traitent des données pour son compte ; aucune analyse juridique n'est attendue |
| Cryptoactifs | Règlement (UE) 2023/1114 du 31 mai 2023 (MiCA), applicable depuis le 30 décembre 2024 | le règlement encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les prestataires de services sur cryptoactifs (conservation, échange, plateforme de négociation…), qui doivent être agréés ; depuis le 2 juillet 2026, seuls les prestataires agréés selon ce règlement peuvent exercer en France ; les cryptoactifs uniques et non fongibles en sont exclus ; aucune analyse juridique n'est attendue |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques), dont des mesures relatives aux fournisseurs, à la gestion des accès et à la gestion des incidents |
| Appréciation des risques numériques | EBIOS Risk Manager, version 1.5 (2024), méthode publiée par l'Agence nationale de la sécurité des systèmes d'information | méthode d'appréciation et de traitement des risques numériques en cinq ateliers, qui prend en compte l'écosystème de l'organisation (parties prenantes, prestataires) |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…) : vérifier l'utilité d'un service, le dimensionner au juste besoin, le rendre utilisable sur des équipements anciens |
| Performance environnementale d'une page web | EcoIndex, outil en ligne du Collectif Conception Numérique Responsable | note de A (meilleure) à G (moins bonne) d'une page web, calculée à partir de sa complexité, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui ne mesure pas l'empreinte complète d'un service |

### Travail à faire

La régularisation des charges est en retard et contestée, une jeune pousse propose un registre partagé et des jetons de récompense, une panne du progiciel de gestion locative en début de mois paralyserait le quittancement, les chaufferies et les ascenseurs connectés échappent à toute politique de sécurité, et le numérique de l'office est lourd pour les locataires comme pour l'environnement. Mme BRISSANDRE vous demande d'auditer, de sécuriser et de rendre durable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les critères d'audit de la régularisation des charges (2,5 points)**

Après avoir défini un critère d'audit, évaluez, à partir des annexes 3.1 et 3.6, le processus de régularisation des charges au regard de quatre critères de performance et de conformité : la fiabilité, l'efficacité, la sécurité et la conformité au RGPD. Pour chaque critère, formulez une appréciation justifiée par un constat de l'annexe, puis une recommandation.

Aucune règle de récupération des charges, aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – Le carnet numérique partagé et les jetons de PREUVALIS (1,5 point)**

Appréciez, à partir des annexes 3.2 et 3.6, les opportunités et les risques du carnet numérique partagé et des jetons de récompense proposés par PREUVALIS, y compris leur consommation d'énergie ; situez la proposition au regard du règlement MiCA et de la norme ISO 22739, en principe ; puis recommandez la suite à lui donner.

Aucun développement n'est attendu et aucun jeton n'est à classer dans une catégorie juridique. Aucune règle fiscale et aucune règle des comptes ne sont attendues.

**3.3 – L'analyse d'impact d'une panne du progiciel en début de mois (3 points)**

Après avoir défini l'analyse d'impact sur l'activité, conduisez, à partir de l'annexe 3.3, l'analyse d'impact de l'indisponibilité du progiciel de gestion locative sur les processus, sur la continuité du service rendu aux locataires et sur les états financiers, en distinguant une indisponibilité d'une journée (le 1er du mois) et une indisponibilité de six jours (du 1er au 6). Déduisez-en la durée maximale d'interruption admissible en début de mois, puis proposez trois mesures organisationnelles ou contractuelles qui réduiraient l'impact d'une telle panne.

Aucune écriture, aucune règle comptable et aucun plan de continuité complet ne sont attendus ; la gouvernance de la relation avec l'éditeur n'est pas à traiter.

**3.4 – Une politique de sécurité qui couvre les chaufferies et les ascenseurs (3 points)**

Après avoir défini la politique de sécurité du système d'information et la résilience organisationnelle, proposez, à partir des annexes 3.4 et 3.6, une politique de sécurité du système d'information de TALMARÈNE Habitat étendue aux systèmes techniques connectés des bâtiments : ses principes, son périmètre, ses dispositions de résilience organisationnelle, la gouvernance des systèmes critiques avec les deux exploitants (rôles, engagements attendus, instances) et son pilotage, que vous illustrerez par un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune architecture du réseau et aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

**3.5 – Les bonnes pratiques Green IT (3 points)**

Après avoir défini le Green IT, proposez, à partir des annexes 3.5 et 3.6, quatre bonnes pratiques Green IT pour TALMARÈNE Habitat, une par domaine (écoconception de l'extranet et de l'application, mutualisation des serveurs, cycle de vie des tablettes et des postes, impressions), chacune avec son effet attendu et une limite, puis désignez, en la justifiant, la pratique par laquelle vous commenceriez.

Aucun calcul d'empreinte, aucune analyse de coûts et aucun chiffre d'étude nationale ne sont attendus.
