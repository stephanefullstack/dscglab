# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 111

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – L'audit demandé par l'assureur (courrier de PROTÉVANE Assurances et note de Mme Inès LORVANDE, secrétaire générale, avril 2028)

**A. Extrait du courrier de PROTÉVANE Assurances (lundi 20 mars 2028)**

« À la suite de l'incident de septembre 2027, au cours duquel un reversement de 90 k€ destiné à l'un de vos vendeurs a été viré sur un compte frauduleux, nous subordonnons le renouvellement, au 1er juillet 2028, de votre contrat couvrant la fraude et les risques numériques à la remise d'un rapport d'audit du système d'information qui gère les comptes des vendeurs et des acheteurs. Cet audit sera conduit par un cabinet indépendant choisi parmi les trois que nous vous proposons ; son rapport nous sera remis au plus tard le vendredi 16 juin 2028. Il portera sur la sécurité des accès, la fiabilité des reversements aux vendeurs et la maîtrise de vos prestataires. »

**B. Note de la secrétaire générale**

- **Le périmètre fixé par l'assureur** : le logiciel de gestion des ventes (bordereaux, comptes des vendeurs et des acheteurs), le tableur de préparation des reversements, l'accès au portail de la banque, l'application d'enchères (comptes des enchérisseurs) et les paiements reçus par le prestataire de paiement en ligne PAYVERANE.
- **Le cabinet** : nous avons retenu CABRELIS Conseil parmi les trois cabinets proposés par l'assureur. Il propose deux auditeurs, l'un spécialiste de la sécurité, l'autre des processus de facturation et d'encaissement, pour 12 jours d'intervention entre le mardi 2 mai et le vendredi 9 juin 2028, pour environ 30 k€, à notre charge. CABRELIS Conseil nous avait accompagnés en 2025 dans le choix du logiciel de gestion des ventes et dans la rédaction de ses règles d'utilisation.
- **Les données** : les données du logiciel de gestion des ventes sont hébergées par son éditeur, hors de nos locaux. Les conditions de l'abonnement ne disent rien d'un audit par un tiers. L'éditeur ne fournit que des exports de données et des journaux de connexion conservés 30 jours ; il refuse les visites et adresse, sur demande, un rapport annuel sur ses propres contrôles, établi par un cabinet qu'il a choisi.
- **Les autres prestataires** : l'agence PIXORANE, qui gère les comptes des enchérisseurs de l'application, prévient que toute journée consacrée à l'audit sera facturée en plus. L'ESN TERMOLYS, qui administre le serveur où se trouve le tableur des reversements, demande que toute demande passe par son service commercial. Personne, chez nous, ne sait aujourd'hui quels salariés et quels prestataires disposent d'un accès d'administrateur à ces outils.
- **Le calendrier** : nos deux grandes ventes de juin auront lieu les samedis 10 et 17 juin 2028. Du lundi 5 juin au vendredi 7 juillet, le service des comptes des vendeurs et des acheteurs (huit personnes) sera entièrement pris par les bordereaux, les encaissements et les délivrances des lots.
- **Les suites de l'incident** : depuis septembre 2027, la seule mesure prise est un courriel rappelant au service des comptes « d'être vigilant ».
- **Les positions exprimées à la réunion des associés du lundi 3 avril 2028** :
  - M. Grégoire SALVATIER, président : « Je veux que cet audit nous serve, et pas seulement à l'assureur. »
  - M. Antonin VERNOSSAC, associé, directeur du département des vins et spiritueux : « Trente mille euros pour faire plaisir à l'assureur : changeons plutôt d'assureur. »
  - Mme Hortense BRAMEVILLE, associée, directrice des départements des véhicules de collection et des jouets et objets de collection : « Si l'audit trouve des failles, l'assureur augmentera sa prime. N'en montrons pas trop. »
  - M. Romain FERRAGUEL, responsable des comptes des vendeurs et des acheteurs : « Depuis septembre, mon équipe se sent accusée. Elle redoute un audit qui chercherait un coupable. »

### ANNEXE 3.2 – Quatre propositions de PROVELYS (présentation commerciale de la jeune pousse PROVELYS, spécialisée dans les chaînes de blocs, mars 2028)

| Proposition | Contenu |
|---|---|
| 1. Le certificat d'authenticité inscrit sur une chaîne de blocs | pour chaque lot adjugé plus de 5 000 € (environ 6 000 lots par an), l'empreinte numérique du certificat établi par l'expert (description, attribution, état, photographies) est inscrite, avec sa date, sur une chaîne de blocs publique fonctionnant par preuve d'enjeu ; l'acheteur reçoit un code à lire avec un téléphone, qui permet à quiconque, y compris lors d'une revente ailleurs, de vérifier que le certificat n'a pas été modifié depuis son inscription |
| 2. Le registre partagé de la provenance | une chaîne de blocs de consortium, réservée aux participants autorisés (maisons de ventes et experts), sur laquelle chacun inscrit chaque passage d'un objet en vente ou en expertise (date, maison ou expert, numéro de lot, empreinte des documents de provenance), sans le nom des vendeurs ni celui des acheteurs ; cinq maisons de ventes et une vingtaine d'experts se disent intéressés, aucun ne s'est encore engagé ; les règles d'admission et de partage des coûts restent à écrire |
| 3. La vente d'œuvres numériques sous forme de jetons non fongibles | organiser en 2029 une première vente d'œuvres créées sous forme numérique, chacune représentée par un jeton non fongible émis sur une chaîne de blocs publique et conservé par l'acheteur dans un portefeuille numérique ; « un moyen d'attirer de jeunes collectionneurs » |
| 4. Le paiement des adjudications en cryptoactifs | permettre aux acheteurs de régler leurs bordereaux en cryptoactifs, par l'intermédiaire d'un prestataire de services sur crypto-actifs agréé qui convertit immédiatement chaque paiement en euros, moyennant une commission sur chaque paiement |

PROVELYS propose de lancer les quatre en 2029, « pour faire de CORMAVEL Enchères la première maison de ventes de l'ouest de la France sur la chaîne de blocs ». Elle se charge de tous les développements.

Les réactions :
- **M. Grégoire SALVATIER, président** : « La confiance des acheteurs étrangers, qui ne viennent jamais à Bressalde, c'est notre avenir. »
- **Mme Hortense BRAMEVILLE** : « Des œuvres numériques et des paiements en cryptoactifs : voilà qui nous ferait connaître des jeunes collectionneurs. »
- **Mme Colette DARMANGES, experte en céramiques** : « Un certificat inscrit sur une chaîne de blocs ne rendra jamais authentique un faux que l'expert n'a pas su voir. »

### ANNEXE 3.3 – Bordereaux, encaissements et reversements (note de M. Romain FERRAGUEL, responsable des comptes des vendeurs et des acheteurs, avril 2028)

**A. La chaîne aujourd'hui**

| Étape | Comment elle se déroule | Qui intervient |
|---|---|---|
| 1. Bordereau de l'acheteur | après la vente, le logiciel de gestion des ventes édite le bordereau d'adjudication de chaque acheteur : prix d'adjudication et frais de l'acheteur, calculés au taux saisi pour la vente. Ce taux est saisi à la main, vente par vente, par l'assistant(e) du département ; il reste modifiable jusqu'à l'édition des bordereaux, sans contrôle ni validation | les 12 assistant(e)s des départements |
| 2. Encaissements | les acheteurs paient par virement, par carte en salle ou en ligne par l'intermédiaire de PAYVERANE. Chaque matin, trois personnes du service rapprochent à la main les relevés de la banque et de PAYVERANE des bordereaux, puis cochent « payé » dans le logiciel. Cette case peut être cochée par toute personne du service, quel que soit le montant reçu, sans pièce jointe | service des comptes (huit personnes) |
| 3. Délivrance des lots | le magasin remet le lot à l'acheteur ou au transporteur dès que le bordereau apparaît « payé » dans le logiciel | magasiniers |
| 4. Reversements aux vendeurs | trente jours après la vente, une personne du service exporte du logiciel les lots vendus et payés, calcule dans un tableur le montant revenant à chaque vendeur (prix d'adjudication diminué des frais du vendeur), puis prépare le fichier des virements et le transmet elle-même par le portail de la banque. Au-delà de 50 k€, Mme Inès LORVANDE valide le virement dans le portail, au vu du seul montant. Le tableur, enregistré sur un serveur administré par TERMOLYS, n'est pas protégé : plusieurs personnes le modifient et aucune trace ne permet de savoir qui a changé quoi | service des comptes ; secrétaire générale au-delà de 50 k€ |
| 5. Coordonnées bancaires des vendeurs | elles sont enregistrées dans la fiche du vendeur du logiciel de gestion des ventes, sur simple demande du vendeur (courriel, téléphone ou formulaire). Vingt personnes peuvent les modifier : les huit personnes du service et les douze assistant(e)s des départements. Le journal des modifications du logiciel n'a jamais été activé : l'ancienne valeur, l'auteur et la date d'un changement ne sont pas conservés | 20 personnes |
| 6. Transmission au PGI | chaque mois, un fichier des totaux des bordereaux, des encaissements et des reversements est exporté du logiciel de gestion des ventes et importé à la main dans le PGI, sans contrôle des totaux | service des comptes |

En 2027, le service a traité environ 40 000 bordereaux d'acheteurs et environ 12 000 reversements aux vendeurs.

**B. Les incidents de 2027**

- **Mai 2027 – un lot délivré avant d'être payé** : un acheteur a réglé par virement un acompte de 5 k€ sur un bordereau de 30 k€ portant sur une montre ; une personne du service a coché « payé » en voyant arriver le virement. La montre a été remise au transporteur de l'acheteur, qui n'a jamais réglé le solde de 25 k€.
- **Septembre 2027 – un reversement viré sur un compte frauduleux** : un courriel, présenté comme venant d'un vendeur du département des bijoux et montres, demandait de modifier ses coordonnées bancaires. Une assistante du département les a modifiées le jour même, sans rappeler le vendeur. Le reversement de 90 k€ a été viré sur le nouveau compte et validé par la secrétaire générale au vu du montant. La fraude n'a été découverte que trois semaines plus tard, quand le vendeur a réclamé son argent ; la somme n'a pas été récupérée.
- **Novembre 2027 – des frais appliqués au mauvais taux** : lors d'une vente de vins et spiritueux, les frais de l'acheteur ont été calculés à 20 % au lieu de 25 %, taux repris par erreur d'une autre vente, sur environ 600 bordereaux. L'erreur a été repérée deux mois plus tard par M. VERNOSSAC : environ 40 k€ de frais n'ont pas été facturés. Personne n'a pu dire qui avait saisi le taux ni quand.

### ANNEXE 3.4 – Une IA pour repérer les objets douteux (offre de l'éditeur ICONALYS, mars 2028)

**A. Ce que propose ICONALYS**

- **Le principe** : avant la publication de chaque catalogue, l'outil compare automatiquement les images de chaque lot avec deux bases : une base internationale d'objets d'art signalés comme volés, consultée sous licence, et une base de faux repérés, constituée par ICONALYS avec les maisons de ventes qui utilisent déjà l'outil.
- **Le fonctionnement** : un modèle d'apprentissage automatique, entraîné sur plusieurs millions d'images d'objets, attribue à chaque lot un score de similarité, de 0 à 100, avec l'objet le plus proche de chaque base. Au-delà d'un score de 80, l'outil émet une alerte, accompagnée des images de l'objet rapproché, que l'expert doit vérifier. « Notre outil ne produit ni texte ni image : il compare. »
- **Les résultats annoncés** : « Chez nos clients, sur 100 000 lots analysés, l'outil a émis environ 2 000 alertes, dont environ 40 ont conduit à identifier un objet réellement volé ou faux. » ICONALYS ne dit pas combien d'objets volés ou faux l'outil n'a pas repérés.
- **Les limites indiquées en petits caractères** : la base de faux ne couvre aujourd'hui que les tableaux, les bijoux et les montres ; un objet volé qui n'a jamais été photographié ni signalé ne peut pas être reconnu ; les images très retouchées ou prises sous un angle inhabituel réduisent le score.
- **Les décisions** : l'outil n'écarte aucun lot de lui-même ; il signale, l'expert décide.
- **Les conditions** : abonnement de 60 k€ par an ; transmission à ICONALYS des images de tous les lots ; ICONALYS demande le droit de réutiliser ces images pour améliorer son modèle et enrichir sa base de faux.

**B. Les réactions**

- **M. Grégoire SALVATIER, président** : « Vendre un objet volé, c'est la pire atteinte à notre réputation. Si une machine peut nous l'éviter, je signe. »
- **Mme Colette DARMANGES, experte en céramiques** : « Mon département n'est pas couvert. Et si la machine ne dit rien, on se croira dispensé de chercher. »

### ANNEXE 3.5 – Les menaces et les acteurs (état des lieux établi par la DSI, avril 2028)

**A. Trois menaces**

| Menace | Faits de 2027 et du début de 2028 |
|---|---|
| M1 – Prise de contrôle de comptes d'enchérisseurs | en 2027, environ 150 comptes de l'application d'enchères ont été utilisés par des tiers, avec des mots de passe dérobés sur d'autres sites ; des enchères frauduleuses ont été portées sur 30 lots, dont les adjudications ont été annulées et les lots remis en vente ; plusieurs enchérisseurs de bonne foi, battus par ces enchères, ont cessé d'enchérir en ligne ; la connexion se fait par simple mot de passe et aucune connexion inhabituelle n'est signalée |
| M2 – Demandes frauduleuses de changement des coordonnées bancaires de vendeurs | 12 demandes frauduleuses reçues en 2027, dont une a abouti (reversement de 90 k€ perdu, annexe 3.3) ; 6 demandes au premier trimestre de 2028, rédigées dans un français parfait et reprenant le numéro de lot et le prix d'adjudication, publiés sur notre site |
| M3 – Rançongiciel sur la photothèque | les 350 000 images de la photothèque sont conservées sur les serveurs du siège, administrés par TERMOLYS ; la sauvegarde est faite chaque nuit sur un disque installé dans la même salle et relié en permanence au réseau ; il n'existe aucune copie hors ligne et aucune restauration n'a jamais été essayée ; sans images, aucun catalogue ne peut être publié. Ce risque ne s'est jamais réalisé chez nous ; en 2027, une maison de ventes d'une autre région a vu ses serveurs et ses sauvegardes chiffrés par un rançongiciel et n'a pu publier aucun catalogue pendant trois semaines |

**B. L'échelle de cotation retenue par le comité de direction**

| Niveau | Vraisemblance | Gravité |
|---|---|---|
| 1 | improbable : jamais survenu dans la profession | mineure : perte de moins de 10 k€ ; aucun client touché |
| 2 | possible : déjà survenu dans la profession, jamais chez nous | significative : perte de 10 à 50 k€ ; quelques clients touchés |
| 3 | probable : déjà survenu chez nous, ou tentatives connues | grave : perte de 50 à 500 k€ ; plus de 100 clients touchés ou une vente perturbée |
| 4 | très probable : survenu ou tenté plusieurs fois par an chez nous | critique : perte de plus de 500 k€ ; ventes arrêtées plus d'une semaine, ou écho dans la presse |

Conventions : le niveau de risque est le produit de la vraisemblance par la gravité. Un risque de niveau 9 ou plus est majeur et doit être traité dans les six mois ; de 4 à 8, il est significatif ; de 1 à 3, il est acceptable. Tout risque de gravité 4 est traité comme majeur, quelle que soit sa vraisemblance.

**C. Les acteurs aujourd'hui**

| Acteur | Rôle actuel en matière de sécurité |
|---|---|
| Associés (sept, dont le président) | se réunissent chaque mois ; n'abordent la sécurité qu'après un incident ; aucun risque n'a jamais été coté ni accepté |
| M. Grégoire SALVATIER, président | « La sécurité, je la confie à la DSI. » |
| Mme Inès LORVANDE, secrétaire générale | dirige le service des comptes des vendeurs et des acheteurs ; suit le contrat avec l'assureur |
| DSI (six personnes, dont vous) | administre les applications ; aucune règle de sécurité écrite, en dehors d'une charte informatique de 2015 signée à l'embauche ; aucun responsable de la sécurité du système d'information n'est désigné |
| M. Félix CASTRADEL, délégué à la protection des données, juriste à mi-temps | rattaché à la secrétaire générale ; n'a pas été informé de la prise de contrôle des comptes d'enchérisseurs |
| Éditeur du logiciel de gestion des ventes | héberge le logiciel et ses données ; personne ne sait quelles mesures de sécurité il applique |
| Agence PIXORANE | développe et maintient l'application d'enchères ; trois développeurs disposent d'un accès d'administrateur permanent aux comptes des enchérisseurs, jamais revu |
| ESN TERMOLYS | exploite les serveurs du siège (dont la photothèque et ses sauvegardes), le réseau et les postes de travail |
| Plateformes ORBALOT et VENDAVIO | gèrent leurs propres comptes d'enchérisseurs |
| Prestataire de paiement PAYVERANE | autorise et encaisse les paiements par carte en ligne |
| Salariés (150) | reçoivent chaque semaine des courriels d'hameçonnage ; aucune sensibilisation depuis 2015 |

Aucune cellule de crise n'est prévue et aucun exercice n'a été organisé. M. Antonin VERNOSSAC : « Nos prestataires sont payés pour s'occuper de la sécurité. »

### ANNEXE 3.6 – Le numérique de CORMAVEL Enchères (note de Mme Clémence LAURIÈGE, responsable du marketing, et constats de la DSI, avril 2028)

**A. Note de la responsable du marketing**

« Pour séduire les collectionneurs du monde entier, nos images doivent être les plus belles du marché : je souhaite généraliser la très haute définition et fournir à chaque canal (catalogue, site, application, ORBALOT, VENDAVIO) ses propres images en pleine définition. Je souhaite aussi lancer en 2029 une estimation assistée : un particulier photographie son objet avec son téléphone et reçoit en quelques secondes une fourchette d'estimation, calculée par un modèle d'apprentissage automatique entraîné sur nos résultats de ventes. Nous en attendons environ 20 000 demandes par an et de nouveaux vendeurs. »

**B. Constats de la DSI**

- **Les images** : depuis 2027, les lots des ventes cataloguées sont photographiés en très haute définition ; chaque image pèse environ quatre fois plus qu'auparavant, alors que les écrans des enchérisseurs n'en affichent qu'une petite partie. Plusieurs versions de chaque image sont conservées (originale, retouchée, recadrée pour le catalogue, réduite pour le site) ; le projet du marketing y ajouterait une copie en pleine définition pour l'application et pour chacune des deux plateformes. Le volume stocké par la photothèque a doublé en deux ans ; aucune image n'a jamais été supprimée.
- **Les vidéos des ventes** : les quelque 500 vidéos des ventes retransmises depuis 2022 (d'une à six heures chacune) sont toutes conservées, sans durée fixée, sur les serveurs du siège et sur le site internet. Moins d'une sur vingt a été regardée après la semaine qui a suivi la vente.
- **Les catalogues** : chacune des 90 ventes en salle a un catalogue imprimé, tiré en moyenne à 1 500 exemplaires et envoyé par la poste. Le catalogue numérique (environ 50 Mo) est joint aux courriels envoyés à environ 60 000 adresses, au lieu d'un lien vers le site. Selon une enquête de 2027, quatre destinataires du catalogue imprimé sur dix ne consultent que le catalogue en ligne.
- **Les équipements** : les 180 postes de travail sont remplacés tous les trois ans par TERMOLYS, qu'ils fonctionnent ou non ; les postes retirés sont repris par TERMOLYS, qui n'indique pas ce qu'ils deviennent.
- **L'accessibilité** : en 2027, le service client a reçu environ 60 réclamations de collectionneurs âgés ou malvoyants : les caractères de l'application d'enchères ne peuvent pas être agrandis, les contrastes sont faibles et les boutons d'enchère ne sont pas lus par les logiciels qui lisent l'écran à voix haute. Une vingtaine de ces collectionneurs ont cessé d'enchérir en ligne. L'agence PIXORANE n'a jamais reçu d'exigence d'accessibilité.
- **L'estimation assistée** : rien n'est prévu pour indiquer au particulier que l'estimation est produite automatiquement, ni pour la faire revoir par un expert avant un engagement, ni pour traiter les objets que le modèle connaît mal ; les photographies et les coordonnées des particuliers seraient conservées sans durée fixée.
- **La gouvernance** : personne n'est chargé du numérique responsable, aucun indicateur n'est suivi et le sujet n'a jamais été présenté aux associés.

**C. Les positions**

- **M. Grégoire SALVATIER, président** : « Nos collectionneurs âgés sont nos plus fidèles. Je ne veux pas qu'ils se sentent exclus de nos ventes en ligne. »
- **Mme Inès LORVANDE, secrétaire générale** : « Moins de catalogues imprimés, c'est surtout moins de dépenses. »
- **ESN TERMOLYS** : « Des postes neufs tous les trois ans, c'est moins de pannes pour vos équipes. »

### ANNEXE 3.7 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton…) ; ce n'est pas une norme d'exigences |
| Crypto-actifs | Règlement (UE) 2023/1114 du 31 mai 2023 sur les marchés de crypto-actifs (MiCA), applicable depuis le 30 décembre 2024 | il encadre l'offre au public de crypto-actifs, l'émission de jetons stables (jetons se référant à des actifs, jetons de monnaie électronique), l'agrément et les obligations des prestataires de services sur crypto-actifs, et les abus de marché ; aucun jeton n'est à classer dans une catégorie juridique |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026 ; application générale depuis le 2 août 2026 | approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui échangent avec un système d'IA) ; aucun classement d'un système n'est attendu |
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des vendeurs, des acheteurs et des enchérisseurs (identité, coordonnées bancaires, historique d'enchères), des particuliers qui demandent une estimation et des salariés sont des données personnelles ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées le temps nécessaire et protégées par des mesures de sécurité appropriées ; une violation de données présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures ; le délégué à la protection des données conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information fondé sur l'engagement de la direction, l'appréciation et le traitement des risques et l'amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques) |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI, en vigueur | méthode française d'appréciation et de traitement des risques numériques, en cinq ateliers, qui part des sources de risque et des scénarios, y compris ceux qui passent par l'écosystème (prestataires, fournisseurs) |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement, algorithmie et IA…) : vérifier l'utilité d'un service, le dimensionner au juste besoin et en limiter l'impact dès sa conception |
| Mesure d'une page web | EcoIndex (Collectif Conception Numérique Responsable) | note de A à G d'une page web, calculée à partir de sa complexité, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui ne mesure pas l'empreinte complète d'un service |
| Accessibilité numérique | notion de cours | capacité d'un service numérique à être utilisé par toutes les personnes, y compris âgées ou en situation de handicap (visuel, auditif, moteur, cognitif) : taille des caractères réglable, contrastes suffisants, compatibilité avec les logiciels de lecture d'écran, navigation sans souris ; aucune obligation n'est à déterminer |

### Travail à faire

L'assureur de CORMAVEL Enchères exige un audit du système d'information avant de renouveler son contrat, une jeune pousse propose plusieurs usages de la chaîne de blocs, la chaîne des bordereaux, des encaissements et des reversements a connu trois incidents en 2027, un éditeur propose une IA pour repérer les objets volés ou faux, trois menaces pèsent sur le système d'information sans que personne n'en soit chargé, et le numérique de l'entreprise n'est ni sobre ni accessible à tous. M. SALVATIER vous demande d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.7 ainsi que vos connaissances professionnelles.

**3.1 – Les conditions de réussite de l'audit demandé par l'assureur (2 points)**

Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, quatre facteurs de succès de l'audit demandé par PROTÉVANE Assurances, chacun assorti du point de vigilance propre au cas et de la mesure que vous proposez pour y répondre. Aucune démarche complète de la mission, aucun constat d'audit, aucune écriture, aucune règle comptable, aucun audit légal et aucun droit des assurances ne sont attendus.

**3.2 – Les propositions de PROVELYS (1,5 point)**

Après avoir distingué une chaîne de blocs d'une base de données partagée, rattachez chacune des quatre propositions de PROVELYS (annexe 3.2) à une catégorie d'application de la chaîne de blocs et des cryptoactifs, appréciez son intérêt pour le deuxième objectif de « CORMAVEL 2032 », puis indiquez, en la justifiant, celle que vous retenez. Aucun développement n'est attendu et aucun jeton n'est à classer dans une catégorie juridique.

**3.3 – La fiabilité des comptes des vendeurs et des acheteurs et l'IA de comparaison d'images (3,5 points)**

a) Après avoir défini la fiabilisation d'un système d'information de gestion, proposez, à partir de l'annexe 3.3, quatre mesures de fiabilisation de la chaîne des bordereaux, des encaissements et des reversements, portant respectivement sur les contrôles applicatifs, sur les interfaces, sur la séparation des tâches et sur la piste d'audit, en rattachant chacune à l'incident ou au défaut qu'elle aurait évité. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

b) Après avoir distingué l'apprentissage automatique de l'IA générative, appréciez, à partir de l'annexe 3.4, l'apport et les limites de l'outil d'ICONALYS pour repérer les objets volés ou faux, puis énoncez trois conditions auxquelles vous le retiendriez. Aucun développement et aucun classement de l'outil au regard de l'AI Act ne sont attendus.

**3.4 – La politique de cybersécurité et les rôles de chacun (3,5 points)**

a) Après avoir défini une politique de cybersécurité fondée sur l'analyse des risques, cotez, avec l'échelle de l'annexe 3.5, les trois menaces décrites, en justifiant la vraisemblance et la gravité retenues, puis proposez les objectifs et les règles de la politique de cybersécurité de CORMAVEL Enchères face à ces trois risques ; vous l'illustrerez par un indicateur d'efficacité précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

b) Répartissez, dans un tableau, les rôles et les responsabilités en matière de sécurité des systèmes critiques de CORMAVEL Enchères (logiciel de gestion des ventes, application d'enchères, photothèque) entre les associés, le président, la secrétaire générale, la DSI, un responsable de la sécurité du système d'information à désigner, le délégué à la protection des données, les salariés et les prestataires, puis justifiez le rattachement que vous proposez pour le responsable de la sécurité du système d'information. Aucun assujettissement à un texte sur la cybersécurité n'est à déterminer et aucun type de contrat n'est à discuter.

**3.5 – Un numérique sobre, accessible et éthique (3,5 points)**

a) Après avoir distingué la sobriété numérique de la seule économie d'énergie, proposez, à partir de l'annexe 3.6, une stratégie SI responsable pour CORMAVEL Enchères, fondée sur trois principes de durabilité et de sobriété appliqués respectivement aux images, aux vidéos des ventes et aux équipements. Aucun calcul d'empreinte n'est attendu.

b) Après avoir défini une gouvernance du système d'information orientée RSE, proposez celle de CORMAVEL Enchères : son instance et ses acteurs, une règle d'inclusion et d'accessibilité pour l'application d'enchères, deux règles éthiques pour l'estimation assistée et un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune obligation d'accessibilité n'est à déterminer et aucun classement de l'outil d'estimation au regard de l'AI Act n'est attendu.
