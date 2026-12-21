# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 110

**DOSSIER 2 – ORGANISER ET VALORISER LES DONNÉES ET PILOTER LES COÛTS DU SYSTÈME D'INFORMATION (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 37, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2028. CORMAVEL Enchères est une société par actions simplifiée fondée en 1984 à Bressalde, dans l'ouest de la France, où se trouve toujours son siège ; son capital est détenu à parts égales par ses sept commissaires-priseurs associés. Maison de ventes aux enchères d'objets d'art et de collection, elle dispose de deux hôtels des ventes et de douze départements spécialisés (tableaux, mobilier, bijoux, livres, vins, véhicules de collection…). En 2027, elle a organisé 230 ventes, dont 140 ventes uniquement en ligne, et adjugé 110 000 lots pour un montant de 140 M€ ; son chiffre d'affaires, constitué des frais facturés aux vendeurs et aux acheteurs, s'est élevé à 34 M€. Six lots sur dix ont été adjugés à des enchérisseurs en ligne, résidant dans 95 pays. L'entreprise emploie 150 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « CORMAVEL 2032 », adopté par les associés en décembre 2027, fixe quatre objectifs. Le premier est de développer les ventes en ligne et la clientèle internationale, sans perdre la relation personnelle avec les vendeurs et les collectionneurs. Le deuxième est de garantir la confiance : authenticité et provenance des objets, fiabilité des comptes des vendeurs et des acheteurs. Le troisième est de moderniser et de sécuriser le système d'information et les données. Le quatrième est de conduire un numérique responsable. Le système d'information comprend un logiciel de gestion des ventes en mode SaaS (inventaires, catalogues, procès-verbaux, bordereaux, comptes des vendeurs et des acheteurs), une application d'enchères en ligne développée et maintenue par une agence, des connexions à deux plateformes internationales d'enchères en direct, une photothèque de 350 000 images en haute définition conservée sur des serveurs au siège, un outil de gestion de la relation client, un progiciel de gestion intégré pour la comptabilité, un site internet, une messagerie et une bureautique en nuage. La direction des systèmes d'information compte six personnes ; les serveurs, le réseau et les postes de travail sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 2,1 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis février 2028, membre du comité de direction et rattaché(e) au président, M. Grégoire SALVATIER, commissaire-priseur associé ; la secrétaire générale est Mme Inès LORVANDE. Le président vous confie trois travaux : orienter, gouverner et conduire l'évolution du système d'information (dossier 1) ; organiser et valoriser les données et piloter les coûts du système d'information (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de CORMAVEL Enchères et chiffres clés

CORMAVEL Enchères est une société par actions simplifiée fondée en 1984 à Bressalde, ville de l'ouest de la France où se trouvent son siège et son premier hôtel des ventes. Son capital est détenu à parts égales par ses sept commissaires-priseurs associés, qui dirigent chacun un ou plusieurs de ses douze départements spécialisés. Son président, M. Grégoire SALVATIER, commissaire-priseur associé, dirige aussi le département des tableaux et dessins ; la secrétaire générale est Mme Inès LORVANDE. Le président réunit un comité de direction, dont font partie la secrétaire générale et le directeur (la directrice) des systèmes d'information. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les deux hôtels des ventes et les douze départements**

| Élément | Description |
|---|---|
| Hôtels des ventes | Bressalde (siège) et Morvezan, autre ville de l'ouest de la France ; les ventes en salle y sont retransmises en direct ; les autres ventes se tiennent uniquement en ligne |
| Départements spécialisés | tableaux et dessins ; art moderne et contemporain ; mobilier et objets d'art ; céramiques et verrerie ; argenterie et orfèvrerie ; bijoux et montres ; livres et manuscrits ; arts d'Asie ; design ; vins et spiritueux ; véhicules de collection ; jouets et objets de collection |
| Autres activités | inventaires et estimations, y compris chez les particuliers |

**L'activité de 2027**

| Donnée | Valeur |
|---|---|
| Ventes organisées | 230, dont 140 ventes uniquement en ligne |
| Lots adjugés | 110 000 |
| Montant adjugé | 140 M€ |
| Chiffre d'affaires (frais facturés aux vendeurs et aux acheteurs) | 34 M€ |
| Lots adjugés à des enchérisseurs en ligne | six sur dix |
| Pays de résidence des enchérisseurs en ligne | 95 |
| Salariés | 150 |

**Le système d'information en quelques lignes**

- La direction des systèmes d'information (DSI) compte six personnes, au siège. Les serveurs, le réseau et les postes de travail sont confiés à l'entreprise de services du numérique (ESN) TERMOLYS.
- Les applications : un logiciel de gestion des ventes en mode SaaS (inventaires, catalogues, procès-verbaux, bordereaux, comptes des vendeurs et des acheteurs) ; une application d'enchères en ligne développée et maintenue par l'agence PIXORANE ; des connexions aux deux plateformes internationales d'enchères en direct ORBALOT et VENDAVIO ; une photothèque de 350 000 images en haute définition, conservée sur des serveurs au siège ; un outil de gestion de la relation client ; un progiciel de gestion intégré (PGI) pour la comptabilité ; un site internet ; une messagerie et une bureautique en nuage.
- Les dépenses du système d'information se sont élevées à environ 2,1 M€ en 2027.

**Le plan « CORMAVEL 2032 » (décembre 2027)**

1. Développer les ventes en ligne et la clientèle internationale, sans perdre la relation personnelle avec les vendeurs et les collectionneurs.
2. Garantir la confiance : authenticité et provenance des objets, fiabilité des comptes des vendeurs et des acheteurs.
3. Moderniser et sécuriser le système d'information et les données.
4. Conduire un numérique responsable.

### ANNEXE 2.1 – Les images et les documents des lots (note de Mme Gaëlle MORTAVIN, responsable de la photothèque, avril 2028)

**A. Ce que nous conservons**

| Contenu | Volume (ordre de grandeur) | Où et comment |
|---|---|---|
| Images en haute définition des lots des ventes cataloguées | 350 000, prises depuis 2016 ; environ 30 000 de plus chaque année | logiciel de photothèque installé sur les serveurs du siège ; un dossier par vente ; fichiers nommés à la main par les photographes (par exemple « 2027-10 mobilier lot 45 bis face retouchée ») |
| Photographies des lots courants des ventes uniquement en ligne | une ou deux par lot | chargées directement dans le logiciel de gestion des ventes, en définition réduite, sans copie dans la photothèque |
| Documents de provenance numérisés : factures anciennes, certificats, lettres, rapports d'expertise | environ 60 000 fichiers (documents numérisés et images), depuis 2018 | dossier partagé « Provenances » sur les serveurs du siège, rangé par nom du vendeur ; les originaux sont rendus aux vendeurs |
| Vidéos des ventes retransmises | environ 500, d'une à six heures chacune, depuis 2022 | disques des serveurs du siège, un fichier par vente, nommé par sa date |
| Descriptions des lots, estimations et prix d'adjudication | tous les lots vendus depuis 2010 | logiciel de gestion des ventes ; chaque lot porte un numéro propre à la vente |

**B. Constats**

- **Le lien avec le lot** : le numéro du lot figure dans le nom d'environ deux images sur trois. Un objet invendu puis remis en vente reçoit un nouveau numéro de lot, et ses images sont recopiées dans le dossier de la nouvelle vente. Les documents de provenance sont rangés par vendeur, sans numéro de lot.
- **La description des contenus** : aucune information n'est saisie sur les images (département, type d'objet, époque, matière, vue, droits d'utilisation), en dehors de la date de prise de vue enregistrée par l'appareil.
- **Les copies** : une même image existe souvent en trois ou quatre exemplaires (originale, retouchée, recadrée pour le catalogue, réduite pour le site internet).
- **La recherche** : retrouver toutes les images et tous les documents d'un objet vendu il y a trois ans prend souvent plus d'une demi-heure, et il faut connaître la date de la vente. Les vidéos ne sont jamais réutilisées : personne ne sait à quel moment un lot passe à l'écran.

**C. Les besoins exprimés**

- **Un expert du département des arts d'Asie** : « Quand un objet revient en vente, je veux retrouver ses passages précédents (images, documents de provenance, description, estimations, prix) sans connaître la date des ventes. »
- **La responsable du marketing** : « Je veux sélectionner les plus belles images des lots adjugés au-dessus de leur estimation, par département et par période, et savoir quels types d'objets se vendent en ligne, et dans quels pays. »

### ANNEXE 2.2 – Les échanges avec les plateformes d'enchères en direct (note de M. Loïc BERNASQUE, chef de projet de l'agence PIXORANE, avril 2028)

**A. Les échanges actuels**

| Étape | ORBALOT | VENDAVIO |
|---|---|---|
| Avant chaque vente retransmise : envoi des lots | fichier tableur à son propre modèle (45 colonnes), lots classés dans ses 400 catégories ; images envoyées dans un dossier compressé | fichier tableur à un autre modèle (30 colonnes), lots classés dans ses 250 catégories ; estimations converties à la main en dollars américains au cours du jour de l'envoi ; images déposées une par une |
| Après la vente : enchères gagnées | fichier tableur reçu le lendemain matin, montants en euros | fichier tableur et récapitulatif imprimable reçus le lendemain, montants en dollars américains |
| Enregistrement dans le logiciel de gestion des ventes | import du fichier après remise en forme à la main, puis ressaisie partielle des enchères que l'import a rejetées | ressaisie à la main |

**B. Constats (2027)**

- Les 90 ventes retransmises ont toutes donné lieu à deux envois préparés à la main, l'un pour ORBALOT, l'autre pour VENDAVIO.
- Les changements faits après l'envoi (estimation corrigée, lot retiré, description précisée par l'expert) ne sont pas répercutés sur les plateformes : des lots retirés de la vente sont restés en ligne et des descriptions corrigées n'y ont jamais été mises à jour.
- Les acheteurs des plateformes reçoivent leur bordereau un à deux jours après les acheteurs en salle.
- Les montants transmis par VENDAVIO sont enregistrés en dollars dans le logiciel de gestion des ventes, sans conversion (annexe 2.3).
- Le président souhaite ajouter en 2029 une troisième plateforme, tournée vers les collectionneurs d'Asie : il faudrait un troisième modèle de fichier et une troisième correspondance des catégories.

**C. Ce que proposent les plateformes et l'éditeur du logiciel**

- **ORBALOT** propose une interface de programmation (API) : publication des lots et de leurs images au fil de l'eau, mise à jour immédiate d'une estimation, d'une description ou d'un retrait, transmission de chaque enchère gagnée dès l'adjudication. Elle accepte aussi un **format ouvert de description des lots**, dont la spécification est publique et gratuite, élaboré par un groupement de maisons de ventes et de plateformes européennes : il comprend une liste commune de catégories d'objets et indique la devise de chaque montant.
- **VENDAVIO** annonce une interface de programmation pour 2029 et l'adoption du même format ouvert.
- **L'éditeur du logiciel de gestion des ventes** fournit une interface de programmation, comprise dans l'abonnement, que CORMAVEL Enchères n'a jamais utilisée.
- **M. Loïc BERNASQUE** : « Nous pouvons développer un connecteur sur mesure pour chaque plateforme, à partir des fichiers actuels : c'est ce que nous savons faire. »

### ANNEXE 2.3 – Nos estimations sont-elles justes ? (question des associés, extraits du logiciel de gestion des ventes préparés par M. Thibault ARNESSAC, responsable des ventes en ligne, et positions, avril 2028)

**La question** : à la réunion des associés du 3 avril 2028, M. Grégoire SALVATIER a demandé « une réponse fondée sur les données, département par département, avant l'été » à la question : « nos estimations sont-elles justes ? »

Conventions : un lot est adjugé « dans la fourchette » quand son prix d'adjudication est compris entre son estimation basse et son estimation haute, telles qu'elles figurent dans le logiciel de gestion des ventes. Les parts sont calculées sur les lots présentés et arrondies à l'unité ; aucun calcul n'est nécessaire.

**A. Les résultats de 2027 par département**

| Département | Lots présentés | Part présentée en ventes uniquement en ligne | Adjugés au-dessous de la fourchette | Adjugés dans la fourchette | Adjugés au-dessus de la fourchette | Invendus | Évolution de la part adjugée au-dessus depuis 2026 |
|---|---|---|---|---|---|---|---|
| Tableaux et dessins | 14 000 | 20 % | 22 % | 38 % | 18 % | 22 % | + 1 point |
| Art moderne et contemporain | 8 000 | 20 % | 24 % | 36 % | 16 % | 24 % | − 1 point |
| Mobilier et objets d'art | 16 000 | 30 % | 20 % | 34 % | 18 % | 28 % | stable |
| Céramiques et verrerie | 10 000 | 50 % | 14 % | 32 % | 30 % | 24 % | + 2 points |
| Argenterie et orfèvrerie | 7 000 | 40 % | 18 % | 37 % | 22 % | 23 % | + 1 point |
| Bijoux et montres | 15 000 | 40 % | 12 % | 30 % | 36 % | 22 % | + 9 points |
| Livres et manuscrits | 12 000 | 50 % | 14 % | 30 % | 34 % | 22 % | + 2 points |
| Arts d'Asie | 6 000 | 30 % | 16 % | 30 % | 30 % | 24 % | + 3 points |
| Design | 6 500 | 40 % | 16 % | 34 % | 28 % | 22 % | + 1 point |
| Vins et spiritueux | 20 000 | 60 % | 10 % | 30 % | 38 % | 22 % | + 2 points |
| Véhicules de collection | 1 000 | 0 % | 20 % | 30 % | 10 % | 40 % | − 2 points |
| Jouets et objets de collection | 27 000 | 60 % | 10 % | 30 % | 40 % | 20 % | + 3 points |
| **Ensemble** | **142 500** | **43 %** | **15 %** | **32 %** | **30 %** | **23 %** | **+ 2 points** |

Sur les 142 500 lots présentés, 110 000 ont été adjugés.

**B. Les résultats de 2027 par type de vente**

| Type de vente | Lots présentés | Adjugés au-dessous de la fourchette | Adjugés dans la fourchette | Adjugés au-dessus de la fourchette | Invendus |
|---|---|---|---|---|---|
| Ventes uniquement en ligne (140 ventes) | 61 600 | 12 % | 30 % | 38 % | 20 % |
| – dont lots remis en vente après un invendu, avec une estimation abaissée (un lot sur quatre) | | 3 % | 18 % | 62 % | 17 % |
| – dont autres lots (trois lots sur quatre) | | 15 % | 34 % | 30 % | 21 % |
| Ventes en salle retransmises (90 ventes) | 80 900 | 17 % | 34 % | 24 % | 25 % |

**C. Les défauts relevés par M. ARNESSAC**

- **Estimations modifiées** : le logiciel ne conserve que la dernière estimation de chaque lot. Dans les ventes uniquement en ligne, environ un lot sur cinq voit son estimation modifiée après la publication du catalogue, le plus souvent à la baisse la veille de la vente, quand il a reçu peu d'ordres d'achat ; l'estimation publiée n'est plus connue.
- **Lots retirés** : environ 3 000 lots retirés avant la vente, à la demande du vendeur ou après un doute d'un expert, sont enregistrés comme invendus, surtout dans les départements des tableaux et dessins et du mobilier et objets d'art.
- **Devises** : depuis janvier 2027, VENDAVIO transmet les enchères gagnées en dollars américains, et non plus en euros ; environ 4 000 lots adjugés sur VENDAVIO lors des ventes retransmises sont ainsi enregistrés en dollars américains, sans conversion, puis comparés à des estimations en euros ; la moitié relève du département des bijoux et montres.
- **Doublons** : environ 1 500 lots figurent deux fois, après l'import du fichier d'une plateforme suivi de la ressaisie des mêmes enchères. Par ailleurs, un objet remis en vente reçoit un nouveau numéro de lot, sans lien avec son premier passage.

**D. Les positions**

- **M. Laurent QUESSIGNAC, associé, directeur des départements des bijoux et montres et de l'argenterie et orfèvrerie** : « Les estimations des ventes en ligne sont trop basses : plus d'un lot sur trois y part au-dessus de son estimation, et chez moi, la part des lots adjugés au-dessus a bondi en un an. Je propose qu'un associé valide chaque estimation des ventes en ligne. »
- **Mme Hortense BRAMEVILLE, associée, directrice des départements des véhicules de collection et des jouets et objets de collection** : « Dans les ventes en ligne, une estimation attractive attire les enchérisseurs : c'est voulu. »
- **M. Thibault ARNESSAC** : « Faire valider par les associés plus de 60 000 estimations par an est impossible. »

### ANNEXE 2.4 – Une demande d'achat de nos données (courrier de QUOTARELLE, éditeur d'une base de prix de l'art, note de M. Félix CASTRADEL, délégué à la protection des données, et positions, avril 2028)

**A. Le courrier de QUOTARELLE (extraits, mars 2028)**

« QUOTARELLE publie en ligne une base de prix de l'art, consultée sur abonnement par des maisons de ventes, des marchands, des experts et des collectionneurs du monde entier. Nous vous proposons :
- d'acquérir l'historique de vos résultats depuis 1984 : pour chaque lot, la vente, la date, le département, la description, les estimations et le prix d'adjudication ; pour 150 k€ une fois, puis 30 k€ par an pour les résultats des ventes à venir, avec une exclusivité de cinq ans : vous ne pourriez céder ces résultats à aucune autre base de prix ;
- en option, pour 60 k€ par an, la liste de vos enchérisseurs actifs, soit environ 40 000 personnes (nom, adresse électronique, pays, départements suivis, montant maximal enchéri), afin de leur proposer nos abonnements et de les informer des ventes de nos maisons partenaires ;
- en contrepartie, de remplacer par un accès gratuit les abonnements que vos départements paient à notre base, soit environ 20 k€ par an. »

**B. La note du délégué à la protection des données**

- Les résultats des ventes (lot, description, estimations, prix) sont publiés sur notre site internet après chaque vente, sans le nom du vendeur ni celui de l'acheteur. Certaines descriptions mentionnent toutefois la provenance (« ancienne collection de M. X., à Bressalde »).
- Les résultats sous forme numérique ne remontent qu'à 2010. De 1984 à 2009, ils ne figurent que dans les procès-verbaux des ventes sur papier, avec les noms des vendeurs et des acheteurs.
- Les enchérisseurs ont créé leur compte « pour participer aux ventes de CORMAVEL Enchères et recevoir ses catalogues » ; aucune transmission à des tiers ne leur a été annoncée. Le registre des traitements décrit la gestion des comptes des enchérisseurs avec cette seule finalité.
- Les procès-verbaux et les bordereaux sont conservés sans règle : sur papier depuis 1984, dans plusieurs centaines de cartons entreposés dans les caves du siège, et sous forme numérique depuis 2010 dans le logiciel de gestion des ventes, qui garde tout, sans tri ni durée. Personne ne sait ce qui peut être détruit ni ce qui doit être gardé, et l'on ignore sous quelle forme les procès-verbaux numériques seraient récupérés si le contrat avec l'éditeur du logiciel prenait fin.
- « Les durées de conservation des procès-verbaux et des bordereaux sont fixées par la réglementation : notre conseil juridique les précisera. Toute nouvelle utilisation des données des enchérisseurs doit m'être soumise avant d'être décidée. »

**C. Les positions**

- **Mme Inès LORVANDE, secrétaire générale** : « 150 k€, puis 30 k€ par an, plus 20 k€ d'abonnements économisés : c'est une recette sans effort. »
- **M. Grégoire SALVATIER, président** : « Nos résultats sont notre vitrine. Nos enchérisseurs, eux, sont notre premier capital. »

### ANNEXE 2.5 – Le coût du système d'information (tableau et note de Mme Inès LORVANDE, secrétaire générale, et témoignages, avril 2028)

**A. Les dépenses du système d'information (en milliers d'euros, sommes rondes)**

| Nature | 2025 | 2026 | 2027 |
|---|---|---|---|
| Personnel de la DSI (six personnes) | 480 | 510 | 540 |
| Agence PIXORANE (application d'enchères, jours facturés au temps passé) | 250 | 330 | 420 |
| ESN TERMOLYS (serveurs, réseau, postes de travail, assistance aux utilisateurs) | 340 | 350 | 360 |
| Abonnements (logiciel de gestion des ventes, outil de gestion de la relation client, messagerie et bureautique, site internet) | 330 | 370 | 400 |
| Licences et maintenance (PGI, photothèque, autres logiciels) | 140 | 150 | 150 |
| Télécommunications | 70 | 80 | 80 |
| Autres prestations (conseil, petits développements) | 90 | 110 | 150 |
| **Total** | **1 700** | **1 900** | **2 100** |

**B. La note de la secrétaire générale**

- Ces dépenses sont réglées sur une ligne unique « système d'information » ; aucune n'est rattachée à un département.
- Les associés votent chaque année une enveloppe globale pour le système d'information (2,2 M€ pour 2028), sans détail par nature, par projet ni par département ; aucun budget n'est construit avec les départements, et l'enveloppe n'est pas suivie en cours d'année.
- Les départements achètent en outre directement des outils et des abonnements numériques, réglés sur leurs propres dépenses et hors des montants ci-dessus : environ 90 k€ en 2025, 120 k€ en 2026 et 150 k€ en 2027. Je les découvre à la réception des factures.
- Ce que l'on sait mesurer aujourd'hui, par département :

| Dépense | Base de facturation du prestataire | Mesure disponible par département |
|---|---|---|
| Logiciel de gestion des ventes | abonnement par utilisateur nommé (120 utilisateurs) | liste des utilisateurs, avec leur département |
| Agence PIXORANE | jours facturés au temps passé | aucune : les départements adressent leurs demandes directement aux développeurs |
| ESN TERMOLYS | redevance mensuelle fixe (180 postes de travail et assistance) | inventaire des postes par service ; demandes d'assistance enregistrées par l'ESN au nom du demandeur |
| Photothèque | maintenance annuelle | nombre d'images par dossier de vente, sans département |
| Application d'enchères et plateformes | — | lots publiés en ligne par département, dans le logiciel de gestion des ventes |

**C. Les témoignages**

- **M. Grégoire SALVATIER, président** : « Les dépenses ont augmenté de 400 k€ en deux ans. Je veux comprendre pourquoi avant de voter l'enveloppe de 2029. »
- **M. Antonin VERNOSSAC, associé, directeur du département des vins et spiritueux** : « Je veux savoir ce que le système d'information coûte à mon département, et ce que je paie pour les autres. »
- **Mme Adèle FONTMORIN, associée, directrice des départements du mobilier et objets d'art et des céramiques et verrerie** : « Mon département du mobilier vend surtout en salle : je ne veux pas qu'on lui impute le coût de l'application d'enchères. »
- **Mme Inès LORVANDE** : « Il ne s'agit pas de facturer les départements. Je veux un budget du système d'information que l'on puisse suivre, et savoir qui consomme quoi. »

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel des vendeurs, des acheteurs, des enchérisseurs et des salariés sont protégées ; elles sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont traitées de façon loyale et transparente, limitées à ce qui est nécessaire (minimisation) et conservées le temps nécessaire à la finalité ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Monétisation des données | autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? », 17 novembre 2025 | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel, et l'on ne renonce pas à ses droits sur ses données ; selon un sondage qu'elle présente, environ un tiers des personnes refusent de vendre leurs données, quel qu'en soit le prix |
| Cycle de vie et conservation | notion de cours | une donnée ou un document passe par la création, le stockage, l'usage, l'archivage et la suppression ; sa durée de conservation est fixée par la réglementation propre à chaque catégorie de documents ; à son terme, le document est détruit de façon tracée ou versé dans les archives définitives |
| Gestion des documents d'activité | ISO 15489-1, Information et documentation : gestion des documents d'activité (concepts et principes) | norme qui pose les concepts et les principes de la gestion des documents d'activité, de leur création à leur sort final |
| Archivage électronique | NF Z42-013, norme française volontaire (AFNOR) | spécifications de la conception et de l'exploitation d'un système d'archivage électronique qui assure la conservation et l'intégrité des documents : intégrité, pérennité de la lisibilité, traçabilité ; citée en principe |

### Travail à faire

Les images et les documents des lots sont dispersés et mal rattachés aux objets, les échanges avec les plateformes d'enchères en direct reposent sur des fichiers préparés à la main, les associés doutent de la justesse des estimations sans données fiables pour en juger, un éditeur de base de prix propose d'acheter les données de l'entreprise, et personne ne sait ce que le système d'information coûte à chaque département. M. SALVATIER vous demande d'organiser et de valoriser les données et de piloter les coûts du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les images, les documents et les résultats des lots (2 points)**

Après avoir caractérisé les types de données décrits dans l'annexe 2.1 (structurées, semi-structurées, non structurées), proposez une architecture orientée données pour les images, les documents de provenance, les vidéos et les résultats des ventes de CORMAVEL Enchères : ses trois zones et le rôle de chacune, le rattachement de chaque contenu à l'objet et au lot, trois familles de métadonnées, et les restitutions destinées aux experts et au marketing ; justifiez votre choix au regard des types de données. Aucun modèle de données, aucun calcul de volume, aucun choix d'hébergement et aucun produit du marché ne sont attendus ; la sécurité de la photothèque n'est pas à traiter.

**2.2 – Les échanges avec les plateformes d'enchères en direct (2 points)**

Analysez, à partir de l'annexe 2.2, trois limites des échanges actuels avec ORBALOT et VENDAVIO. Après avoir défini l'interopérabilité et ses niveaux, présentez ensuite l'apport d'une interface de programmation et d'un format ouvert de description des lots, sur le plan technique et sur le plan organisationnel, en le comparant au connecteur sur mesure proposé par l'agence, puis énoncez deux conditions de leur mise en œuvre. Aucun détail technique des échanges et aucun schéma XML ne sont attendus.

**2.3 – La justesse des estimations (3,5 points)**

a) Après avoir distingué les analyses descriptive, exploratoire et prédictive, indiquez, en la justifiant, celle qui répond à la question posée par les associés dans l'annexe 2.3.

b) Décrivez la chaîne de traitement des données que vous mettrez en place, de la collecte à la restitution aux associés, en précisant, pour trois des défauts relevés dans l'annexe 2.3, le traitement à appliquer et la correction à apporter à la source.

c) Appréciez, au vu des tableaux de l'annexe 2.3, l'affirmation de M. QUESSIGNAC et sa proposition.

Aucun calcul statistique et aucune requête ne sont attendus.

**2.4 – La demande de QUOTARELLE (2 points)**

Appréciez, à partir des annexes 2.4 et 2.6, la demande de QUOTARELLE au regard des enjeux de la monétisation des données et des principes du RGPD, en distinguant les résultats des ventes et les données des enchérisseurs, et recommandez la réponse à lui donner. Proposez ensuite deux règles de conservation et d'archivage des procès-verbaux et des bordereaux. Aucune analyse juridique, aucune recherche de durée de conservation et aucun droit d'auteur ne sont attendus.

**2.5 – Le contrôle de gestion du système d'information (2,5 points)**

Après avoir présenté les fondamentaux du contrôle de gestion appliqué au système d'information, proposez, à partir de l'annexe 2.5, sa mise en place à CORMAVEL Enchères : la construction et le suivi d'un budget du système d'information, l'affectation des dépenses aux départements par trois inducteurs, le suivi des achats directs des départements, et deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune refacturation n'est demandée, aucun montant n'est à calculer, et aucune analyse d'écarts ni aucune règle comptable ne sont attendues.
