# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 108

**DOSSIER 3 – CONTRÔLER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 36, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. Autocars ESTRALVE est une société à responsabilité limitée familiale fondée en 1961 par M. Léon ESTRALVE à Tarvenne, dans le centre de la France, où se trouve toujours son siège. Elle exploite 220 autocars depuis cinq dépôts. Ses activités sont de trois ordres : quatorze lignes régulières interurbaines et 160 circuits de transport scolaire exploités pour le compte de la région, dans le cadre de conventions qui courent jusqu'en 2031 ; le transport occasionnel et le tourisme (sorties scolaires, excursions, voyages de groupes) ; depuis 2026, un service de transport à la demande dans deux communautés de communes. En 2027, l'entreprise a transporté environ 3,2 millions de voyageurs sur ses lignes régulières et 9 000 élèves chaque jour d'école, réalisé un chiffre d'affaires de 38 M€ et employé 310 salariés, dont 250 conducteurs. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ESTRALVE 2032 », adopté par la gérante et le comité de direction en décembre 2027, fixe quatre objectifs. Le premier est de développer le transport à la demande et la vente en ligne du tourisme, sans dégrader la qualité du service rendu pour le compte de la région. Le deuxième est de fiabiliser l'exploitation : ponctualité, information des voyageurs et sécurité des élèves. Le troisième est de moderniser et de sécuriser le système d'information et les données, dont une partie est partagée avec la région. Le quatrième est de réduire l'empreinte environnementale de l'entreprise, celle de sa flotte comme celle de son numérique. Le système d'information comprend un logiciel d'exploitation en mode SaaS (planification des services, affectation des conducteurs et des autocars), un système d'aide à l'exploitation et d'information des voyageurs (SAE) qui géolocalise les autocars grâce à un boîtier embarqué, les valideurs du système billettique de la région installés à bord, un logiciel de gestion de l'atelier, un logiciel de paie et de gestion des temps, un progiciel de gestion intégré pour la comptabilité et la facturation, un site de réservation pour le tourisme, une messagerie et une bureautique en nuage. La direction des systèmes d'information compte sept personnes, au siège ; le réseau et les postes de travail sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 1,5 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la gérante, Mme Clarisse ESTRALVE, petite-fille du fondateur ; le directeur de l'exploitation est M. Patrice ORBEZAC. La gérante vous confie trois travaux : situer le système d'information dans la stratégie et conduire son évolution (dossier 1) ; organiser et analyser les données et maîtriser les coûts du système d'information (dossier 2) ; contrôler, sécuriser et rendre plus sobre le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'Autocars ESTRALVE et chiffres clés

Autocars ESTRALVE est une société à responsabilité limitée familiale, fondée en 1961 par M. Léon ESTRALVE à Tarvenne, ville du centre de la France où se trouvent son siège et son premier dépôt. Son capital est détenu par la famille ESTRALVE. La société est dirigée par sa gérante, Mme Clarisse ESTRALVE, petite-fille du fondateur, qui réunit un comité de direction ; le directeur de l'exploitation est M. Patrice ORBEZAC. L'exercice coïncide avec l'année civile : l'exercice 2027, clos le 31 décembre 2027, est le dernier exercice clos.

**Les activités**

| Activité | Contenu |
|---|---|
| Lignes régulières et transport scolaire, pour le compte de la région | quatorze lignes régulières interurbaines et 160 circuits de transport scolaire, exploités dans le cadre de conventions avec la région qui courent jusqu'en 2031 |
| Transport occasionnel et tourisme | sorties scolaires, excursions, voyages de groupes |
| Transport à la demande | service exploité depuis 2026 dans deux communautés de communes |

**L'entreprise en chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Voyageurs transportés sur les lignes régulières | environ 3,2 millions |
| Élèves transportés chaque jour d'école | 9 000 |
| Chiffre d'affaires | 38 M€ |
| Salariés | 310, dont 250 conducteurs |
| Autocars | 220 |
| Dépôts | 5, dont celui de Tarvenne |
| Direction des systèmes d'information | 7 personnes, au siège |
| Dépenses du système d'information | environ 1,5 M€ |

**Le système d'information en quelques lignes**

- **Logiciel d'exploitation en mode SaaS** : planification des services, affectation des conducteurs et des autocars.
- **Système d'aide à l'exploitation et d'information des voyageurs (SAE)** : il géolocalise les autocars grâce à un boîtier embarqué.
- **Valideurs du système billettique de la région**, installés à bord : le système billettique appartient à la région ; Autocars ESTRALVE en reçoit les données de validation.
- **Logiciel de gestion de l'atelier**, **logiciel de paie et de gestion des temps**, **progiciel de gestion intégré (PGI)** pour la comptabilité et la facturation.
- **Site de réservation pour le tourisme**, **messagerie et bureautique en nuage**.
- Le réseau et les postes de travail sont confiés à une entreprise de services du numérique (ESN).

**Le plan « ESTRALVE 2032 » (décembre 2027)**

1. Développer le transport à la demande et la vente en ligne du tourisme, sans dégrader la qualité du service rendu pour le compte de la région.
2. Fiabiliser l'exploitation : ponctualité, information des voyageurs et sécurité des élèves.
3. Moderniser et sécuriser le système d'information et les données, dont une partie est partagée avec la région.
4. Réduire l'empreinte environnementale de l'entreprise, celle de sa flotte comme celle de son numérique.

### ANNEXE 3.1 – L'audit annoncé par la région (courrier de la direction des transports de la région, février 2028, et note de la gérante, mars 2028)

**A. Extrait du courrier de la direction des transports de la région (14 février 2028)**

« Comme le prévoit la convention de transport scolaire, la région fera réaliser par un cabinet qu'elle mandate, du lundi 2 au vendredi 13 octobre 2028, un audit du système d'information que vous utilisez pour le transport scolaire. L'audit portera sur quatre thèmes : la fiabilité des listes d'élèves par circuit et des horaires de passage ; la protection des données des élèves et de leurs familles ; la disponibilité de l'information en temps réel sur la position des autocars ; l'organisation et les responsabilités, y compris celles de vos prestataires. Le cabinet vous demandera notamment la description des applications et des échanges de données, la liste des personnes qui ont accès aux données des élèves, les procédures écrites, le registre des incidents et les mesures de disponibilité de vos logiciels. Son rapport sera remis à la région et à votre entreprise en novembre 2028. »

La convention prévoit en outre que l'entreprise informe la région de tout incident touchant les données des élèves. Ces clauses sont des faits donnés : aucune analyse juridique n'est attendue.

**B. Note de Mme Clarisse ESTRALVE, gérante, au directeur (à la directrice) des systèmes d'information**

« Les activités exercées pour le compte de la région représentent les trois quarts de notre chiffre d'affaires, et nos conventions arrivent à échéance en 2031. Je ne veux pas découvrir nos faiblesses dans le rapport du cabinet de la région. Je vous demande de conduire d'abord une mission de contrôle interne, de me dire où nous en sommes, ce qu'il faut corriger avant la rentrée de septembre 2028 et ce que nous pourrons présenter au cabinet. »

- **Le SI du transport scolaire aujourd'hui** :
  - la région envoie par courriel, en juillet puis au fil de l'eau, les fichiers des élèves inscrits ;
  - le service du transport scolaire (deux personnes, sous la responsabilité de Mme Ludivine ESCOUBRAC) tient les affectations des élèves aux 160 circuits dans un tableur placé sur le dossier partagé du siège, ouvert à une quarantaine de personnes ; aucune modification n'y est tracée ;
  - les horaires de passage des circuits sont saisis dans le logiciel d'exploitation, puis recopiés à la main dans le SAE ;
  - la position des autocars, connue du SAE, alimente la console des régulateurs et les écrans d'information aux arrêts ; les familles n'y ont pas accès ;
  - la région transmet chaque mois les données de validation des cartes de transport des élèves.
- **Les constats déjà connus** :
  - les fichiers d'élèves des rentrées 2019 à 2027 sont conservés dans le dossier partagé et dans les messageries, sans durée de conservation fixée ;
  - l'entreprise ne mesure pas la disponibilité du SAE ni celle du logiciel d'exploitation, et leurs éditeurs ne lui en transmettent aucun relevé ;
  - aucune procédure du transport scolaire n'est écrite ; personne n'a la liste des personnes qui accèdent aux données des élèves ; le rôle du service du transport scolaire, du poste de commandement, de la DSI et des éditeurs n'est écrit nulle part ;
  - la déléguée à la protection des données, Mme Bérengère TALMORIN, a commencé en 2025 le registre des traitements ; le transport scolaire n'y figure pas encore ;
  - la DSI tient depuis janvier 2027 un registre des incidents (annexe 3.2).
- **Les moyens** : deux personnes de la DSI, Mme ESCOUBRAC et Mme TALMORIN, chacune pour une dizaine de jours de travail, entre le mardi 18 avril et le vendredi 30 juin 2028. Le service du transport scolaire n'est pas disponible de la mi-juillet à la fin de septembre, quand il affecte les élèves de la rentrée. La gérante souhaite une restitution au comité de direction du jeudi 6 juillet 2028.

Aucune écriture, aucune règle comptable et aucun audit légal ne relèvent de cette mission ; aucune norme d'audit n'est à citer, aucun test technique de sécurité n'est à prévoir et aucune réglementation des transports n'est à traiter.

### ANNEXE 3.2 – Les incidents de 2027 (registre des incidents tenu par la direction des systèmes d'information)

| N° | Date | Incident | Conséquences | Classement de la DSI | Gravité selon la DSI | Suite donnée |
|---|---|---|---|---|---|---|
| 1 | jeudi 14 janvier 2027 | le chef du dépôt C reçoit un courriel imitant la page de connexion de la messagerie et y saisit son mot de passe | pendant six heures, son compte envoie environ 600 courriels piégés à des clients du tourisme et à des établissements scolaires | attaque | moyenne | mot de passe changé |
| 2 | lundi 8 et mardi 9 mars 2027 | l'éditeur du SAE diffuse à distance, sans prévenir, une mise à jour des boîtiers embarqués, qui échoue | pendant deux jours, les boîtiers des 45 autocars du dépôt D n'émettent plus : le poste de commandement ne voit plus ces autocars, les écrans aux arrêts des deux lignes du dépôt s'éteignent | panne d'un prestataire | élevée | réclamation à l'éditeur |
| 3 | samedi 22 mai 2027 | depuis le wifi gratuit d'un autocar du tourisme, un voyageur tente d'ouvrir la page d'administration du boîtier embarqué | la tentative échoue ; l'éditeur du SAE la repère trois semaines plus tard dans ses journaux | tentative sans conséquence | faible | aucune |
| 4 | avril 2027 | un conducteur parti en décembre 2026 signale qu'il reçoit toujours sur sa messagerie personnelle la feuille de service hebdomadaire envoyée par le logiciel d'exploitation | pendant trois mois, il a reçu les services, les circuits scolaires, les arrêts et les horaires de passage du dépôt B, ainsi que le code d'accès au parking du dépôt | oubli administratif | faible | compte désactivé |
| 5 | mercredi 1er septembre 2027, jour de la rentrée | le logiciel d'exploitation est indisponible de 5 h 30 à 8 h 30, à la suite d'une panne chez son éditeur, dont l'assistance n'ouvre qu'à 8 h | les dépôts reconstituent les affectations à partir des impressions de la veille ; 12 circuits scolaires partent avec plus de 20 minutes de retard, environ 700 élèves arrivent en retard | panne d'un prestataire | élevée | réclamation à l'éditeur |
| 6 | lundi 6 septembre 2027 | le service du transport scolaire envoie le fichier des 48 élèves d'un circuit (nom, adresse, établissement, arrêt, téléphone des parents) à une adresse de messagerie extérieure erronée, au lieu de celle de la mairie concernée | l'erreur est découverte le lendemain ; le destinataire n'a jamais répondu | erreur d'un utilisateur | faible | aucune |
| 7 | jeudi 28 octobre 2027 | après une mise à jour du logiciel d'exploitation, l'interface qui transmet chaque mois les services planifiés au logiciel de paie n'est pas adaptée | les services du dimanche de 70 conducteurs sont transmis comme des services de semaine ; leur paie d'octobre est minorée d'environ 15 k€ au total, puis corrigée en novembre ; les chefs de dépôt reçoivent une centaine d'appels de conducteurs | erreur de l'éditeur | moyenne | corrigé sur la paie de novembre |

Échelle de gravité de la DSI : **faible** = aucune interruption du service ; **moyenne** = interruption de moins d'une journée ou atteinte à une fonction support ; **élevée** = interruption de l'exploitation.

Remarques de la DSI : le registre ne mentionne pas les données personnelles touchées ; la région n'a été informée d'aucun de ces incidents ; aucun des incidents ne touche des données de santé. Aucun test technique de sécurité n'a été réalisé en 2027.

### ANNEXE 3.3 – Les comptes et les accès (état des lieux de la direction des systèmes d'information, février 2028)

- **Les personnes** : 310 salariés, dont 250 conducteurs ; chaque été, de juin à septembre, environ 40 conducteurs intérimaires ou saisonniers ; six autocaristes affréteurs, qui assurent une partie des voyages du tourisme et, en remplacement, quelques circuits scolaires ; l'ESN, dont six techniciens interviennent sur le réseau et les postes.
- **Les arrivées et les départs** : la DSI crée les comptes du logiciel d'exploitation et de la messagerie sur demande par courriel d'un chef de dépôt ou du siège. Les comptes des intérimaires n'ont pas de date de fin. Aucun départ n'est signalé à la DSI : en février 2028, 35 comptes du logiciel d'exploitation appartiennent encore à des personnes parties, dont 20 intérimaires de l'été 2027, et 15 boîtes de messagerie restent ouvertes. Un régulateur devenu chef de dépôt en 2026 a gardé ses droits de régulation dans le SAE.
- **Les comptes partagés** : dans les autocars, le conducteur ouvre le pupitre du SAE avec le code commun de son dépôt ; la console du SAE s'ouvre, au poste de commandement comme dans chaque dépôt, avec un compte commun au site, dont le mot de passe, inchangé depuis 2015, est connu des régulateurs, des chefs de dépôt et de leurs adjoints. Les équipements des conducteurs prévus pour 2029 (tablettes ou smartphones, choix en cours) n'ont encore aucune règle d'accès.
- **Les affréteurs** : ils consultent leurs services dans le logiciel d'exploitation avec les identifiants du chef de dépôt qui leur confie le travail, dont ceux du chef du dépôt C. Ils voient ainsi tous les services du dépôt, les noms et les téléphones des conducteurs et les circuits scolaires.
- **L'ESN** : elle dispose depuis 2019 d'un accès d'administration permanent et à distance à tous les postes, aux serveurs et au réseau, par un compte commun à ses techniciens ; aucune trace des connexions n'est conservée.
- **La DSI** : ses sept membres utilisent chacun un compte d'administrateur pour tout leur travail, messagerie comprise.
- **L'authentification et les droits** : toutes les applications s'ouvrent avec un identifiant et un mot de passe seuls. Aucune revue des habilitations n'a jamais été faite.
- **Les autocars connectés** : dans chaque autocar, le boîtier du SAE, le valideur de la région quand l'autocar en est équipé et, dans les 90 autocars qui en sont équipés, le wifi gratuit des voyageurs partagent la même connexion et le même réseau ; la page d'administration du boîtier est accessible depuis ce réseau. Selon l'éditeur du SAE actuel, les positions et les messages échangés entre les boîtiers et le SAE circulent en clair sur le réseau mobile. Le SAE doit être remplacé en 2029 ; le choix du nouveau SAE est fait.
- **Les dépôts** : dans chaque dépôt, les postes des bureaux, le poste de diagnostic de l'atelier, relié aux autocars pour leur entretien, les bornes de recharge des autocars électriques et les caméras du parking sont reliés à un même réseau, lui-même relié sans séparation au réseau du siège.

Aucun paramétrage d'équipement et aucun produit du marché ne sont attendus.

### ANNEXE 3.4 – Mesurer l'empreinte du numérique (note de M. Grégoire VANDELLOT, responsable qualité-sécurité-environnement, mars 2028)

- **La seule mesure existante** : en 2027, la salle informatique du siège, où fonctionnent les serveurs du PGI, des fichiers, des sauvegardes et du SAE actuel, a consommé 48 MWh d'électricité, selon le sous-compteur installé en 2026. Le calculateur en ligne de notre fournisseur d'électricité en déduit 2,4 tonnes équivalent CO2, sans indiquer le facteur d'émission utilisé. Ce chiffre a été présenté au comité de direction de janvier 2028 comme « l'empreinte du numérique d'ESTRALVE ».
- **Ce que la mesure ne prend pas en compte** :

| Équipement ou service | Quantité | Propriétaire | Renouvellement et fin de vie |
|---|---|---|---|
| Postes de travail fixes et portables | 95 | Autocars ESTRALVE | tous remplacés tous les quatre ans, quel que soit leur état, selon le contrat de l'ESN ; les anciens sont repris par l'ESN, sans information sur leur devenir |
| Téléphones professionnels | 310 (250 conducteurs, 60 autres salariés) | Autocars ESTRALVE | remplacés après une panne ou une casse |
| Boîtiers embarqués du SAE | 220 | Autocars ESTRALVE | installés en 2015 ; retirés en 2029 avec le changement de SAE ; leur devenir n'est pas prévu |
| Écrans d'information aux arrêts | une quarantaine | Autocars ESTRALVE | installés en 2015 |
| Valideurs du système billettique | environ 190 | la région | gérés par la région |
| Équipements des conducteurs prévus pour 2029 (tablettes ou smartphones) | 220 à 250 | selon le choix en cours | — |
| Services en nuage : logiciel d'exploitation, messagerie et bureautique, site de réservation du tourisme | — | éditeurs et hébergeurs | aucun ne communique de données environnementales |
| Réseaux : liaisons mobiles des boîtiers et des valideurs, wifi des 90 autocars équipés, réseaux des dépôts | — | opérateurs et Autocars ESTRALVE | — |

- **Les données** : depuis 2015, toutes les positions des autocars enregistrées par le SAE sont conservées sans limite de durée, soit environ 3 To, auxquels s'ajoutent deux copies de sauvegarde. Selon le poste de commandement, elles ne sont jamais consultées au-delà de trois mois, sauf réclamation ou accident.
- **Les questions ouvertes** : « Faut-il compter les valideurs, qui appartiennent à la région ? Et les bornes de recharge des autocars électriques, reliées au réseau des dépôts ? » La consommation de carburant et d'électricité de la flotte est suivie par ailleurs.
- **La demande de la gérante** : « Je veux présenter au comité de direction de décembre 2028 un chiffre et une trajectoire : ce que pèse notre numérique, et comment nous le réduirons d'ici 2031. »

Aucun chiffre d'étude nationale n'est à citer, aucun calcul d'empreinte n'est attendu et aucun cadre de reporting de durabilité n'est à appliquer à l'entreprise.

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données des élèves, qui sont mineurs, et de leurs familles, celles des voyageurs et celles des conducteurs géolocalisés avec leur autocar sont des données personnelles. Elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est documentée et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle dans les 72 heures. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques, l'engagement de la direction et l'amélioration continue ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. Son application est volontaire. | En vigueur |
| Gestion des risques | ISO/IEC 27005:2022, *Recommandations pour la gestion des risques liés à la sécurité de l'information* | Lignes directrices pour identifier, analyser, évaluer, traiter et accepter les risques liés à la sécurité de l'information. | En vigueur |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI | Méthode française d'appréciation et de traitement des risques numériques, en cinq ateliers, qui part des sources de risque et des scénarios d'attaque, y compris par l'écosystème (prestataires, fournisseurs, partenaires). | En vigueur |
| Architecture de confiance | *Le modèle Zero Trust*, avis scientifique et technique de l'ANSSI (2021) | Modèle d'architecture : aucune confiance n'est accordée par défaut en raison de la place dans le réseau ; chaque accès est authentifié, autorisé et évalué selon son contexte, avec le moindre privilège, une segmentation fine et une surveillance continue. Ce n'est ni un produit ni une solution logicielle ; sa mise en place est progressive. | En vigueur |
| Mesure des émissions | GHG Protocol, *Corporate Accounting and Reporting Standard* (WRI et WBCSD) ; méthode Bilan Carbone | Cadres de comptabilité des émissions de gaz à effet de serre, réparties en trois périmètres (scopes) : émissions directes (scope 1), émissions liées à l'énergie achetée (scope 2), autres émissions indirectes, dont la fabrication des équipements achetés et les services achetés (scope 3). Chaque donnée d'activité est multipliée par un facteur d'émission. | En vigueur |
| Performance environnementale d'une page web | EcoIndex (Collectif Conception Numérique Responsable) | Note de A à G d'une page web, calculée à partir de sa complexité, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui n'est pas une analyse du cycle de vie. | En vigueur |

### Travail à faire

La région annonce pour octobre 2028 un audit du système d'information du transport scolaire, au moment où le registre des incidents de 2027 révèle des pannes, des tentatives d'attaque et des erreurs touchant les données des élèves. Les comptes et les accès ne sont pas maîtrisés, les autocars et les dépôts sont connectés à des réseaux sans séparation, et la seule mesure de l'empreinte du numérique se limite à la salle informatique du siège. Mme Clarisse ESTRALVE vous demande de contrôler, de sécuriser et de rendre plus sobre le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – La mission de contrôle interne avant l'audit de la région (3 points)**

Après avoir défini une mission de contrôle interne du système d'information et l'avoir distinguée de l'audit annoncé par la région, proposez, à partir de l'annexe 3.1, le programme de la mission que vous conduirez : ses objectifs au regard de la performance, de la conformité et de la gouvernance, son périmètre, trois travaux de contrôle avec les preuves à réunir pour chacun, son calendrier et sa restitution. Indiquez enfin ce que la mission apporte pour préparer l'audit de la région. Aucun constat n'est à rédiger ; aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – Les incidents de 2027 et la typologie des risques du système d'information (2 points)**

Après avoir présenté la typologie des risques du système d'information (cybermenaces, défaillances opérationnelles, risques réglementaires et risques métiers), classez, à partir des annexes 3.1 et 3.2, les sept incidents de 2027 dans cette typologie, en justifiant chaque rattachement. Indiquez ensuite la catégorie de risques que l'entreprise sous-estime, et pourquoi. Aucun traitement des risques n'est attendu.

**3.3 – Règlement, norme et méthode au service du traitement des risques (1,5 point)**

Présentez, à partir des annexes 3.2 et 3.5, ce que le RGPD, la norme ISO/IEC 27001:2022 et une méthode d'analyse des risques (ISO/IEC 27005 ou EBIOS Risk Manager) imposent ou apportent, en principe, à Autocars ESTRALVE pour traiter les risques révélés par les incidents de 2027, en distinguant le règlement, la norme et la méthode. Aucune démarche de certification, aucune sanction et aucune analyse juridique ne sont attendues.

**3.4 – La gestion des identités et des accès (2 points)**

Après avoir défini la gestion des identités et des accès, proposez, à partir de l'annexe 3.3, le dispositif d'Autocars ESTRALVE : le cycle des arrivées, des mobilités et des départs, y compris pour les intérimaires, la fin des comptes partagés, les accès des affréteurs et de l'ESN, les comptes à privilèges et la revue des habilitations. Aucun produit du marché n'est à nommer.

**3.5 – L'architecture de confiance des autocars connectés et des dépôts (1,5 point)**

Après avoir présenté la notion d'architecture de confiance et situé le modèle Zero Trust, proposez, à partir des annexes 3.2 et 3.3, trois mesures d'architecture de confiance pour les autocars connectés et les dépôts, l'une pour l'authentification, l'une pour le chiffrement et l'une pour la segmentation, en reliant chacune à un incident ou à un constat des annexes. Aucun paramétrage d'équipement n'est attendu.

**3.6 – La mesure de l'empreinte du numérique (2,5 points)**

Appréciez, à partir de l'annexe 3.4, la mesure actuelle de l'empreinte du numérique d'Autocars ESTRALVE en relevant trois limites. Proposez ensuite la démarche de mesure de l'impact environnemental de son système d'information (périmètre, cycle de vie, données à collecter et outils), puis deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte n'est attendu.

**3.7 – La trajectoire de réduction de l'empreinte du numérique (1,5 point)**

Après avoir distingué la sobriété numérique de la seule économie d'énergie, proposez, à partir de l'annexe 3.4, une trajectoire de réduction de l'empreinte du numérique d'Autocars ESTRALVE d'ici 2031, fondée sur trois actions, l'une sur les équipements, l'une sur les données et l'une sur l'hébergement ou les services en nuage, en précisant l'effet attendu de chacune. Aucun calcul n'est attendu.
