# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 98

**DOSSIER 2 – ORGANISER ET ANALYSER LES DONNÉES DES CLIENTS ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 33, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2028. ESCAVELLE est une banque coopérative régionale, société anonyme coopérative à capital variable agréée comme établissement de crédit, fondée en 1924 à Brécival, une ville moyenne de l'ouest de la France. Ses 140 000 sociétaires, des clients qui détiennent une part de son capital, élisent son conseil d'administration. Elle sert 320 000 clients, particuliers, professionnels, agriculteurs et associations, dans 58 agences réparties sur quatre départements, par un centre de relation client à distance et par sa banque en ligne. En 2027, elle a réalisé un produit net bancaire de 190 M€ et employé 820 salariés. Depuis 2015, son système d'information bancaire est fourni par NOVELLAN, groupement d'intérêt économique qu'elle a créé avec quatre autres banques coopératives régionales. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Proches et engagés 2032 », adopté par le conseil d'administration en mars 2028, fixe quatre objectifs. Le premier est de rester la banque de proximité de son territoire, avec des conseillers disponibles et des parcours numériques complets. Le deuxième est d'accompagner les clients dans leurs nouveaux usages (paiements, épargne, cryptoactifs) en les protégeant. Le troisième est de reprendre la maîtrise de son système d'information face au groupement et de renforcer sa résilience opérationnelle. Le quatrième est de disposer d'un système d'information sobre et responsable, fidèle aux valeurs coopératives. NOVELLAN fournit, depuis ses deux centres de données, le socle bancaire (comptes, paiements, crédits), la banque en ligne et l'application mobile, et le poste de travail des conseillers. ESCAVELLE exploite elle-même un outil d'instruction des crédits immobiliers développé en interne en 2012, une gestion électronique des documents, la téléphonie et l'outil de suivi des demandes du centre de relation client, loués en ligne, un intranet et de nombreux tableurs.

Vous êtes directeur (directrice) du numérique et des opérations bancaires depuis mars 2028, membre du comité de direction et rattaché(e) au directeur général, M. Édouard VAULDRAC ; la présidente du conseil d'administration est Mme Odile QUIBERAND et la directrice des systèmes d'information est Mme Nadège ORSEMBAUT. Le directeur général vous confie trois travaux : aligner et gouverner le système d'information de la banque (dossier 1) ; organiser et analyser les données des clients et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ESCAVELLE et chiffres clés

ESCAVELLE est une banque coopérative régionale indépendante, société anonyme coopérative à capital variable agréée comme établissement de crédit, fondée en 1924 à Brécival, ville moyenne de l'ouest de la France, où se trouve son siège. Ses 140 000 sociétaires, des clients qui détiennent une part de son capital, élisent son conseil d'administration, présidé par Mme Odile QUIBERAND. La banque est dirigée par M. Édouard VAULDRAC, directeur général ; le directeur (la directrice) du numérique et des opérations bancaires, en fonction depuis mars 2028, est membre du comité de direction et rattaché(e) au directeur général. En 2015, ESCAVELLE a créé avec quatre autres banques coopératives régionales NOVELLAN, groupement d'intérêt économique informatique qui fournit leur système d'information bancaire aux cinq banques membres et le leur facture. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**ESCAVELLE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Clients | 320 000, dont environ 290 000 particuliers et 30 000 professionnels, agriculteurs et associations |
| Sociétaires | 140 000 |
| Réseau d'agences | 58 agences réparties sur quatre départements ; fréquentation en baisse d'environ 30 % depuis 2022 |
| Centre de relation client à distance | 60 conseillers |
| Banque en ligne | 65 % des clients particuliers actifs utilisent l'application mobile au moins une fois par mois ; 80 % des opérations courantes (consultations, virements) sont faites en ligne |
| Produit net bancaire | 190 M€ |
| Salariés au 31 décembre 2027 | 820, dont environ 520 en agences, 60 au centre de relation client et 240 au siège |
| Direction des systèmes d'information (DSI) | 45 personnes, au siège, dirigées par Mme Nadège ORSEMBAUT |
| Dépenses du système d'information | environ 38 M€, dont 24 M€ facturés par NOVELLAN |

**Le système d'information en quelques lignes**

- **Fourni par NOVELLAN**, depuis ses deux centres de données, aux cinq banques membres : le socle bancaire (tenue des comptes, paiements, crédits), la banque en ligne et l'application mobile, le poste de travail des conseillers.
- **Exploité par ESCAVELLE** : un outil d'instruction des crédits immobiliers développé en interne en 2012 ; une gestion électronique des documents ; la téléphonie et l'outil de suivi des demandes du centre de relation client, loués en ligne (SaaS) ; un intranet ; de nombreux tableurs ; une petite salle informatique au siège.

**Le plan « Proches et engagés 2032 » (mars 2028)**

1. Rester la banque de proximité de son territoire, avec des conseillers disponibles et des parcours numériques complets.
2. Accompagner les clients dans leurs nouveaux usages (paiements, épargne, cryptoactifs) en les protégeant.
3. Reprendre la maîtrise de son système d'information face au groupement et renforcer sa résilience opérationnelle.
4. Disposer d'un système d'information sobre et responsable, fidèle aux valeurs coopératives.

### ANNEXE 2.1 – Le dossier de crédit immobilier (note de M. Loïc FARANDEL, directeur des crédits, et parcours d'un dossier, octobre 2028)

**A. Note du directeur des crédits**

- **Les volumes** : ESCAVELLE instruit environ 9 000 dossiers de crédit immobilier par an. 40 % lui sont apportés par une quinzaine de cabinets de courtage, qui envoient chaque dossier par courriel sous la forme d'un fichier PDF d'une quarantaine de pages (demande, situation de l'emprunteur, plan de financement, pièces justificatives) ; l'agence le découpe, range les pièces dans la gestion électronique des documents et ressaisit les données.
- **Les saisies** : les données d'un même dossier (emprunteurs, projet, montant, durée, taux, garanties) sont saisies trois fois, et quatre quand le client choisit l'assurance emprunteur proposée par la banque : par le conseiller dans le poste de travail des conseillers, par le service des crédits dans l'outil d'instruction de 2012, par le service des crédits sur le site extranet de l'assureur partenaire, puis, après l'accord, par le back-office dans le socle bancaire de NOVELLAN pour la mise en place du prêt. L'outil d'instruction, maintenu par deux développeurs de la DSI, n'échange aucune donnée avec les autres applications.
- **Les identifiants** : aucun identifiant n'est commun au dossier. Le poste des conseillers attribue un numéro de demande, l'outil d'instruction un numéro d'instruction, le socle un numéro de prêt, l'assureur un numéro d'adhésion ; chaque courtier a sa propre référence. Pour retrouver un dossier, on cherche le nom de l'emprunteur dans chaque outil.
- **Les divergences** : en septembre 2028, le service des crédits a contrôlé 200 dossiers mis en place dans l'année. 50 présentent au moins une différence entre l'outil d'instruction et le socle : le montant du prêt (20 dossiers), la durée (15 dossiers), le type ou le montant de la garantie (25 dossiers) ; certains en cumulent plusieurs. La plupart viennent d'une modification du plan de financement reportée dans un outil et oubliée dans l'autre.
- **Les notaires** : avant la signature de l'acte de vente, le notaire doit savoir si les fonds seront disponibles, pour quel montant et à quelle date. Les études notariales le demandent par courriel aux agences et au service des crédits : environ 600 courriels par mois, auxquels on répond après avoir consulté deux ou trois outils.
- **Les clients et les courtiers** : ni les uns ni les autres ne savent où en est un dossier ; ils appellent l'agence, qui appelle le service des crédits. Le délai moyen entre la demande complète et l'accord de la banque est de six semaines ; selon plusieurs courtiers, d'autres banques donnent leur réponse en trois semaines.
- **L'avis de M. FARANDEL** : « Nous ne manquons pas de données, nous en avons trop, et en plusieurs exemplaires qui ne disent pas la même chose. Personne ne sait laquelle fait foi. »

La réglementation du crédit immobilier n'est pas à analyser : seules les données du dossier et leur circulation sont en cause.

**B. Le parcours d'un dossier de crédit immobilier aujourd'hui (schéma simplifié)**

| Étape | Acteur | Outil | Saisie des données du dossier | Identifiant utilisé |
|---|---|---|---|---|
| 1. Demande | client en agence, ou courtier (fichier PDF par courriel) | poste de travail des conseillers (NOVELLAN) ; pièces dans la gestion électronique des documents | 1re saisie, par le conseiller | numéro de demande ; référence du courtier |
| 2. Instruction et décision | service des crédits | outil d'instruction des crédits immobiliers (ESCAVELLE, 2012) | 2e saisie | numéro d'instruction |
| 3. Assurance emprunteur | service des crédits, pour l'assureur partenaire | site extranet de l'assureur | 3e saisie (si le client choisit cette assurance) | numéro d'adhésion |
| 4. Mise en place du prêt | back-office | socle bancaire (NOVELLAN) | dernière saisie (3e, ou 4e avec l'assurance) | numéro de prêt |
| 5. Signature et versement des fonds | étude notariale | courriels à l'agence et au service des crédits | aucune : questions et réponses en texte libre | nom de l'emprunteur |

### ANNEXE 2.2 – Les départs de clients (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et extrait du rapport mensuel, octobre 2028)

**A. Note de la directrice du marché des particuliers**

- **Le constat** : selon le rapport mensuel, les clôtures de comptes des clients particuliers sont passées de 4 % des clients actifs en 2026 à 6 % sur les douze derniers mois. « Je ne sais pas qui part, ni pourquoi, ni ce que nous aurions pu faire. »
- **Les sources disponibles** :

| Source | Outil | Contenu | Accès |
|---|---|---|---|
| Clôtures de comptes | socle bancaire (NOVELLAN) | date, numéro de client, compte clôturé, motif dans un champ libre facultatif | extraction mensuelle demandée à NOVELLAN |
| Contacts avec les conseillers | poste de travail des conseillers (NOVELLAN) | rendez-vous, appels, notes des conseillers | extraction à la demande |
| Usage de l'application | application mobile (NOVELLAN) | nombre de connexions par client et par mois | fichier mensuel |
| Demandes et réclamations | outil de suivi des demandes du centre de relation client (loué en ligne) | catégorie, date, statut ; client repéré par son nom et sa date de naissance | export manuel |
| Satisfaction | tableur de la direction du marché des particuliers | notes sur 10 et commentaires d'environ 8 000 répondants par an, repérés par leur adresse électronique | fichier partagé |

- **Trois défauts du rapport mensuel** :
  1. *Les comptes joints* : le rapport compte une ligne par titulaire de chaque compte clôturé, sans vérifier si ce titulaire reste client par un autre compte ; un compte joint clôturé compte donc deux départs, même quand ses titulaires gardent un compte à la banque. Environ un tiers des clôtures concernent un compte joint.
  2. *Le motif de départ* : le champ du motif est facultatif et libre ; il est vide dans 60 % des clôtures.
  3. *Le « client actif »* : trois définitions coexistent. Pour la direction du marché des particuliers, c'est un client dont le compte courant enregistre au moins un mouvement par mois ; pour le contrôle de gestion, un client qui détient au moins un produit ; pour NOVELLAN, un client qui s'est connecté à l'application au moins une fois dans les 90 derniers jours. Selon la définition retenue, ESCAVELLE compte entre 230 000 et 280 000 clients particuliers actifs.
- **La diffusion** : le rapport, un fichier PDF d'une quarantaine de pages, est envoyé le 20 de chaque mois aux 58 directeurs d'agence. Il donne un taux pour la banque et pour chaque agence, sans aucun nom de client : un directeur apprend un départ quand le client est déjà parti. Une enquête interne indique qu'une dizaine de directeurs le lisent.
- **Le souhait** : « Je veux que chaque directeur d'agence sache, chaque mois, combien de clients il a perdus et pourquoi, et quels clients montrent des signes de départ, pour que les conseillers les appellent à temps. »

Les sources ne contiennent aucune donnée de santé. Aucun calcul statistique n'est attendu.

**B. Extrait du rapport mensuel de septembre 2028 (clients particuliers)**

| Indicateur | 2026 | 2027 | 12 mois à fin septembre 2028 |
|---|---|---|---|
| Comptes clôturés rapportés aux clients actifs (définition de la direction du marché des particuliers) | 4 % | 5 % | 6 % |
| Part des clôtures sans motif renseigné | 55 % | 60 % | 60 % |

Motifs renseignés sur les douze derniers mois (40 % des clôtures) : déménagement hors du territoire 30 % ; frais jugés trop élevés 25 % ; offre d'une banque en ligne 20 % ; crédit immobilier accordé par une autre banque 15 % ; autres 10 %.

### ANNEXE 2.3 – Que valent nos données ? (extraits du compte rendu du conseil d'administration du 25 septembre 2028 et proposition de NOVELLAN)

**A. Ce que le conseil a entendu**

- **Cinquante ans de données** : ESCAVELLE conserve des données sur ses clients depuis l'informatisation de ses agences en 1978 : comptes, opérations, crédits, contacts, épargne, projets financés. Les historiques de 2000 à 2015 ont été repris par NOVELLAN lors de la migration vers le socle commun.
- **Des données détenues par le groupement** : depuis 2015, les données des comptes, des paiements et des crédits sont conservées dans les centres de données de NOVELLAN. ESCAVELLE n'y a pas d'accès direct ; elle demande des extractions : 40 demandes en 2027, livrées en quatre semaines en moyenne et facturées au total 200 k€.
- **Des archives illisibles** : les archives de l'ancien système (1978 à 1999 : historiques de comptes, contrats de crédit) sont conservées sur des cartouches magnétiques dans la petite salle informatique du siège. Aucun logiciel en service ne lit plus leur format ; le dernier lecteur de cartouches est tombé en panne en 2026.
- **Des copies partout** : la DSI n'a pas d'inventaire des données ; elle estime à plus de 2 000 le nombre de tableurs qui contiennent des données de clients, tirés d'extractions et conservés sur les postes et les espaces partagés.
- **Un avertissement** : en juin 2028, un écho dans la presse régionale (article fictif) a rapporté qu'une banque régionale voisine, sans lien avec NOVELLAN, avait vu les données de 60 000 clients publiées en ligne, à partir d'un fichier d'extraction oublié sur un espace partagé.

**B. La proposition de NOVELLAN (septembre 2028)**

NOVELLAN propose de réunir les données des cinq banques membres pour vendre aux collectivités de leurs territoires (communes, intercommunalités) un **observatoire de l'activité économique locale** : chaque mois, par commune et par secteur, les montants payés par carte dans les commerces, les ouvertures et les fermetures de comptes professionnels, l'évolution des dépôts des entreprises. Les données seraient rendues anonymes par NOVELLAN, agrégées par commune avec au moins dix commerces par case. NOVELLAN exploiterait l'observatoire et en conserverait les résultats ; elle estime les recettes à environ 1 M€ par an au total, partagés entre les cinq banques selon leur apport de données.

**C. Les positions des administrateurs**

- **Mme Odile QUIBERAND, présidente** : « Avant de vendre nos données, sachons ce que nous possédons, et protégeons-le. »
- **Un administrateur, agriculteur** : « Nos données, ce sont les affaires de nos sociétaires. Une banque coopérative ne les vend pas. »
- **Une administratrice, cheffe d'entreprise** : « Nos communes manquent de chiffres pour soutenir le commerce local. Un observatoire servirait le territoire : c'est notre vocation. »
- **M. Édouard VAULDRAC, directeur général** : « Aujourd'hui, nous payons pour accéder à nos propres données, et nous attendons un mois. »

Aucun traitement comptable des données, aucune valorisation financière et aucune analyse juridique ne sont attendus.

### ANNEXE 2.4 – Le coût et la performance du canal numérique (tableaux et note de M. Bastien CORLÉVAN, directeur administratif et financier, octobre 2028)

**A. Les dépenses du système d'information en 2027 (en millions d'euros, sommes rondes)**

| Nature | Montant |
|---|---|
| Socle bancaire et poste de travail des conseillers (NOVELLAN) | 16 |
| Banque en ligne et application mobile (NOVELLAN) | 5 |
| Projets du groupement, quote-part d'ESCAVELLE (NOVELLAN) | 3 |
| DSI interne (45 personnes) | 4 |
| Outils loués en ligne (téléphonie, suivi des demandes, autres logiciels) | 3 |
| Matériel et télécommunications (postes de travail, imprimantes, réseau des agences) | 4 |
| Prestations (maintenance de l'outil d'instruction des crédits, conseil) | 3 |
| **Total** | **38**, dont **24** facturés par NOVELLAN |

**B. Les indicateurs disponibles sur le canal numérique (clients particuliers)**

| Indicateur | 2026 | 2027 |
|---|---|---|
| Part des opérations courantes faites en ligne | 75 % | 80 % |
| Part des souscriptions de produits simples (livrets, cartes, contrats d'assurance) faites entièrement en ligne | 10 % | 12 % |
| Part des parcours de souscription en ligne commencés puis abandonnés avant la fin | 60 % | 65 % |
| Disponibilité de la banque en ligne et de l'application (heures disponibles / heures de l'année) | 99,7 % | 99,5 % |
| Appels reçus par le centre de relation client à propos de l'application, par mois | 6 000 | 8 000 |
| Note moyenne de l'application dans les magasins d'applications (sur 5) | 3,9 | 3,5 |

**C. Note du directeur administratif et financier**

- **Le ratio** : les dépenses du système d'information représentent 20 % du produit net bancaire. Repère sectoriel (valeur pédagogique fictive) : 15 % pour des banques régionales de taille comparable.
- **La structure** : près des deux tiers des dépenses sont facturés par NOVELLAN, selon une clé fixée par le groupement ; la facture de la banque en ligne ne dépend pas de son usage. Les projets (la quote-part des projets du groupement et 1 M€ de projets internes) représentent environ un dixième des dépenses ; le reste fait fonctionner l'existant.
- **Le tableau de bord actuel** : la direction financière suit chaque mois les factures de NOVELLAN, ligne par ligne, comparées à celles de l'année précédente. Aucun indicateur d'usage, de qualité de service ni de résultat n'y figure ; les indicateurs du tableau B sont dispersés entre NOVELLAN, le centre de relation client et la direction du marché des particuliers.
- **Les abandons** : selon NOVELLAN, la moitié des parcours abandonnés le sont à l'étape de l'envoi des pièces justificatives.
- **Les gains non mesurés** : le temps de conseiller libéré par les opérations faites en ligne et la baisse de la fréquentation des agences ne sont mesurés nulle part.

**D. Les positions**

- **M. Bastien CORLÉVAN** : « Vingt pour cent du produit net bancaire, cinq points au-dessus du repère : il faut réduire les dépenses du système d'information. »
- **Mme Nadège ORSEMBAUT, directrice des systèmes d'information** : « Je ne sais dire ni ce que coûte un parcours en ligne, ni ce qu'il rapporte. »
- **Mme Hélène VARSOLIER, directrice du marché des particuliers** : « Chaque parcours abandonné, c'est un client qui appelle ou qui part chez une banque en ligne. »

Aucune analyse d'écarts, aucun coût complet, aucune règle comptable et aucun calcul actualisé ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel des clients, des sociétaires et des salariés sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Anonymisation | autorité de contrôle française, « L'anonymisation de données personnelles », 19 mai 2020 | des données anonymisées ne permettent plus, de façon irréversible, de reconnaître une personne ; des données pseudonymisées (un nom ou un numéro remplacés par un code) restent des données personnelles |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité des données, les métadonnées, les données de référence, l'intégration et l'interopérabilité des données) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |

### Travail à faire

« Proches et engagés 2032 » veut des parcours numériques complets, des conseillers disponibles et un système d'information mieux maîtrisé face au groupement. Or les données d'un dossier de crédit immobilier sont saisies jusqu'à quatre fois sans identifiant commun, la banque ne sait ni qui part ni pourquoi, ses données sont détenues par NOVELLAN et en partie illisibles alors que le groupement propose de les mettre en commun, et la performance du canal numérique n'est pilotée que par les factures. M. VAULDRAC vous demande d'organiser et d'analyser les données des clients et de piloter la performance du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données du dossier de crédit immobilier (4 points)**

Relevez, à partir de l'annexe 2.1, trois défauts de l'organisation des données du dossier de crédit immobilier, puis proposez une organisation de ces données qui en garantisse la cohérence, la qualité et la circulation, ainsi que l'interopérabilité avec les courtiers, l'assureur et les notaires. Vous traiterez l'identifiant et les données de référence du dossier, les règles de cohérence, le rôle des interfaces de programmation (API) et des formats ouverts, et la dimension organisationnelle des échanges. Aucun modèle de données, aucune requête, aucun détail technique des échanges et aucune analyse de la réglementation du crédit ne sont attendus.

**2.2 – Les départs de clients (3 points)**

Décrivez, à partir de l'annexe 2.2, la chaîne de traitement des données à mettre en place pour analyser les départs de clients, de la collecte à la restitution aux directeurs d'agence, en traitant les trois défauts du rapport mensuel. Aucun calcul statistique, aucun développement d'apprentissage automatique et aucun choix d'outil ne sont attendus.

**2.3 – Le patrimoine de données d'ESCAVELLE (2,5 points)**

Appréciez, à partir des annexes 2.3 et 2.5, la valeur d'usage et la valeur d'échange du patrimoine de données d'ESCAVELLE et les quatre risques qui pèsent sur lui (perte, fuite, obsolescence, dépendance), puis proposez trois mesures pour le protéger. Aucun traitement comptable, aucune valorisation financière et aucune analyse juridique ne sont attendus.

**2.4 – Le pilotage de la performance du canal numérique (2,5 points)**

Proposez, à partir de l'annexe 2.4, un dispositif de pilotage de la performance du canal numérique : tirez trois constats sur les coûts et les indicateurs, proposez trois leviers d'optimisation, puis construisez un tableau de bord de trois indicateurs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, qui équilibre les coûts, la performance et la qualité de service. Aucune analyse d'écarts, aucun coût complet et aucun calcul actualisé ne sont attendus.
