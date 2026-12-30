# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 144

**DOSSIER 3 – ÉVALUER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 48, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en juin 2029. La CCI Arvelonne-Tréfanges est une chambre de commerce et d'industrie territoriale, établissement public dont l'assemblée générale réunit 40 chefs d'entreprise élus. Elle est née le 1er janvier 2022 de la fusion de deux chambres voisines, celle d'Arvelonne, une ville moyenne du nord-ouest de la France où se trouve son siège, et celle de Tréfanges, où elle conserve un campus et une antenne. Son territoire compte 46 000 entreprises du commerce, de l'industrie et des services. La chambre exerce trois métiers : l'appui aux entreprises (création et transmission, développement international et délivrance des documents pour l'export, transitions écologique et numérique), avec 9 500 entreprises accompagnées en 2028 ; la formation, avec une école de commerce et de gestion de 1 100 étudiants, un centre de formation d'apprentis (CFA) de 1 400 apprentis et 6 000 stagiaires de formation continue par an ; la gestion du parc des expositions et du centre des congrès d'Arvelonne, qui accueillent 120 manifestations et 350 000 visiteurs par an. En 2028, ses ressources ont atteint 64 M€, dont 34 M€ pour la formation, 12 M€ pour le parc des expositions et le centre des congrès, 7 M€ de prestations aux entreprises, 9 M€ de ressource fiscale affectée et 2 M€ d'autres produits. La chambre emploie 480 collaborateurs permanents (160 dans la formation, 120 dans l'appui aux entreprises, dont 38 conseillers d'entreprise, 70 au parc des expositions et au centre des congrès, 130 dans les fonctions support) et fait appel à 260 intervenants vacataires. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet de mandature « Entreprendre 2031 », adopté par l'assemblée générale en 2027, fixe quatre objectifs : offrir aux entreprises un guichet unique sur tout le territoire ; former aux métiers que recherchent les entreprises locales ; accompagner la transition écologique et numérique des PME ; maîtriser les coûts et sécuriser les services après la fusion. La direction des systèmes d'information, de 22 personnes, gère un système d'information encore marqué par la fusion : deux logiciels de gestion de la relation avec les entreprises, un par ancienne chambre ; deux logiciels de gestion de la formation (inscriptions, plannings, contrats d'apprentissage, facturation), dont le remplacement par un logiciel unique est en cours ; un portail Internet unique depuis 2024, avec des services en ligne (inscriptions, demandes de documents pour l'export) ; une plateforme de formation à distance ; un logiciel de gestion des manifestations et de la billetterie du parc des expositions ; un progiciel de gestion commun depuis 2023 pour la comptabilité, les achats et la paie. L'hébergement, le centre de services et la gestion des postes de travail sont confiés à une entreprise de services du numérique (ESN) par un contrat d'infogérance. Les dépenses du système d'information se sont élevées à environ 3,6 M€ en 2028.

Vous êtes le directeur (la directrice) de la performance et du numérique de la chambre, recruté(e) en septembre 2028 après dix ans dans un cabinet d'audit et de conseil, et rattaché(e) à la directrice générale, Mme Corinne VALMESSAC. Le président, M. Gérald TRAMBERT, dirigeant d'une PME de mécanique de précision, est élu par l'assemblée générale ; le directeur des systèmes d'information, M. Kévin ORDALIER, vous est rattaché. La directrice générale vous confie trois travaux : orienter, piloter et organiser le système d'information de la chambre (dossier 1) ; modéliser, traiter et valoriser les données et analyser les coûts du SI (dossier 2) ; évaluer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de la CCI Arvelonne-Tréfanges et chiffres clés

La CCI Arvelonne-Tréfanges est une chambre de commerce et d'industrie territoriale, établissement public né le 1er janvier 2022 de la fusion de la chambre d'Arvelonne et de celle de Tréfanges, deux chambres voisines. Son siège est à Arvelonne, ville moyenne du nord-ouest de la France ; elle conserve un campus et une antenne à Tréfanges, ville du même territoire. Son assemblée générale réunit 40 chefs d'entreprise élus ; elle a élu président M. Gérald TRAMBERT, dirigeant d'une PME de mécanique de précision. La directrice générale, Mme Corinne VALMESSAC, dirige les services de la chambre. Le directeur (la directrice) de la performance et du numérique, recruté(e) en septembre 2028, lui est rattaché(e) ; M. Kévin ORDALIER, directeur des systèmes d'information, est rattaché au directeur (à la directrice) de la performance et du numérique. Mme Laurence BRAQUENEL dirige l'appui aux entreprises, M. Olivier PELTRIAUX la formation, et M. Julien MARSANGIER le parc des expositions et le centre des congrès. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**La chambre en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Territoire | 46 000 entreprises du commerce, de l'industrie et des services |
| Appui aux entreprises | création et transmission, développement international et délivrance des documents pour l'export, transitions écologique et numérique ; 9 500 entreprises accompagnées ; 38 conseillers d'entreprise, répartis entre Arvelonne et Tréfanges |
| Formation | école de commerce et de gestion : 1 100 étudiants ; centre de formation d'apprentis (CFA) : 1 400 apprentis ; formation continue : 6 000 stagiaires par an ; deux campus, à Arvelonne et à Tréfanges |
| Parc des expositions et centre des congrès d'Arvelonne | 120 manifestations et 350 000 visiteurs par an |
| Ressources | 64 M€ : formation 34 M€ ; parc des expositions et centre des congrès 12 M€ ; prestations aux entreprises 7 M€ ; ressource fiscale affectée 9 M€ ; autres produits 2 M€ |
| Collaborateurs permanents | 480 : formation 160 ; appui aux entreprises 120, dont 38 conseillers d'entreprise ; parc des expositions et centre des congrès 70 ; fonctions support 130, dont les 22 personnes de la direction des systèmes d'information (DSI) |
| Intervenants vacataires | 260 |
| Dépenses du système d'information | environ 3,6 M€ |

**Le système d'information en quelques lignes**

- **Relation avec les entreprises** : le logiciel A, hérité de l'ancienne chambre d'Arvelonne, et le logiciel B, hérité de l'ancienne chambre de Tréfanges, chacun avec son propre fichier des entreprises.
- **Gestion de la formation** (inscriptions, plannings, contrats d'apprentissage, facturation) : le logiciel C au campus d'Arvelonne et le logiciel D au campus de Tréfanges ; leur remplacement par un logiciel unique de gestion de la formation est en cours.
- **Autres applications** : un portail Internet unique depuis 2024, avec des services en ligne (inscriptions, demandes de documents pour l'export) ; une plateforme de formation à distance ; un logiciel de gestion des manifestations et de la billetterie du parc des expositions ; un progiciel de gestion commun depuis 2023 pour la comptabilité, les achats et la paie.
- **Exploitation** : l'hébergement, le centre de services et la gestion des postes de travail sont confiés à une entreprise de services du numérique, l'ESN infogérante, par un contrat d'infogérance.

**Le projet de mandature « Entreprendre 2031 » (adopté par l'assemblée générale en 2027)**

1. Offrir aux entreprises un guichet unique sur tout le territoire.
2. Former aux métiers que recherchent les entreprises locales.
3. Accompagner la transition écologique et numérique des PME.
4. Maîtriser les coûts et sécuriser les services après la fusion.

### ANNEXE 3.1 – La délivrance des documents pour l'export (revue du processus conduite par Mme Élodie CARVENNEC, contrôleuse de gestion, avec les agents des deux sites, mai 2029)

**A. Le processus**

La chambre délivre aux entreprises exportatrices du territoire des documents pour l'export : certificats et visas de documents commerciaux que demandent certains pays de destination. Six agents y sont affectés, quatre à Arvelonne et deux à Tréfanges.

| Étape | Ce qui se passe |
|---|---|
| Dépôt | l'entreprise dépose sa demande sur le service en ligne du portail, avec ses pièces (facture commerciale, liste de colisage, justificatifs) ; chacune des 1 200 entreprises exportatrices qui l'utilisent dispose d'un seul compte |
| Contrôle | un agent vérifie la cohérence de la demande et des pièces ; la procédure écrite prévoit en outre un contrôle approfondi d'une demande sur dix, avec des justificatifs complémentaires |
| Signature | l'agent signe le document par signature électronique |
| Délivrance | l'entreprise télécharge le document signé depuis le service en ligne |

**B. Les volumes et les délais de 2028**

| Site | Demandes traitées | Agents | Délai moyen de délivrance |
|---|---|---|---|
| Arvelonne | 16 000 | 4 | 1 jour ouvré |
| Tréfanges | 8 000 | 2 | 3 jours ouvrés |
| **Total** | **24 000** | **6** | — |

Le portail annonce aux entreprises une délivrance « en un jour ouvré ».

**C. Les constats de la revue**

- **Des comptes partagés** : dans 480 des 1 200 entreprises, plusieurs salariés, jusqu'à huit, utilisent le même identifiant ; on ne sait pas qui a déposé une demande. En 2028, une demande a été déposée avec le compte d'une entreprise par un salarié qui l'avait quittée trois mois plus tôt.
- **Une signature partagée** : à Tréfanges, les deux agents signent avec la carte de signature électronique de la responsable du site, installée sur un seul poste ; quand ce poste est occupé ou que la responsable est absente, les documents attendent.
- **Des contrôles sans trace** : aucun enregistrement ne dit quelles demandes ont fait l'objet du contrôle approfondi, ni avec quel résultat. Les agents d'Arvelonne disent choisir les demandes « au hasard », ceux de Tréfanges contrôler « toutes celles des nouveaux clients ». En 2028, trois documents ont été délivrés sur la base de factures falsifiées, signalées par les services d'un pays de destination ; personne ne peut dire si ces demandes avaient été contrôlées.
- **Des pièces gardées sans limite** : les demandes et leurs pièces sont conservées depuis 2015, sans durée fixée : environ 900 000 fichiers, qui comportent les noms et les coordonnées de dirigeants et de salariés des entreprises et de leurs clients étrangers.
- **Un archivage sans clause** : les demandes antérieures à 2024 de l'ancienne chambre de Tréfanges sont archivées par une société d'archivage, selon un contrat signé en 2019 qui ne dit rien de la sécurité ni de la confidentialité des données, du lieu où elles sont stockées, ni de leur restitution ou de leur suppression.
- **Un registre des traitements périmé** : les registres des deux anciennes chambres n'ont pas été fusionnés ni mis à jour depuis la fusion ; le service en ligne ouvert en 2024 n'y figure pas.

Aucun droit douanier, aucune règle sur l'origine des marchandises, aucune norme d'audit et aucun audit légal ne sont attendus.

### ANNEXE 3.2 – Questions des commerçants et des PME (recueillies par M. Fabien DORLANGE, conseiller d'entreprise chargé de la transition numérique, pour un atelier d'information prévu en septembre 2029)

**A. Les questions**

1. **Le gérant d'une boutique de cycles d'Arvelonne** : « Un prestataire me propose un terminal pour accepter les paiements en cryptoactifs : il reçoit les cryptoactifs du client, les échange aussitôt contre des euros et me verse les euros le lendemain, contre une commission de 1,5 %. Dois-je obtenir une autorisation ? Quels risques est-ce que je prends ? »
2. **La dirigeante d'une PME qui importe des composants d'un fournisseur établi hors de l'Union européenne** : « Un intermédiaire nous propose de payer notre fournisseur en jetons adossés à l'euro, “aussi sûrs que des euros et plus rapides qu'un virement”. Il ne nous dit pas qui les émet. Pouvons-nous lui faire confiance ? »
3. **Les deux fondateurs d'une jeune entreprise, société par actions simplifiée** : « Notre plateforme de location de matériel entre artisans n'est pas encore ouverte. Nous voulons lever 2 M€ auprès du public, partout en France, en émettant nos propres jetons, qui donneront accès à la plateforme à prix réduit. Que devons-nous faire ? »

**B. « Ce prestataire est-il autorisé ? »**

Deux prestataires démarchent les commerçants du territoire :
- le prestataire 1 se présente comme « enregistré en France depuis 2021 auprès de l'autorité des marchés financiers » ; il n'a pas demandé d'autre autorisation depuis ;
- le prestataire 2 se présente comme « agréé en 2025 par l'autorité compétente d'un autre État membre de l'Union », et propose ses services en France.

**C. Le projet de fiche de M. DORLANGE pour l'atelier (extrait)**

« Exigez toujours un prestataire dont la plateforme est conforme à la norme ISO 22739 : c'est la garantie d'une plateforme sûre, contrôlée par un organisme indépendant. »

Aucun cryptoactif ni aucun prestataire réel n'est en cause. Aucune analyse juridique, aucune fiscalité et aucune écriture ne sont attendues.

### ANNEXE 3.3 – Les usurpations et la proposition de l'ESN infogérante (note de M. Kévin ORDALIER et résultats du pilote, juin 2029)

**A. Les incidents du début de 2029**

- **De faux courriels au nom de la chambre** : à partir du lundi 15 janvier 2029, des entreprises du territoire ont reçu des courriels qui imitaient ceux de la chambre (logo, signature d'un conseiller, adresse d'expédition différente d'un seul caractère). Ils réclamaient 290 € pour une prétendue « inscription obligatoire 2029 au registre des entreprises exportatrices », payable par un lien. En deux semaines, 180 entreprises ont appelé la chambre ; au moins 30 avaient payé.
- **Un compte de conseiller compromis** : le vendredi 9 février 2029, un conseiller d'entreprise de Tréfanges a saisi son mot de passe sur une fausse page de connexion. Dans la nuit du samedi 10 février, son compte de messagerie a envoyé environ 4 000 courriels piégés à des contacts d'entreprises. L'incident n'a été découvert que le lundi 12 février au matin, par les appels des entreprises, environ 36 heures plus tard ; la DSI a mis trois jours à reconstituer ce qui s'était passé à partir des journaux de la messagerie, du portail et des postes de travail, que l'ESN infogérante conserve 90 jours et que personne ne consulte en dehors des incidents.
- La double authentification n'est activée que pour 20 % des comptes de messagerie.

**B. La proposition de l'ESN infogérante (mars 2029)**

L'ESN propose un service de détection augmenté par l'intelligence artificielle, sous forme d'abonnement de trois ans :
- **filtrage des courriels** entrants par un modèle d'apprentissage automatique (contenu, expéditeur, liens, imitation de l'identité de la chambre) ;
- **analyse comportementale des comptes** : le service apprend les habitudes de chaque compte (horaires, lieux de connexion, volumes envoyés ou téléchargés) et signale les écarts ;
- **corrélation des journaux** de la messagerie, du portail et des postes de travail, pour relier entre eux des événements isolés ;
- chaque alerte porte un score de risque de 0 à 100 ; l'ESN propose de **bloquer automatiquement** les comptes et de supprimer les courriels dont le score dépasse un seuil, sans examen par une personne ;
- le modèle est entraîné sur les données de l'ensemble des clients de l'ESN, dont celles de la chambre ; courriels et journaux sont copiés sur la plateforme d'un sous-traitant de l'ESN, dont la proposition ne précise ni la localisation ni la durée de conservation ; en fin de contrat, ni les règles de détection ni l'historique des alertes ne seraient restitués.

**C. Les résultats du pilote (1er mars - 31 mai 2029, sur les comptes des 480 collaborateurs permanents)**

Les comptes des 260 intervenants vacataires et ceux des apprenants sur la plateforme de formation à distance étaient hors du pilote. Pendant le pilote, les courriels jugés malveillants étaient mis à l'écart sans être supprimés, et pouvaient être récupérés sur demande ; les alertes sur les comptes étaient examinées par la DSI, sans blocage automatique des comptes.

| Élément | Résultat |
|---|---|
| Courriels reçus par la chambre | 1 200 000 |
| Courriels bloqués comme malveillants | 36 000, dont 2 000 qui imitaient la chambre |
| Courriels légitimes bloqués à tort | 300, dont 40 demandes de documents pour l'export, retrouvées après réclamation des entreprises |
| Alertes émises | 1 500, soit environ 500 par mois |
| dont vraies menaces | 150 (10 %), dont trois comptes compromis, détectés et suspendus en moins d'une heure chacun |
| dont fausses alertes | 1 350 (90 %) : conseillers en déplacement, envois groupés de la lettre d'information, connexions de nuit des équipes du parc pendant les montages des manifestations |
| Menace manquée | 1 : le compte d'un intervenant vacataire dont la mission était terminée a servi, depuis l'étranger, à télécharger les coordonnées de 400 apprenants sur la plateforme de formation à distance ; l'accès a été découvert par hasard trois semaines plus tard |
| Reconstitution d'un incident à partir des journaux corrélés | environ deux heures, contre trois jours en février |
| Temps consacré à l'examen des alertes | environ deux jours par semaine pour un ingénieur de la DSI |

En avril 2029, une nouvelle vague de faux courriels au nom de la chambre a visé les entreprises : le service, qui n'analyse que les courriels reçus par la chambre, ne l'a pas vue ; 60 entreprises ont appelé la chambre.

**D. Deux positions**

- **L'ESN infogérante** : « Avec le blocage automatique, vous n'aurez plus à examiner les alertes : l'intelligence artificielle s'en charge. »
- **M. Kévin ORDALIER** : « Le pilote nous a montré ce que nous ne voyions pas. Mais je ne peux pas consacrer deux jours par semaine aux alertes. »

Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune qualification pénale et aucune analyse des coûts ne sont attendus ; aucun produit n'est à choisir.

### ANNEXE 3.4 – Deux politiques héritées et l'analyse des risques de 2028 (extraits et note de M. Kévin ORDALIER, mai 2029)

**A. Les documents hérités des deux anciennes chambres**

| Élément | Ancienne chambre d'Arvelonne | Ancienne chambre de Tréfanges |
|---|---|---|
| Document | politique de sécurité du système d'information de 40 pages, adoptée en 2017, jamais revue | charte informatique de 4 pages, adoptée en 2019 |
| Approbation | signée par le président de l'ancienne chambre | signée par chaque collaborateur à son arrivée |
| Contenu | objectifs, rôles, règles techniques détaillées, dont une partie décrit des équipements et des logiciels qui n'existent plus | règles d'usage des postes, de la messagerie et d'Internet ; rien sur les données, les prestataires ni les incidents |
| Publics couverts | collaborateurs permanents d'Arvelonne | collaborateurs permanents de Tréfanges |

**B. Les publics qu'aucun document ne couvre**

| Public | Ce qu'il utilise |
|---|---|
| 260 intervenants vacataires | messagerie de la chambre, plateforme de formation à distance, postes des salles de cours |
| 1 100 étudiants, 1 400 apprentis et 6 000 stagiaires de formation continue par an | plateforme de formation à distance, salles informatiques, réseau sans fil des deux campus |
| Exposants et congressistes des 120 manifestations annuelles | réseau sans fil du parc des expositions et du centre des congrès |

**C. L'organisation actuelle**

- Personne n'est chargé de la sécurité du système d'information à plein temps : un ingénieur de la DSI y consacre environ 20 % de son temps.
- Mme Nathalie TESSERVAL, juriste, est la personne chargée de la protection des données de la chambre.
- L'ESN infogérante applique ses propres règles de sécurité ; ce que la chambre attend d'elle n'est écrit nulle part.
- En 2028, 30 % des collaborateurs et des vacataires ont suivi une sensibilisation à la sécurité ; aucune procédure commune ne dit quoi faire en cas d'incident.

**D. L'analyse des risques de novembre 2028 (conduite par la DSI avec l'ESN infogérante, selon une démarche inspirée d'EBIOS Risk Manager)**

Vraisemblance (V) et gravité (G) notées de 1 (faible) à 4 (très élevée) ; niveau retenu par la DSI : élevé, moyen ou faible.

| Risque | Ce qui le rend possible | V | G | Niveau |
|---|---|---|---|---|
| R1 – Prise de contrôle de comptes de messagerie et du portail par hameçonnage | double authentification activée pour 20 % des comptes ; 30 % des collaborateurs et des vacataires sensibilisés | 4 | 3 | élevé |
| R2 – Rançongiciel sur les applications hébergées (gestion de la formation, billetterie, progiciel commun) | sauvegardes copiées chaque nuit d'une salle d'hébergement à l'autre, sur le même réseau ; dernier exercice de restauration en 2021 | 3 | 4 | élevé |
| R3 – Accès frauduleux au service des documents pour l'export | identifiants partagés dans les entreprises ; carte de signature partagée à Tréfanges | 3 | 3 | élevé |
| R4 – Intrusion depuis les réseaux sans fil ouverts aux publics externes | un même réseau sans fil sert aux exposants, aux congressistes et à certains postes des équipes du parc ; mot de passe unique affiché dans les halls | 3 | 2 | moyen |
| R5 – Accès aux données des apprenants par des comptes qui auraient dû être fermés | comptes de 900 anciens vacataires et stagiaires encore actifs sur la plateforme de formation à distance | 2 | 3 | moyen |
| R6 – Panne prolongée de la liaison du campus de Tréfanges | une seule liaison ; une panne de quatre heures en 2027 | 1 | 3 | faible |

**E. Deux positions**

- **Mme Corinne VALMESSAC** : « Je veux une seule politique pour la chambre, que je présenterai au bureau, et que chacun, collaborateur, vacataire, apprenant ou exposant, puisse comprendre pour ce qui le concerne. »
- **M. Kévin ORDALIER** : « Nous n'avons ni le temps ni la personne pour piloter la sécurité ; on nous demande surtout d'acheter des outils. »

Aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucun atelier détaillé de la méthode ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.

### ANNEXE 3.5 – La plateforme de données de durabilité (note de Mme Laurence BRAQUENEL, directrice de l'appui aux entreprises, mai 2029)

**A. La demande des grands groupes clients**

Trois grands groupes industriels, désignés ici comme les groupes P, Q et R, achètent à environ 600 PME du territoire. Ce sont des groupes cotés de plus de 1 000 salariés et de plus de 450 M€ de chiffre d'affaires consolidé, qui publient depuis l'exercice 2024 un état de durabilité conforme aux ESRS. Chaque année, chacun envoie à ses fournisseurs son propre questionnaire : 120 questions sur le portail des fournisseurs du groupe P, 80 sur un tableur pour le groupe Q, 150 sur la plateforme d'un prestataire pour le groupe R. Ils demandent, avec des définitions et des dates différentes, la consommation d'énergie et d'eau, les déchets, les effectifs par type de contrat, les accidents du travail, les heures de formation et les politiques environnementales et sociales ; seul le groupe Q exige des justificatifs.

**B. L'enquête de la chambre (mars 2029, 200 PME fournisseurs de 10 à 250 salariés)**

| Constat | Résultat |
|---|---|
| PME qui répondent aux questionnaires d'au moins deux des trois groupes | 140 sur 200, soit 70 % |
| Temps consacré chaque année aux questionnaires | 6 jours en moyenne par PME |
| Réponses préparées sur tableur, sans outil dédié | 80 % des PME |
| Données déclarées sous forme d'estimations, sans justificatif conservé | 60 % des données |
| PME qui ont communiqué, pour la même année, des chiffres différents à deux groupes | 35 % des PME |
| PME dont des réponses ont été refusées par le groupe Q faute de justificatif | 15 PME |

**C. Témoignages**

- **La dirigeante d'un fabricant d'emballages de 70 salariés** : « Chaque client veut ses chiffres, à sa façon et à sa date. Ma consommation d'énergie de 2028 n'est pas la même dans les trois questionnaires, parce que chacun la définit autrement. »
- **Un acheteur du groupe P** : « Nous devons pouvoir montrer d'où viennent les chiffres de nos fournisseurs. Une estimation sans justificatif ne nous sert à rien. »
- **Le dirigeant d'un sous-traitant de chaudronnerie de 120 salariés** : « Le groupe R me pose 150 questions, bien plus que les autres. Dois-je toutes y répondre ? Et je ne veux pas que mes concurrents voient mes chiffres. »

**D. Le projet de la direction de l'appui aux entreprises**

- Une plateforme en ligne, proposée par la chambre aux PME du territoire, sur laquelle chaque PME saisit une fois par an ses données de durabilité selon une grille commune, fondée sur la norme volontaire VSME, et dépose ses justificatifs (factures d'énergie, registres, attestations).
- Des contrôles automatiques à la saisie ; la PME choisit les groupes clients qui peuvent consulter ses données.
- Objectif : 300 PME inscrites en 2030, 800 en 2031.
- Les groupes souhaitent que la chambre « garantisse » les chiffres. La chambre ne publie aucun état de durabilité et ne vérifie pas les états de durabilité de ses entreprises.
- Questions ouvertes : qui est responsable des données saisies ; combien de temps les garder ; que faire quand une PME corrige une donnée déjà consultée par un groupe.

Aucun chiffrage du projet n'est fourni ni attendu ; aucun calcul d'émissions, aucun code d'exigence ni aucun point de données des ESRS ne sont attendus ; aucun assujettissement n'est à déterminer.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des dirigeants et des salariés des entreprises, des apprenants, des exposants et des visiteurs, des collaborateurs et des vacataires sont des données personnelles ; elles sont collectées pour une finalité déterminée, limitées à ce qui est nécessaire, exactes, conservées pendant une durée définie et protégées par des mesures de sécurité appropriées ; le responsable du traitement tient un registre des traitements, encadre par un contrat écrit les prestataires qui traitent des données pour son compte (sécurité, confidentialité, restitution ou suppression des données en fin de contrat) et conduit une analyse d'impact avant un traitement susceptible d'engendrer un risque élevé (par exemple une surveillance systématique, un usage innovant ou un traitement à grande échelle) ; aucune analyse juridique n'est attendue |
| Cryptoactifs | Règlement (UE) 2023/1114 du 31 mai 2023 (MiCA), applicable depuis le 30 décembre 2024, et depuis le 30 juin 2024 pour les jetons stables | le règlement encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les prestataires de services sur cryptoactifs ; les jetons de monnaie électronique visent à conserver une valeur stable en se référant à une seule monnaie officielle, comme l'euro : ils ne peuvent être émis que par un établissement de crédit ou un établissement de monnaie électronique ; l'offre au public d'autres cryptoactifs, dont les jetons qui donnent accès à un service de leur émetteur, est réservée aux personnes morales qui ont rédigé, notifié et publié un document d'information, le livre blanc, sauf offre faite à moins de 150 personnes par État membre, offre d'au plus 1 million d'euros sur douze mois ou offre réservée aux investisseurs qualifiés ; les prestataires de services sur cryptoactifs (conservation pour le compte de clients, échange de cryptoactifs contre des euros, transfert…) doivent être agréés, les établissements déjà régulés pouvant fournir ces services après une simple notification ; l'agrément obtenu dans un État membre vaut dans toute l'Union ; depuis le 2 juillet 2026, seuls les prestataires agréés selon ce règlement peuvent exercer en France ; les cryptoactifs qui sont des instruments financiers en sont exclus ; aucune analyse juridique n'est attendue |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, portefeuille, jeton…) ; ce n'est ni une norme d'exigences ni une norme certifiable |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), en vigueur, application échelonnée | approche par les risques ; depuis le 2 février 2025, certaines pratiques sont interdites et les organisations qui utilisent des systèmes d'IA doivent assurer un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent ; les obligations des systèmes à haut risque de l'annexe III (dont certains usages dans l'emploi et la gestion des personnes au travail) ont été reportées au 2 décembre 2027 par le règlement (UE) 2026/1744 du 8 juillet 2026 : gestion des risques, qualité des données, documentation, journalisation, contrôle humain ; le classement d'un outil n'est pas à établir |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale d'application volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, amélioration continue ; son annexe A propose 93 mesures (organisationnelles, liées aux personnes, physiques et technologiques) |
| Mesures de sécurité | ISO/IEC 27002:2022, en vigueur | guide de mise en œuvre des 93 mesures, qui ne fixe pas d'exigences : 37 mesures organisationnelles, 8 liées aux personnes, 14 physiques et 34 technologiques |
| Appréciation des risques numériques | EBIOS Risk Manager, version 1.5 (2024), méthode publiée par l'Agence nationale de la sécurité des systèmes d'information | méthode d'appréciation et de traitement des risques numériques en cinq ateliers, qui prend en compte l'écosystème de l'organisation (prestataires, partenaires) |
| Information de durabilité | Directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 du 24 février 2026, en vigueur depuis le 18 mars 2026 et non encore transposée en France | les entreprises dans le champ de la directive publient un état de durabilité, dans une section distincte du rapport de gestion ; il est fondé sur la double matérialité (impacts de l'entreprise sur l'environnement et les personnes, effets des enjeux de durabilité sur l'entreprise) et couvre sa chaîne de valeur ; les groupes P, Q et R de l'annexe 3.5 publient un tel état ; la chambre n'en publie aucun, et aucun assujettissement n'est à déterminer |
| Normes de publication | Règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées) | normes européennes d'information en matière de durabilité : normes transversales et normes thématiques (environnement, social, gouvernance) ; applicables aux exercices ouverts à compter du 1er janvier 2027, au choix avec la version précédente pour un exercice 2026 |
| Norme volontaire | Règlement délégué (UE) 2026/1560, norme volontaire de reporting de durabilité pour les PME (VSME), en vigueur | norme que les entreprises qui ne sont pas tenues de publier un état de durabilité peuvent appliquer volontairement, notamment pour répondre à leurs clients ; plafond d'information dans la chaîne de valeur : une entreprise qui publie un état de durabilité ne peut exiger d'une entreprise de sa chaîne de valeur qui compte 1 000 salariés au plus d'autres informations que celles prévues par cette norme ; l'entreprise ainsi protégée peut refuser de communiquer davantage |

### Travail à faire

La délivrance des documents pour l'export repose sur des comptes et une signature partagés et sur des contrôles sans trace ; les commerçants et les PME s'interrogent sur les cryptoactifs ; de faux courriels et un compte compromis ont visé les entreprises au nom de la chambre, et l'ESN infogérante propose un service de détection fondé sur l'intelligence artificielle ; la chambre n'a, pour sa sécurité, que deux documents hérités de la fusion ; ses PME peinent à répondre aux questionnaires de durabilité de leurs grands clients. Mme Corinne VALMESSAC vous demande d'évaluer, de sécuriser et de rendre durable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La délivrance des documents pour l'export (2 points)**

Après avoir présenté les critères de performance et de conformité sur lesquels s'appuie l'évaluation d'un système d'information lors d'un audit, évaluez, à partir des annexes 3.1 et 3.6, la délivrance des documents pour l'export selon les quatre critères suivants : la fiabilité, l'efficacité, la sécurité et la conformité au RGPD. Pour chaque critère, présentez un constat tiré de l'annexe et une recommandation. Indiquez enfin ce qu'exigerait une piste d'audit fiable de ce processus.

Aucun droit douanier, aucune norme d'audit et aucun audit légal ne sont attendus.

**3.2 – Les cryptoactifs expliqués aux commerçants et aux PME (1,5 point)**

Après avoir présenté le cadre réglementaire émergent des cryptoactifs (règlement MiCA et norme ISO 22739, en principe), répondez, à partir des annexes 3.2 et 3.6, aux trois questions des commerçants et des PME, puis dites si chacun des deux prestataires est autorisé à exercer en France et corrigez le projet de fiche de M. DORLANGE.

Aucune analyse juridique, aucune fiscalité et aucune écriture ne sont attendues.

**3.3 – L'intelligence artificielle au service de la détection (3,5 points)**

Après avoir présenté les apports de l'intelligence artificielle à la détection et à la prévention des risques (filtrage des courriels, analyse comportementale des comptes, corrélation des journaux) et ses limites, appréciez, à partir des annexes 3.3 et 3.6, la proposition de l'ESN infogérante au vu du pilote : présentez deux apports et trois limites, chiffrés ou argumentés. Posez ensuite quatre conditions de mise en œuvre (supervision humaine, données, réversibilité, RGPD et AI Act en principe), puis formulez votre recommandation.

Aucun test technique de sécurité, aucune qualification pénale et aucune analyse des coûts ne sont attendus.

**3.4 – La politique de sécurité commune de la chambre (3,5 points)**

Après avoir présenté la démarche d'élaboration d'une politique de sécurité du système d'information fondée sur l'analyse des risques, proposez, à partir des annexes 3.4 et 3.6, la politique de sécurité commune de la chambre : ses objectifs, son périmètre (publics compris), ses principes et son organisation ; quatre mesures, rattachées chacune à un risque de l'analyse de 2028 et assorties chacune d'un indicateur d'efficacité, dont un précisé par sa formule, sa source, sa fréquence, sa cible et son axe ; enfin, la charte et la sensibilisation adaptées aux publics externes à la chambre.

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – La plateforme de données de durabilité des PME (3,5 points)**

Après avoir présenté les exigences de collecte, de traçabilité et de fiabilité des données de durabilité et le rôle du système d'information et de la DSI, proposez, à partir des annexes 3.5 et 3.6, les exigences de la plateforme, à raison d'une exigence pour chacun des cinq domaines suivants : les données, les preuves, les contrôles, la traçabilité et l'accès des groupes clients. Précisez la place de la norme volontaire VSME dans le projet, puis proposez deux indicateurs de suivi de la plateforme, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun calcul d'émissions, aucun code d'exigence ni aucun point de données des ESRS et aucun chiffrage du projet ne sont attendus ; aucun assujettissement n'est à déterminer.
