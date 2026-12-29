# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 128

**DOSSIER 2 – ORGANISER, ANALYSER ET PROTÉGER LES DONNÉES ET MAÎTRISER LES COÛTS DU SI (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 43, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2029. Le groupe BRESCALIN distribue des véhicules neufs et d'occasion et en assure l'entretien. Sa société de tête, BRESCALIN Distribution, est une société par actions simplifiée fondée en 1991, dont le siège est à Corvassieu, une ville moyenne du centre-est de la France ; elle est détenue à 60 % par son fondateur et à 40 % par six directeurs de concession associés. Le groupe exploite douze concessions qui représentent quatre marques de constructeurs, deux centres de véhicules d'occasion et un atelier central de carrosserie. En 2028, il a vendu 14 000 véhicules neufs et 9 000 véhicules d'occasion, ses ateliers ont réalisé 160 000 interventions, et son chiffre d'affaires a atteint 520 M€, dont 330 M€ pour les véhicules neufs, 140 M€ pour les véhicules d'occasion et 50 M€ pour l'après-vente. Il emploie 820 salariés, dont 310 dans les ateliers. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « BRESCALIN 2032 », adopté par les associés en 2028, fixe quatre objectifs : se préparer au modèle d'agent que deux constructeurs veulent imposer à leurs distributeurs et à la vente en ligne ; développer l'après-vente et l'occasion, les activités les plus rentables du groupe ; fiabiliser et sécuriser le système d'information ; réduire l'empreinte environnementale du groupe, y compris celle de son numérique. Le système d'information du groupe comprend trois logiciels de gestion de concession, choisis selon les exigences des marques, les portails des quatre constructeurs (commandes de véhicules, garanties, pièces, diagnostic), un outil de gestion de la relation client commun, un site des véhicules d'occasion relié à des plateformes d'annonces, une application de reprise des véhicules d'occasion sur tablette, un progiciel de comptabilité et de paie utilisé en ligne et de nombreux tableurs. Une entreprise de services du numérique assure le support des utilisateurs et l'exploitation des serveurs et du réseau. Le service des systèmes d'information du groupe compte neuf personnes ; les dépenses du système d'information se sont élevées à environ 4,1 M€ en 2028.

Vous êtes le (la) secrétaire général(e) du groupe, recruté(e) en janvier 2029 et rattaché(e) au président, M. Didier ARMANCHET ; la responsable des systèmes d'information du groupe, Mme Sophie LORVALIN, vous est rattachée. Le président vous confie trois travaux : aligner, gouverner et faire évoluer le système d'information (dossier 1) ; organiser, analyser et protéger les données et maîtriser les coûts du SI (dossier 2) ; évaluer, sécuriser et rendre plus sobre le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe BRESCALIN et chiffres clés

Le groupe BRESCALIN distribue des véhicules neufs et d'occasion et en assure l'entretien. Il représente les marques de quatre constructeurs automobiles, désignés dans ce cas comme les constructeurs A, B, C et D. Sa société de tête, BRESCALIN Distribution, est une société par actions simplifiée fondée en 1991, dont le siège est à Corvassieu, ville moyenne du centre-est de la France. Son capital est détenu à 60 % par son fondateur, M. Didier ARMANCHET, qui la préside, et à 40 % par six directeurs de concession associés. Le (la) secrétaire général(e) du groupe, recruté(e) en janvier 2029, est rattaché(e) au président ; Mme Sophie LORVALIN, responsable des systèmes d'information du groupe, lui est rattachée. M. Gilles MONTARGUEL dirige l'après-vente du groupe. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**Le groupe BRESCALIN en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Implantations | douze concessions, qui représentent les marques des constructeurs A, B, C et D ; deux centres de véhicules d'occasion ; un atelier central de carrosserie |
| Véhicules neufs vendus | 14 000 |
| Véhicules d'occasion vendus | 9 000 |
| Interventions des ateliers | 160 000 |
| Chiffre d'affaires | 520 M€, dont véhicules neufs 330 M€, véhicules d'occasion 140 M€ et après-vente 50 M€ |
| Salariés | 820, dont 310 dans les ateliers |
| Service des systèmes d'information du groupe | 9 personnes |
| Dépenses du système d'information | environ 4,1 M€ |

**Le système d'information en quelques lignes**

- **Les applications** : trois logiciels de gestion de concession, choisis selon les exigences des marques ; les portails des quatre constructeurs (commandes de véhicules, garanties, pièces, diagnostic) ; un outil de gestion de la relation client commun ; un site des véhicules d'occasion relié à des plateformes d'annonces ; une application de reprise des véhicules d'occasion sur tablette ; un progiciel de comptabilité et de paie utilisé en ligne ; de nombreux tableurs.
- **L'exploitation** : le support des utilisateurs et l'exploitation des serveurs et du réseau sont confiés à l'entreprise de services du numérique (ESN) ORBELTIS.

**Le plan « BRESCALIN 2032 » (adopté par les associés en 2028)**

1. Se préparer au modèle d'agent que deux constructeurs veulent imposer à leurs distributeurs et à la vente en ligne.
2. Développer l'après-vente et l'occasion, les activités les plus rentables du groupe.
3. Fiabiliser et sécuriser le système d'information.
4. Réduire l'empreinte environnementale du groupe, y compris celle de son numérique.

### ANNEXE 2.1 – Commandes, financements, annonces (tableau des échanges et note de Mme Sophie LORVALIN, responsable des systèmes d'information, mars 2029)

**A. Les quatre principaux échanges du groupe avec ses partenaires (2028)**

| Échange | Partenaires | Volume 2028 | Comment il se fait | Incidents constatés |
|---|---|---|---|---|
| Commandes de véhicules neufs | portails des constructeurs A, B, C et D | 14 000 commandes | le vendeur saisit la commande dans le portail du constructeur, puis la ressaisit dans le logiciel de gestion de sa concession ; les confirmations et les dates de livraison sont lues sur le portail et recopiées | environ 700 commandes (5 %) présentaient un écart entre le portail et le logiciel (option, coloris, remise), découvert à la livraison ou à la facturation |
| Demandes de financement des clients | deux organismes de financement, FINELVA et BELCAURE Finance | 10 000 demandes : 6 000 pour FINELVA, 4 000 pour BELCAURE Finance | FINELVA expose une interface de programmation documentée, à laquelle seul le logiciel n° 1 (concessions de la marque A) est relié depuis 2026 ; les autres concessions saisissent la demande sur l'extranet de FINELVA. BELCAURE Finance reçoit le dossier numérisé (formulaire, copie de la pièce d'identité, justificatifs) en pièces jointes d'un courriel et répond par courriel | dossiers ressaisis deux ou trois fois ; 1 200 dossiers de BELCAURE Finance (30 %) renvoyés incomplets ; réponse en deux heures environ par l'interface de FINELVA, en trois jours ouvrés environ pour BELCAURE Finance |
| Annonces des véhicules d'occasion | trois plateformes d'annonces, ROULAVIA, OCCAMIRA et AUTONELLE | 1 500 véhicules en ligne en moyenne ; 9 000 véhicules vendus | chaque nuit, un fichier XML est produit à partir du site des véhicules d'occasion, lui-même alimenté par les trois logiciels et par le tableur du stock commun, puis déposé chez chaque plateforme ; ROULAVIA et OCCAMIRA acceptent la même structure de fichier, AUTONELLE exige la sienne | véhicules vendus encore en ligne jusqu'à deux jours (environ 300 appels ou messages de clients par mois pour des véhicules déjà vendus) ; 150 annonces publiées avec un prix différent de celui de la concession |
| Alertes des véhicules connectés | constructeurs A et B | 40 000 alertes pour environ 25 000 véhicules dont le conducteur a accepté la transmission | le constructeur A dépose chaque jour un fichier dans un format qui lui est propre ; le constructeur B ne permet que la consultation de ses alertes sur son portail et un export hebdomadaire en tableur | les alertes (kilométrage, échéance d'entretien, voyant allumé) sont lues à la main par les réceptionnaires, quand ils en ont le temps ; aucune n'arrive dans les logiciels de concession |

**B. La note de Mme LORVALIN**

- « Chaque partenaire nous a imposé sa façon d'échanger, et nous avons suivi, partenaire par partenaire. Ce tableau est la première liste de nos échanges ; aucun n'a de responsable désigné. »
- **Les constructeurs** : les constructeurs A et B proposent depuis 2028 une interface de programmation pour transmettre les commandes et recevoir les confirmations et les dates de livraison ; nos logiciels ne l'utilisent pas. Les constructeurs C et D n'en proposent pas encore. Les quatre portails changent de version plusieurs fois par an.
- **FINELVA** : en mars 2028, FINELVA a publié une nouvelle version de son interface de programmation, annoncée six mois à l'avance ; le raccordement du logiciel n° 1 n'a été adapté que trois semaines après l'arrêt de l'ancienne version, et environ 400 demandes ont été ressaisies sur l'extranet pendant ce temps. Ce raccordement n'est décrit dans aucun document : seul un technicien de l'ESN ORBELTIS le connaît. Toutes les concessions de la marque A utilisent le même identifiant et le même mot de passe pour accéder à l'interface.
- **AUTONELLE** : à partir du 1er octobre 2029, AUTONELLE n'acceptera plus de fichier ; les annonces devront lui être transmises par son interface de programmation, à chaque création, modification ou vente.
- **Les annonces** : une vente ou un changement de prix est saisi dans le tableur du stock commun ou dans le logiciel de la concession, rarement dans les deux le même jour ; le fichier XML de la nuit reprend ce qu'il trouve.

Aucun modèle de données, aucune requête, aucun schéma XML ou JSON à écrire et aucun détail technique des échanges ne sont attendus ; les contrats de financement des clients ne sont pas à analyser.

### ANNEXE 2.2 – « Combien de nos clients reviennent à l'atelier ? » (demande de M. Gilles MONTARGUEL, directeur de l'après-vente, note de Mme Agnès PERMONTEL, contrôleuse de gestion du groupe, et position d'un associé, février et mars 2029)

**A. La demande de M. MONTARGUEL (février 2029)**

« Le plan "BRESCALIN 2032" veut développer l'après-vente. Je veux savoir combien de nos clients reviennent à l'atelier deux ou trois ans après l'achat, au moment où beaucoup partent vers les garages indépendants. Je propose de suivre un taux de fidélisation à l'atelier : la part des clients ayant acheté un véhicule, neuf ou d'occasion, en 2025 qui sont revenus au moins une fois à l'atelier en 2027 ou en 2028. Je veux ce taux pour chaque concession, présenté au comité des associés de juin 2029, puis chaque trimestre. »

**B. La note de Mme PERMONTEL (mars 2029)**

- **Les données** : les ventes et les interventions sont enregistrées dans le module de vente et dans le module d'atelier du logiciel de gestion de chaque concession ; il existe trois logiciels, et chaque concession ne voit que ses propres clients. Un client qui fait entretenir son véhicule dans une autre concession du groupe que celle qui le lui a vendu y apparaît comme un nouveau client.
- **Un premier essai** : à ma demande, deux concessions ont calculé le taux en février 2029, chacune à sa façon.

| | Concession 1 (marque A) | Concession 8 (marque C) |
|---|---|---|
| Véhicules neufs et d'occasion vendus en 2025 | 1 800 | 1 500 |
| Part des ventes de 2025 faites à des entreprises, pour leur flotte | 30 % | 5 % |
| Part des acheteurs de 2025 ayant souscrit un contrat d'entretien | 40 % | 10 % |
| Ce qui a été compté | chaque véhicule vendu, y compris chacun des véhicules d'une flotte | chaque fiche client |
| Rapprochement des ventes et des interventions | par le numéro de client du logiciel | par la plaque d'immatriculation |
| Interventions sous garantie, facturées au constructeur | comptées | non comptées, car la facture n'est pas au nom du client |
| **Résultat** | **62 %** | **31 %** |

- **Les fiches en double** : un même client a souvent deux fiches ou plus, l'une créée à la vente, l'autre à l'atelier, avec une orthographe ou une adresse différente ; j'estime les fiches en double à 10 % des fiches dans la concession 1 et à 15 % dans la concession 8.
- **Les plaques** : selon les logiciels et les personnes, les plaques d'immatriculation sont saisies sous deux formats, avec ou sans tirets (« AB-123-CD » ou « AB123CD »).
- **Le numéro de série du véhicule** : il figure sur toutes les factures de vente, mais n'est saisi que sur environ 70 % des ordres de réparation.
- **Les flottes** : les véhicules achetés par des entreprises pour leurs salariés sont enregistrés comme ceux des particuliers ; une entreprise de 40 véhicules compte pour un client ou pour 40, selon la concession.

**C. La position de M. Hervé DUBREUVAL, directeur de la concession 1, associé**

« Chez moi, 62 % des clients reviennent ; à la concession 8, 31 %. La différence, ce sont les contrats d'entretien : quatre de mes acheteurs sur dix en ont un, contre un sur dix chez eux. La preuve est faite : les contrats d'entretien font revenir les clients. Il faut que toutes les concessions en vendent autant que nous. »

Aucun calcul statistique, aucune requête et aucune manipulation d'un outil ne sont attendus.

### ANNEXE 2.3 – « À qui sont nos clients ? » (note de M. Didier ARMANCHET aux associés, courrier du constructeur A et proposition de COTAVIEL, janvier à mars 2029)

**A. La note du président (mars 2029, extraits)**

- « Nous détenons ce que les constructeurs n'ont pas : la connaissance de nos clients et de leurs véhicules, accumulée depuis 1991. Mais personne ne sait exactement ce que nous avons, ni où. »
- **Les clients** : environ 210 000 clients figurent dans les trois logiciels de gestion de concession et dans l'outil de gestion de la relation client (identité, coordonnées, véhicules, achats, financements) ; environ 50 000 d'entre eux n'ont rien acheté ni fait entretenir depuis plus de cinq ans. Tous les vendeurs peuvent exporter la totalité des clients de l'outil de gestion de la relation client.
- **Les historiques d'entretien** : les modules d'atelier conservent l'historique des interventions de 300 000 véhicules (opérations, pièces, kilométrages, dates), chacun dans le logiciel de sa concession.
- **Les cotes des véhicules d'occasion** : depuis 2012, la direction des véhicules d'occasion tient une cote interne : pour environ 120 000 véhicules repris puis revendus, le prix de reprise, les frais de remise en état, le prix et le délai de revente, selon le modèle, l'âge, le kilométrage et l'état. Elle sert à fixer le prix de chaque reprise. Elle est tenue dans un classeur de tableur partagé, modifiable par une trentaine de personnes, sans historique des modifications ni copie de sauvegarde identifiée.
- **Un départ** : un directeur de concession associé a quitté le groupe en 2028 ; il a emporté un export de 9 000 clients de sa concession, tiré de l'outil de gestion de la relation client. Plusieurs de ces clients ont reçu depuis les offres d'un garage indépendant qu'il a ouvert. Personne n'avait remarqué l'export.
- **L'inventaire** : nos données n'ont jamais été inventoriées ; aucune n'a de responsable désigné, et personne ne sait qui peut exporter quoi.

**B. Le courrier du constructeur A (janvier 2029, extrait)**

« Avec le modèle d'agent, nous assurerons à partir du 1er janvier 2030 la relation avec les clients de notre marque. Nous vous demandons de nous transmettre avant le 30 septembre 2029, puis chaque mois, l'identité, les coordonnées, les véhicules et l'historique d'entretien de tous les clients de la marque A de vos concessions. Les données transmises seront hébergées sur notre plateforme ; nous n'envisageons pas de vous donner accès aux données que nous détenons sur ces clients. »

Les concessions de la marque A comptent environ 70 000 clients.

**C. La proposition de COTAVIEL (février 2029, extrait)**

« COTAVIEL, jeune entreprise créée en 2027, propose aux particuliers une estimation en ligne de leur véhicule d'occasion, et vend ses estimations aux distributeurs et aux garages qui le souhaitent. Nous souhaitons acheter vos cotes depuis 2012, puis leur mise à jour chaque mois, contre une redevance annuelle à convenir. »

**D. Ce que dit M. ARMANCHET aux associés**

« Si nous transmettons tout au constructeur A et si nous vendons nos cotes, que restera-t-il de BRESCALIN dans dix ans ? Je veux savoir ce que nous possédons, ce que cela vaut pour nous et comment le protéger. »

Aucune analyse juridique, aucune base légale à qualifier, aucune qualification des parties et aucune évaluation financière des données ne sont attendues ; il n'est pas demandé de décider de la réponse à faire au constructeur A ni à COTAVIEL.

### ANNEXE 2.4 – Ce que coûte le SI (note de Mme Agnès PERMONTEL, contrôleuse de gestion du groupe, mars 2029)

**A. Les dépenses du système d'information en 2028 (en milliers d'euros)**

| Nature | Montant | Précisions |
|---|---|---|
| Licences et maintenance des trois logiciels de gestion de concession | 1 100 | 440 licences d'utilisateurs nommés, maintenance comprise : logiciel n° 1 (marque A), 120 licences à 2 k€ par an ; logiciel n° 2 (marque B), 120 licences à 3 k€ ; logiciel n° 3 (marques C et D, atelier central de carrosserie), 200 licences à 2,5 k€ ; les logiciels n° 1 et n° 2 sont imposés par les constructeurs A et B |
| Abonnements aux portails des constructeurs | 600 | montant fixé par chaque constructeur, par concession et par an, non négociable : constructeur A, 40 k€ (concessions 1 à 4) ; B, 60 k€ (concessions 5 à 7) ; C, 50 k€ (concessions 8 à 10) ; D, 55 k€ (concessions 11 et 12) |
| Contrat de l'ESN ORBELTIS (support des utilisateurs, exploitation des serveurs et du réseau) | 900 | prix forfaitaire jusqu'au 31 décembre 2030 |
| Matériels (ordinateurs, tablettes, serveurs, équipements du réseau) | 500 | |
| Personnel du service des systèmes d'information (9 personnes) | 600 | |
| Télécommunications | 200 | douze contrats distincts, un par concession, auprès de quatre opérateurs |
| Autres (outil de gestion de la relation client, progiciel de comptabilité et de paie en ligne, site des véhicules d'occasion, application de reprise, services en ligne souscrits par les concessions) | 200 | dont 60 k€ de services de prise de rendez-vous d'atelier en ligne : douze abonnements de 5 k€ par an, souscrits par chaque concession auprès de trois fournisseurs différents |
| **Total** | **4 100** | |

**B. Les dépenses propres des concessions et le coût par véhicule neuf vendu (2028, déjà calculés)**

Les dépenses propres d'une concession sont ses licences, l'abonnement au portail de son constructeur, ses matériels et ses télécommunications. Les dépenses communes (contrat de l'ESN, personnel du service, autres dépenses, dépenses du siège, des deux centres de véhicules d'occasion et de l'atelier central de carrosserie) ne sont pas réparties entre les concessions.

| Concession (marque) | Dépenses propres du SI (k€) | Véhicules neufs vendus | Dépenses propres du SI par véhicule neuf vendu |
|---|---|---|---|
| Concession 3 (A) | 200 | 2 000 | 100 € |
| Concession 1 (A) | 240 | 1 600 | 150 € |
| Concession 8 (C) | 210 | 1 400 | 150 € |
| Concession 5 (B) | 300 | 1 000 | 300 € |
| Concession 12 (D) | 180 | 600 | 300 € |
| **Ensemble des douze concessions** | **2 100** | **14 000** | **150 €** |

Les sept autres concessions se situent entre 100 € et 300 € par véhicule neuf vendu.

**C. Constats**

- Les dépenses du SI représentent 0,8 % du chiffre d'affaires du groupe (4,1 M€ pour 520 M€). Repère de la profession pour des distributeurs automobiles de taille comparable : de 0,7 % à 1,2 % (valeur fictive, à usage pédagogique).
- Les trois logiciels de gestion de concession assurent les mêmes fonctions (vente, atelier, pièces, facturation) ; chacun a son contrat de maintenance, ses mises à jour imposées par la marque et son propre raccordement au progiciel de comptabilité.
- À la fin de 2028, 40 des 440 licences des logiciels de gestion de concession étaient attribuées à des salariés partis ou n'avaient pas été utilisées depuis plus de trois mois : 10 pour le logiciel n° 1, 10 pour le logiciel n° 2 et 20 pour le logiciel n° 3. Les licences peuvent être résiliées à chaque échéance annuelle.
- Un opérateur propose un contrat unique de télécommunications pour les douze concessions, pour un montant inférieur de 20 % à celui des douze contrats actuels, à service égal.
- L'un des trois fournisseurs de prise de rendez-vous d'atelier en ligne propose un abonnement unique pour tout le groupe, à 25 k€ par an.
- Personne ne suit ces dépenses par concession ni par nature au cours de l'année ; chaque directeur de concession découvre le coût de son SI à la clôture de l'exercice.

Conventions : les montants sont des sommes rondes ; les seuls calculs attendus sont des additions et des multiplications simples. Aucune règle comptable, aucune analyse d'écarts, aucun calcul de coûts complets et aucune procédure de choix d'un prestataire ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Interopérabilité | notion de cours | capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle est technique (formats, interfaces) et organisationnelle (responsabilités, règles communes, gestion des versions) |
| Gestion des données | DAMA-DMBOK (DAMA International), 2e édition (2017), révisée en 2024 : référentiel de bonnes pratiques | il organise la gestion des données en onze domaines de connaissance autour de la gouvernance des données, dont l'intégration et l'interopérabilité, les données de référence, la qualité, la sécurité, les métadonnées, l'entrepôt et l'informatique décisionnelle |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients, des vendeurs de véhicules repris, des conducteurs des véhicules connectés et des salariés sont protégées ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées le temps nécessaire à la finalité et protégées par des mesures de sécurité adaptées |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix ; les produits connectés mis sur le marché après le 12 septembre 2026 doivent être conçus pour que ces données soient, par défaut, accessibles à l'utilisateur |

### Travail à faire

Le groupe BRESCALIN échange avec les constructeurs, les organismes de financement et les plateformes d'annonces par des ressaisies, des courriels et des fichiers de formats différents ; deux concessions ont mesuré le retour de leurs clients à l'atelier et trouvent des taux qui vont du simple au double ; les données des clients et les cotes des véhicules d'occasion sont convoitées sans avoir jamais été inventoriées ; personne ne suit les dépenses du SI. M. Didier ARMANCHET vous demande d'organiser, d'analyser et de protéger les données et de maîtriser les coûts du SI. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les échanges avec les constructeurs, les organismes de financement et les plateformes d'annonces (3,5 points)**

Présentez, en les illustrant par l'annexe 2.1, ce que sont un format d'échange structuré, tel que XML, une interface de programmation (API) et un format ouvert. Analysez ensuite, à partir de l'annexe 2.1, trois des quatre échanges du groupe : pour chacun, ses difficultés et le standard d'échange qui conviendrait, en justifiant votre choix. Formulez enfin deux conditions pour que ces échanges restent interopérables dans la durée. Aucun modèle de données, aucune requête, aucun schéma XML ou JSON à écrire et aucun détail technique des échanges ne sont attendus.

**2.2 – Le taux de fidélisation à l'atelier (4 points)**

Construisez, à partir de l'annexe 2.2, la chaîne de traitement des données qui permettra de produire de façon fiable le taux de fidélisation à l'atelier demandé par M. MONTARGUEL, de la collecte à la restitution (collecte, nettoyage, structuration, analyse, restitution), en traitant dans l'étape de nettoyage trois anomalies des données. Montrez ensuite pourquoi l'affirmation de M. DUBREUVAL sur les contrats d'entretien ne peut pas être tirée des seuls chiffres de l'annexe, et indiquez comment elle pourrait être vérifiée. Aucun calcul statistique, aucune requête et aucune manipulation d'un outil ne sont attendus.

**2.3 – Le patrimoine de données du groupe (2,5 points)**

Montrez, à partir de l'annexe 2.3, en quoi les données du groupe constituent un patrimoine immatériel. Appréciez la valeur, pour le groupe, de trois ensembles de données : la base des clients, les historiques d'entretien et les cotes des véhicules d'occasion. Identifiez ensuite trois risques qui pèsent sur ce patrimoine et proposez deux mesures pour le protéger. Aucune analyse juridique, aucune base légale à qualifier, aucune qualification des parties et aucune évaluation financière des données ne sont attendues.

**2.4 – Les coûts du système d'information (2 points)**

Analysez, à partir de l'annexe 2.4, la structure des dépenses du système d'information et les différences de coût par véhicule neuf vendu entre les concessions, en interprétant le ratio des dépenses du SI au chiffre d'affaires. Proposez ensuite trois leviers d'optimisation, chiffrés par des additions ou des multiplications simples, puis un indicateur de suivi des coûts du SI, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune règle comptable, aucune analyse d'écarts et aucun calcul de coûts complets ne sont attendus.
