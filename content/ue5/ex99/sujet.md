# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 99

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – L'audit du centre de relation client (lettre de mission de Mme Odile QUIBERAND, présidente du conseil d'administration, et note de Mme Corinne LAVASTIER, responsable du centre de relation client, octobre 2028)

**A. Extrait de la lettre de mission de la présidente du conseil d'administration au directeur général (lundi 2 octobre 2028)**

« Lors de sa séance du jeudi 28 septembre 2028, le conseil d'administration a décidé de faire auditer le centre de relation client à distance, qui accueillera une part croissante des clients qui ne viennent plus en agence. Mme Laurence PELTAVIN, auditrice interne, conduira cet audit ; le directeur (la directrice) du numérique et des opérations bancaires en proposera les critères. L'audit dira si le centre rend aux clients le service promis, si les chiffres qu'il présente au comité de direction sont fiables, s'il protège les clients contre la fraude et s'il respecte la protection des données personnelles. Son rapport sera présenté au conseil du jeudi 22 février 2029. »

**B. Note de la responsable du centre de relation client**

- **L'activité** : les 60 conseillers du centre répondent du lundi au samedi, de 8 h à 20 h. En 2027, ils ont traité environ un million de contacts : environ 800 000 appels et environ 200 000 messages reçus par la messagerie sécurisée de la banque en ligne. Environ 150 000 contacts par an donnent lieu à une demande à traiter (réclamation, opération à faire, question transmise à une agence ou à un service du siège).
- **L'accueil téléphonique** : selon la téléphonie louée en ligne, 82 % des appels ont été décrochés de janvier à septembre 2028, pour un objectif interne de 90 % ; l'attente moyenne est de trois minutes, mais elle dépasse dix minutes le lundi matin.
- **Le suivi des demandes** : environ deux tiers des demandes sont suivies dans l'outil de suivi des demandes loué en ligne ; le dernier tiers (réclamations complexes, demandes transmises aux agences et au siège) l'est dans des tableurs tenus par chaque équipe, avec leur propre numérotation, sur un disque partagé accessible à tous les salariés du siège. Le rapport mensuel remis au comité de direction annonce que « 95 % des demandes sont traitées en 48 heures » : ce taux est calculé sur les seules demandes de l'outil.
- **Les rappels** : le site de la banque promet « un rappel sous 24 heures » quand un client laisse un message. Le délai de rappel n'est pas mesuré : les conseillers notent les rappels à faire sur papier ou dans un tableur.
- **Les enregistrements** : depuis 2023, tous les appels sont enregistrés, pour former les conseillers et servir de preuve en cas de désaccord avec un client. Ils sont conservés sans limite de durée : environ quatre millions d'enregistrements. Les huit superviseurs les écoutent ; un conseiller peut en obtenir un sur simple demande orale.
- **L'identification des appelants** : un client qui appelle est identifié par son nom et sa date de naissance, sans autre vérification.
- **La fraude** : de janvier à septembre 2028, dans 14 cas, un fraudeur s'est présenté au centre comme un client, avec son nom et sa date de naissance trouvés sur les réseaux sociaux, a fait modifier le numéro de téléphone du client, puis a validé des virements depuis la banque en ligne : environ 0,3 M€ de pertes. Dans la même période, une soixantaine de clients ont été appelés par de faux conseillers qui affichaient le numéro du centre et connaissaient le nom de leur conseiller et leurs dernières demandes ; plusieurs ont communiqué leurs codes. On ignore d'où venaient ces informations.
- **L'outil loué** : la téléphonie et l'outil de suivi des demandes sont loués depuis 2021 auprès d'un même éditeur, choisi par mon prédécesseur. L'éditeur écrit que les données et les enregistrements sont « hébergés en Europe » et que son équipe d'assistance est installée hors de l'Union européenne. Le contrat ne précise ni le pays d'hébergement ni les accès de l'équipe d'assistance aux données.
- **L'avis de la déléguée à la protection des données, Mme Agnès FOURVELIN** : « Le registre des traitements mentionne la gestion de la relation client à distance, mais ni l'enregistrement des appels ni les tableurs des équipes. Aucune durée de conservation n'est fixée. Je n'ai jamais vu le contrat de l'éditeur. »

### ANNEXE 3.2 – Des clients qui veulent des cryptoactifs (note de Mme Hélène VARSOLIER, directrice du marché des particuliers, et options étudiées, octobre 2028)

**A. Note de la directrice du marché des particuliers**

- **Les virements vers les plateformes** : en 2027, environ 7 000 clients particuliers ont viré au total environ 35 M€ vers des plateformes de cryptoactifs, deux fois plus qu'en 2025 ; 70 % de ces clients ont moins de 40 ans.
- **Les fraudes** : la banque a reçu en 2027 une quarantaine de réclamations de clients qui avaient viré des fonds à de fausses plateformes promettant des rendements élevés ; environ 1 M€ ont été perdus.
- **Les conseillers** : ils sont de plus en plus souvent interrogés sur les cryptoactifs et ne savent pas répondre.

**B. Les trois options étudiées**

| Option | Contenu |
|---|---|
| 1. Refuser et prévenir | aucune offre de cryptoactifs ; information des clients sur les risques (volatilité, fausses plateformes) et sur la manière de vérifier qu'un prestataire est agréé, dans l'application, en agence et lors des assemblées de sociétaires ; formation des conseillers |
| 2. Proposer l'offre de KRYVALE en marque blanche | KRYVALE, prestataire de services sur cryptoactifs agréé dans un autre État membre de l'Union européenne, propose l'achat, la vente et la conservation d'une vingtaine de cryptoactifs depuis l'application d'ESCAVELLE, aux couleurs de la banque ; KRYVALE conserve les cryptoactifs et les clés des clients ; ESCAVELLE perçoit une partie des frais et peut plafonner le montant investi par client ; plusieurs des cryptoactifs proposés reposent sur une validation par preuve de travail ; mise en service six mois après l'adaptation de l'application par NOVELLAN, que deux autres banques du groupement souhaitent aussi |
| 3. Proposer une offre propre avec NOVELLAN | ESCAVELLE fournirait elle-même l'achat, la vente et la conservation des cryptoactifs ; NOVELLAN développerait la plateforme et la conservation des clés dans ses centres de données ; ESCAVELLE choisirait les cryptoactifs proposés, par exemple les seuls cryptoactifs validés par preuve d'enjeu ; environ deux ans de projet ; aucune compétence dans ce domaine aujourd'hui, ni à la DSI ni chez NOVELLAN |

**C. Les positions**

- **Mme Odile QUIBERAND, présidente du conseil d'administration** : « Une banque coopérative doit-elle proposer des placements aussi spéculatifs ? Et que consomment ces cryptoactifs ? »
- **Un administrateur, agriculteur** : « Si nous ne le faisons pas, nos jeunes clients le feront ailleurs, et parfois chez n'importe qui. »
- **Mme Nadège ORSEMBAUT, directrice des systèmes d'information** : « Une offre propre, c'est deux ans de travail sur un métier que personne ne connaît, ni chez nous ni chez NOVELLAN. »
- **M. Thibault MERANDOT, responsable de la sécurité du système d'information** : « Celui qui garde les clés garde le risque. »

### ANNEXE 3.3 – La panne du jeudi 14 septembre 2028 (chronologie et note de M. Thibault MERANDOT, responsable de la sécurité du système d'information, octobre 2028)

**A. Chronologie**

| Heure | Événement |
|---|---|
| 6 h | NOVELLAN met en service une mise à jour de la banque en ligne et du module des virements, installée en même temps dans ses deux centres de données, pour les cinq banques membres |
| 7 h | La banque en ligne, l'application et les virements deviennent indisponibles pour les clients des cinq banques |
| 7 h 30 | Premiers messages de clients mécontents sur les réseaux sociaux |
| 8 h | Le centre de relation client ouvre et sature aussitôt : ses conseillers apprennent la panne par les clients |
| 8 h 45 | La chargée de communication d'ESCAVELLE, alertée par les réseaux sociaux, prévient la DSI ; NOVELLAN n'a encore informé aucune banque |
| 10 h 30 | Premier message de NOVELLAN aux banques membres : « incident en cours d'analyse » |
| 11 h à 12 h | NOVELLAN rouvre partiellement le service : pendant une heure, environ 1 500 clients d'ESCAVELLE qui se connectent voient les soldes et les dernières opérations d'autres clients de la banque ; NOVELLAN coupe de nouveau le service à 12 h |
| 16 h | NOVELLAN réinstalle la version précédente : retour à la normale, après neuf heures d'indisponibilité |

**B. Les conséquences**

- Environ 20 000 virements de clients d'ESCAVELLE ont été exécutés le lendemain.
- Le centre de relation client a reçu environ 12 000 appels, contre environ 3 000 un jeudi habituel ; les agences ont été très fréquentées ; environ 1 500 réclamations ont été enregistrées dans les dix jours.
- La panne a eu un écho dans la presse régionale.
- Le directeur général a appris l'exposition des données le vendredi 15 septembre au soir, par le message d'un client ; la déléguée à la protection des données en a été informée le lundi 18 septembre.

**C. Note du responsable de la sécurité du système d'information**

- **Les incidents** : ESCAVELLE n'a aucune procédure interne de gestion ni de déclaration des incidents. Le 14 septembre, personne n'était chargé d'apprécier la gravité de la panne, d'alerter la direction générale, de prévenir la déléguée à la protection des données ou d'informer l'autorité de surveillance de la banque : chacun a attendu NOVELLAN.
- **Les prestataires** : la DSI tient une liste de ses contrats informatiques, sans indiquer les fonctions de la banque qui dépendent de chacun. L'éditeur de la téléphonie et de l'outil de suivi des demandes, le prestataire de maintenance de la gestion électronique des documents et celui des automates de retrait n'y figurent pas.
- **NOVELLAN** : la convention de services signée en 2015 avec le groupement ne prévoit ni délai d'information des banques membres en cas d'incident, ni participation des banques aux essais des mises à jour.
- **La sécurité de l'information** : en 2026, la DSI a lancé un projet de système de management de la sécurité de l'information inspiré d'ISO/IEC 27001:2022. Une politique et un périmètre ont été rédigés ; aucune appréciation des risques ni aucun plan de traitement n'ont été faits, aucun responsable n'a été désigné, et le projet n'a jamais été présenté au comité de direction.
- **M. Édouard VAULDRAC, directeur général** : « Je ne veux plus apprendre une panne par les réseaux sociaux, ni une fuite de données le lendemain. »

### ANNEXE 3.4 – Continuité et surveillance (note de M. Thibault MERANDOT, responsable de la sécurité du système d'information, et extrait du plan de continuité de 2019, octobre 2028)

**A. Note du responsable de la sécurité du système d'information**

- **Le centre de supervision de NOVELLAN** : NOVELLAN exploite un centre de supervision de la sécurité, ouvert jour et nuit, qui surveille le socle bancaire, la banque en ligne et l'application, et le poste de travail des conseillers des cinq banques. Il ne surveille aucun des outils exploités par ESCAVELLE. Il adresse chaque mois à la DSI un rapport d'une quarantaine de pages ; aucune alerte n'est transmise en temps réel à la banque, et personne ne sait qui, chez nous, la recevrait.
- **Les outils propres** : l'outil d'instruction des crédits immobiliers et la gestion électronique des documents, installés dans la salle informatique du siège, produisent des journaux de connexion conservés trente jours, que personne n'examine ; la gestion électronique des documents n'enregistre pas les consultations des documents. Les journaux de la téléphonie et de l'outil de suivi des demandes ne sont disponibles que sur demande à l'éditeur. En juin 2028, un technicien a découvert par hasard que le compte du prestataire de maintenance de la gestion électronique des documents se connectait la nuit depuis trois mois, sans aucune intervention prévue.
- **Les moyens** : personne, à la DSI, n'est chargé de la surveillance de la sécurité ; ESCAVELLE n'a pas les moyens d'ouvrir seule un centre de supervision jour et nuit.
- **La reprise chez NOVELLAN** : une fois par an, NOVELLAN essaie de basculer ses services d'un centre de données vers l'autre, à son seul niveau : aucune banque membre n'y participe ni ne vérifie ensuite ses propres parcours, et le compte rendu tient en deux lignes. Le 14 septembre, la bascule n'aurait servi à rien : la mise à jour défaillante était installée dans les deux centres.
- **Les crises** : aucun exercice de crise n'a été organisé depuis 2021.

**B. Extrait du plan de continuité de 2019**

| Situation | Mesure prévue en 2019 | Constat en octobre 2028 |
|---|---|---|
| Arrêt du socle bancaire ou du réseau | les agences poursuivent leur activité sur leurs postes, sans réseau, avec la liste des soldes imprimée chaque soir | depuis 2023, le poste de travail des conseillers est fourni par NOVELLAN depuis ses centres de données : sans réseau, il ne fonctionne pas ; la liste des soldes n'est plus imprimée |
| Arrêt de l'outil d'instruction des crédits immobiliers | redémarrage sur le serveur de secours de la salle informatique | aucune durée maximale d'interruption ni perte de données admissible fixée ; sauvegarde chaque nuit, jamais restaurée pour essai ; environ 9 000 dossiers de crédit immobilier instruits par an, soit environ 35 par jour ouvré ; clients et courtiers attendent une réponse rapide |
| Arrêt de la téléphonie du centre de relation client | non prévu (téléphonie louée en ligne depuis 2021) | aucune durée ni perte admissible fixée ; environ 3 000 appels par jour d'ouverture, dont des clients qui signalent une fraude ou la perte de leur carte |
| Arrêt de la gestion électronique des documents | non prévu | aucune durée ni perte admissible fixée ; sauvegarde chaque semaine ; environ 5 000 documents numérisés chaque jour en agence (pièces justificatives des dossiers de crédit, contrats signés), dont les pièces remises par les clients, qui leur sont rendues après numérisation |
| Crise | cellule de crise de neuf personnes | six des neuf personnes ont quitté la banque ; aucun exercice depuis 2021 |

### ANNEXE 3.5 – Un système d'information plus sobre (note de M. Romain ESTRELLAC, responsable de la responsabilité sociétale, et inventaire des équipements, octobre 2028)

**A. Note du responsable de la responsabilité sociétale**

- **La demande du conseil d'administration** : le quatrième objectif de « Proches et engagés 2032 » demande un système d'information sobre et responsable ; les administrateurs veulent une sobriété « fidèle aux valeurs coopératives », qui ne se limite pas à un affichage.
- **Les mesures** : la banque ne mesure aujourd'hui aucune empreinte de son système d'information ; aucun chiffre n'est demandé à ce stade.
- **NOVELLAN** : l'application mobile et le poste de travail des conseillers sont fournis par NOVELLAN aux cinq banques ; toute évolution de l'application se décide entre elles.
- **Mme Odile QUIBERAND, présidente du conseil d'administration** : « Nous conseillons à nos sociétaires de faire durer leurs équipements ; nous changeons les nôtres tous les quatre ans. »
- **Un administrateur** : « Éteindre les écrans la nuit, c'est bien ; mais est-ce cela, la sobriété ? »
- **Une directrice d'agence** : « Des clients âgés me disent que l'application ne marche plus sur leur téléphone. Ils reviennent au guichet pour un simple virement. »

**B. Inventaire des équipements et des usages (octobre 2028)**

| Élément | Quantité | Pratique actuelle |
|---|---|---|
| Postes fixes des agences et du siège | environ 800, avec deux écrans chacun | renouvelés tous les quatre ans, par lots complets ; les anciens postes sont remis à un collecteur de déchets électroniques, sans réemploi |
| Ordinateurs portables | environ 300 | renouvelés tous les quatre ans |
| Automates de retrait et de dépôt | une centaine, dans les agences et dans une vingtaine de communes sans agence | allumés jour et nuit, avec un écran d'accueil animé en permanence ; remplacement de tout le parc prévu en 2029 |
| Impressions | environ 6 millions de pages par an | contrats imprimés pour signature en agence ; relevés de compte envoyés sur papier à environ 40 % des clients particuliers, sans qu'ils l'aient choisi ; environ 400 imprimantes individuelles dans les bureaux des agences |
| Application mobile fournie par NOVELLAN | utilisée chaque mois par 65 % des clients particuliers actifs | environ 300 Mo à télécharger ; mise à jour chaque semaine ; vidéo en page d'accueil ; ne fonctionne plus sur les téléphones de plus de cinq ans |
| Salle informatique du siège | aménagée en 2006 | une trentaine de serveurs physiques, dont environ un tiers peu ou pas utilisés ; climatisation d'origine ; elle héberge l'outil d'instruction des crédits immobiliers, la gestion électronique des documents et l'intranet |

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Résilience opérationnelle numérique du secteur financier | Règlement (UE) 2022/2554 du 14 décembre 2022 (DORA), applicable depuis le 17 janvier 2025, sans transposition | ESCAVELLE, établissement de crédit, relève de ce règlement ; son assujettissement n'est pas à discuter. Le règlement impose cinq ensembles d'exigences : la gestion du risque lié aux technologies de l'information et de la communication ; la gestion, la classification et la notification à l'autorité compétente des incidents majeurs liés à ces technologies ; des tests de résilience opérationnelle numérique ; la gestion des risques liés aux prestataires tiers de services informatiques, dont la tenue d'un registre de ces prestataires et des exigences dans les contrats ; le partage d'informations entre entités financières. Aucune analyse juridique n'est attendue |
| Cryptoactifs | Règlement (UE) 2023/1114 du 31 mai 2023 (MiCA), applicable depuis le 30 décembre 2024 | le règlement encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les prestataires de services sur cryptoactifs (conservation, échange, plateforme de négociation…), qui doivent être agréés et respecter des règles de conduite, de gouvernance et de protection des avoirs de leurs clients ; un établissement de crédit peut fournir ces services après une simple notification à son autorité de surveillance ; l'ancien statut français des prestataires n'existe plus depuis le 1er juillet 2026 : seuls les prestataires agréés selon ce règlement peuvent exercer. Aucun cryptoactif n'est à classer dans une catégorie juridique |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques), dont des mesures relatives aux fournisseurs, à la gestion des incidents et à la journalisation |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des clients, des sociétaires et des salariés sont des données personnelles ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pour une durée définie et protégées par des mesures de sécurité appropriées ; le responsable du traitement tient un registre des traitements ; il encadre par contrat les prestataires qui traitent des données pour son compte ; une violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures, et les personnes concernées sont informées si le risque est élevé ; toute violation est consignée dans un registre ; aucune analyse juridique n'est attendue |
| Continuité d'activité | ISO 22301:2019, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la continuité d'activité : analyse des effets d'une interruption sur l'activité, stratégies et plans de continuité, exercices réguliers |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…) : vérifier l'utilité d'un service, le dimensionner au juste besoin, le rendre utilisable sur des équipements anciens |
| Empreinte environnementale du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | sensibiliser au numérique responsable, limiter le renouvellement des terminaux, promouvoir l'écoconception des services numériques, rendre les centres de données et les réseaux moins énergivores |

### Travail à faire

Le conseil d'administration veut faire auditer le centre de relation client, sur lequel reposent les clients qui ne viennent plus en agence. Des milliers de clients achètent des cryptoactifs hors de la banque, parfois auprès de fausses plateformes. Le 14 septembre 2028, une mise à jour de NOVELLAN a privé les clients de la banque en ligne pendant neuf heures et exposé des données de clients, sans que la banque sache qui devait agir. Les outils exploités par ESCAVELLE ne sont pas surveillés et le plan de continuité date de 2019. Enfin, les administrateurs demandent un système d'information sobre, fidèle aux valeurs coopératives. M. VAULDRAC vous demande d'auditer, de sécuriser et de rendre durable le système d'information de la banque. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les critères de l'audit du centre de relation client (2,5 points)**

Après avoir défini un critère d'audit, retenez, à partir de l'annexe 3.1, quatre critères de performance et de conformité pour l'audit du centre de relation client à distance (efficacité, fiabilité, sécurité et conformité au RGPD) et présentez, pour chacun, un point de contrôle tiré de l'annexe et la preuve que l'audit devra rechercher.

Aucune démarche de la mission, aucun constat rédigé, aucun audit légal et aucun test technique de sécurité ne sont attendus.

**3.2 – Des cryptoactifs dans l'offre de la banque ? (1,5 point)**

Évaluez, à partir des annexes 3.2 et 3.6, les opportunités et les risques des trois options pour les clients et pour la banque, y compris leur empreinte énergétique ; indiquez ce que le règlement MiCA encadre et ce qu'apporte la norme ISO 22739, en principe ; puis recommandez une option.

Aucun cryptoactif n'est à classer dans une catégorie juridique. Aucune analyse juridique, aucune règle fiscale et aucune règle des comptes ne sont attendues.

**3.3 – Après la panne du 14 septembre 2028 : ce que les textes et la norme apportent (3 points)**

Présentez, à partir des annexes 3.3 et 3.6, ce que le règlement DORA, la norme ISO/IEC 27001:2022 et le RGPD apportent ou imposent, en principe, à ESCAVELLE pour maîtriser les risques révélés par la panne du 14 septembre 2028 (gestion et déclaration des incidents, risque lié au prestataire, système de management de la sécurité, données exposées), en distinguant règlement et norme, et proposez une action pour chacun.

Aucun assujettissement n'est à déterminer ; aucune démarche de reconnaissance formelle d'une norme, aucune analyse juridique et aucune sanction ne sont attendues.

**3.4 – Surveiller les outils de la banque et préparer la reprise (3,5 points)**

a) Proposez, à partir de l'annexe 3.4, les dispositifs de surveillance d'ESCAVELLE : la journalisation et l'examen des journaux de ses outils propres, le recours à un centre de supervision de la sécurité et le partage de la surveillance avec NOVELLAN. Aucun paramétrage d'équipement et aucun test technique de sécurité ne sont attendus.

b) Après avoir distingué en une phrase le plan de continuité d'activité (PCA) et le plan de reprise d'activité (PRA), fixez, en les justifiant à partir des annexes 3.3 et 3.4, la durée maximale d'interruption admissible et la perte de données maximale admissible de la téléphonie du centre de relation client, de l'outil d'instruction des crédits immobiliers et de la gestion électronique des documents, puis proposez deux exercices ou tests à mener avec NOVELLAN. Aucun plan complet n'est à rédiger.

**3.5 – Un système d'information sobre, fidèle aux valeurs coopératives (3,5 points)**

Après avoir distingué la sobriété numérique et le Green IT, proposez, à partir des annexes 3.5 et 3.6, cinq bonnes pratiques Green IT couvrant au moins trois domaines (équipements des agences et leur cycle de vie, écoconception de l'application, mutualisation et hébergement, impressions), chacune avec son effet attendu et une limite, puis indiquez celle par laquelle vous commenceriez. Aucun calcul d'empreinte n'est attendu.
