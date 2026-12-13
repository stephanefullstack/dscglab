# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 93

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 31, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en septembre 2028. ORGELANDE est une société coopérative agricole créée en 1965 à Fontbrézeuil, un bourg d'une plaine céréalière du centre de la France. Elle appartient à ses 4 200 agriculteurs associés coopérateurs, qui élisent son conseil d'administration. Elle collecte, stocke et vend leurs céréales et leurs oléagineux, sur 62 sites de collecte équipés de silos ; elle leur fournit engrais, semences et produits de protection des plantes ; ses 45 techniciens-conseil les accompagnent dans la conduite de leurs cultures ; elle exploite enfin 18 magasins de libre-service agricole. Sur l'exercice clos le 30 juin 2028, elle a collecté 1,1 million de tonnes de grains, réalisé un chiffre d'affaires de 520 M€ et employé 650 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ORGELANDE 2032 », adopté par le conseil d'administration en février 2028, fixe quatre objectifs. Le premier est de mieux valoriser la récolte des adhérents par la qualité et par des filières contractualisées avec des meuniers et des malteurs, qui exigent la traçabilité de chaque lot. Le deuxième est d'accompagner les adhérents dans la réduction des intrants et l'agriculture de précision. Le troisième est de moderniser, de fiabiliser et de sécuriser le système d'information et les silos. Le quatrième est d'offrir un numérique utile à tous les adhérents, y compris les moins équipés, et sobre. Le système d'information comprend un progiciel de gestion intégré agricole installé en 2011, les logiciels de pesée et d'analyse des silos, les automatismes de ventilation et de séchage supervisés à distance, un extranet des adhérents, un outil de préconisation agronomique en ligne, les tablettes des salariés itinérants et de nombreux tableurs.

Vous êtes responsable de la transformation numérique d'ORGELANDE depuis mars 2028, rattaché(e) à la directrice générale, Mme Éléonore BRASSELIN ; le directeur des systèmes d'information est M. Thibault VERNAZOL et le président du conseil d'administration, agriculteur, est M. Gautier MORVILLAND. La directrice générale vous confie trois travaux : orienter le système d'information et sa gouvernance au service du projet coopératif (dossier 1) ; organiser, analyser et valoriser les données agronomiques et de collecte (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ORGELANDE et chiffres clés

ORGELANDE est une société coopérative agricole créée en 1965 à Fontbrézeuil, bourg d'une plaine céréalière du centre de la France, où se trouve son siège. Elle appartient à ses 4 200 associés coopérateurs, des exploitations de grandes cultures, dont une partie en polyculture-élevage : ils lui livrent leur récolte, lui achètent leurs approvisionnements et bénéficient de son conseil. L'exercice va du 1er juillet au 30 juin : l'exercice 2027-2028, clos le 30 juin 2028, est le dernier exercice clos.

**La coopérative en quelques chiffres (exercice 2027-2028)**

| Donnée | Valeur |
|---|---|
| Associés coopérateurs (adhérents) | 4 200 |
| Conseil d'administration | 18 agriculteurs, élus par les associés coopérateurs ; président : M. Gautier MORVILLAND, agriculteur |
| Sites de collecte équipés de silos | 62 |
| Magasins de libre-service agricole | 18 |
| Techniciens-conseil | 45 |
| Grains collectés | 1,1 million de tonnes |
| Chiffre d'affaires | 520 M€ |
| Salariés au 30 juin 2028 | 650 |

**Les activités et leur part du chiffre d'affaires**

| Activité | Contenu | Part du chiffre d'affaires |
|---|---|---|
| Collecte et vente des grains | réception, séchage et stockage de la récolte des adhérents dans les silos ; vente aux meuniers, aux malteurs, aux fabricants d'aliments du bétail et à l'exportation | 68 % |
| Approvisionnement des exploitations | engrais, semences, produits de protection des plantes, aliments du bétail | 27 % |
| Magasins et services | 18 magasins de libre-service agricole et services aux adhérents | 5 % |

**La collecte de 2027-2028 (1,1 million de tonnes)**

| Culture | Part du tonnage collecté |
|---|---|
| Blé tendre | 55 % |
| Orge de brasserie | 20 % |
| Maïs | 15 % |
| Colza | 10 % |

Le blé, l'orge et le colza sont récoltés et livrés aux silos pendant la moisson, de juillet à la mi-août ; le maïs, à l'automne.

**L'organisation (septembre 2028)**

| Fonction | Titulaire et périmètre |
|---|---|
| Direction générale | Mme Éléonore BRASSELIN, directrice générale ; elle réunit chaque mois le comité de direction, composé d'elle-même et des cinq directeurs ci-dessous |
| Direction de la collecte et des marchés | M. Hervé LANGERAC : sites de collecte et silos, ventes de grains, contrats de filière |
| Direction agronomique | Mme Solène VAUDRIMONT : 45 techniciens-conseil |
| Direction des approvisionnements | M. Fabien CORMASSE : achats et ventes d'intrants, 75 commerciaux |
| Direction des magasins | Mme Agnès PELTRIGNAC : 18 magasins |
| Direction administrative et financière | M. Bruno ESCARVILLE : comptabilité, comptes des adhérents ; la direction des systèmes d'information (DSI), dirigée par M. Thibault VERNAZOL, lui est rattachée |
| Transformation numérique | vous, depuis mars 2028, rattaché(e) à la directrice générale |

**L'effectif et le système d'information en chiffres**

| Donnée | Valeur |
|---|---|
| Salariés | 650, dont 120 itinérants (45 techniciens-conseil et 75 commerciaux), équipés de tablettes |
| Direction des systèmes d'information | 22 personnes, au siège |
| Dépenses du système d'information de l'exercice | environ 5,5 M€, soit environ 1 % du chiffre d'affaires |
| Extranet des adhérents « Mon ORGELANDE » | utilisé par 55 % des adhérents |

**Le système d'information en quelques lignes**

- **Progiciel de gestion intégré (PGI) agricole** de l'éditeur MOISSANDRE Logiciels, installé en 2011 dans la salle informatique du siège : collecte, approvisionnement, comptes des adhérents et comptabilité.
- **Logiciels de pesée et d'analyse** dans chaque site de collecte : ponts-bascules, analyseurs d'humidité et de protéines.
- **Automatismes de ventilation et de séchage** des silos, supervisés à distance par un prestataire spécialisé.
- **Extranet des adhérents « Mon ORGELANDE »** : apports, contrats, factures, préconisations.
- **Outil de préconisation agronomique en ligne**, acquis en 2026, sur abonnement.
- **Tablettes** des 120 itinérants et **nombreux tableurs**.

**Le plan « ORGELANDE 2032 » (février 2028)**

1. Mieux valoriser la récolte des adhérents par la qualité et par des filières contractualisées avec des meuniers et des malteurs, qui exigent la traçabilité de chaque lot.
2. Accompagner les adhérents dans la réduction des intrants et l'agriculture de précision.
3. Moderniser, fiabiliser et sécuriser le système d'information et les silos.
4. Offrir un numérique utile à tous les adhérents, y compris les moins équipés, et sobre.

### ANNEXE 3.1 – L'extranet « Mon ORGELANDE » (demande du conseil d'administration et note de Mme Sabine TRAVENEL, responsable de l'audit interne, juillet 2028)

**A. La demande du conseil d'administration (extrait du procès-verbal de la séance du jeudi 29 juin 2028)**

« Plusieurs administrateurs relaient les plaintes d'adhérents sur l'extranet "Mon ORGELANDE". Le conseil demande à la responsable de l'audit interne de conduire une mission d'audit de l'extranet, de dire s'il rend le service attendu, s'il protège les données des adhérents et s'il est correctement piloté, et de lui en présenter le rapport à sa séance du jeudi 23 novembre 2028, afin que le président puisse en rendre compte à l'assemblée générale du jeudi 14 décembre 2028. »

**B. Note de la responsable de l'audit interne**

- **L'extranet** : ouvert en 2016, il a été développé par une agence web régionale, qui en assure la maintenance. Chaque nuit, il reçoit du PGI les apports, les contrats, les factures et le relevé du compte de chaque adhérent ; les adhérents s'y connectent avec un identifiant et un mot de passe.
- **Les comptes** : l'extranet compte environ 3 400 comptes actifs, alors qu'environ 2 300 adhérents l'utilisent (55 % des 4 200 adhérents). Environ 400 comptes appartiennent à des adhérents sortis de la coopérative (retraite, transmission de l'exploitation), qui peuvent toujours s'y connecter. Dans les exploitations de plusieurs associés, un seul compte est souvent partagé par tous les associés, qui voient les relevés de chacun, y compris ceux d'un associé qui a quitté l'exploitation.
- **Les plaintes reçues de juillet 2027 à juillet 2028 (environ 300)** :
  - pendant la moisson, le soir entre 19 h et 22 h, l'affichage d'un relevé d'apports demande souvent plus de 30 secondes, et l'extranet a été indisponible trois soirs en juillet 2028 ;
  - en mai 2028, après une mise à jour de l'agence web, une douzaine d'adhérents ont pu consulter pendant deux jours les factures et les relevés d'autres adhérents ; personne n'a su dire combien de documents avaient été vus, ni qui devait décider de la suite à donner ;
  - des adhérents ne retrouvent pas leurs factures de plus de deux ans ; d'autres demandent pourquoi ceux d'un associé parti restent visibles.
- **La gouvernance** : aucun propriétaire de l'extranet n'est désigné. La DSI le considère comme un outil des directions, qui le considèrent comme « un outil de l'informatique ». Le contrat de l'agence web se renouvelle chaque année par tacite reconduction, sans niveau de service écrit. Personne ne mesure la disponibilité de l'extranet, ses temps de réponse ni la satisfaction des adhérents ; aucune instance ne l'a examiné depuis son ouverture.
- **La conformité** : l'extranet traite des données personnelles des adhérents (identité, coordonnées, apports, factures, relevés de compte). Aucune information n'est donnée aux adhérents sur l'usage de leurs données ; aucune durée de conservation n'a été fixée ; personne n'est chargé de la protection des données personnelles à ORGELANDE.
- **Les moyens** : je suis seule à l'audit interne, rattachée à la directrice générale depuis 2025 ; je viens de la comptabilité et je n'ai pas de compétence technique en sécurité. Le budget permet de faire appel au cabinet VELDRAC Conseil pour une dizaine de jours. La mission pourrait se dérouler du lundi 18 septembre au vendredi 27 octobre 2028, après la moisson.
- **Les attentes du président** : M. Gautier MORVILLAND souhaite « un rapport clair, qui dise ce qui ne va pas et ce qu'il faut faire, et que je puisse expliquer aux adhérents ».

### ANNEXE 3.2 – Les silos, leurs automatismes et les itinérants (note de M. Hervé LANGERAC, directeur de la collecte et des marchés, et de M. Loïc SARVENTIN, responsable de la sécurité du système d'information, août 2028)

- **Les liaisons** : les 62 sites de collecte sont reliés au siège. Une quarantaine disposent d'une liaison fixe satisfaisante ; les 22 autres, situés dans des zones rurales mal desservies, passent par une liaison radio ou mobile qui se coupe plusieurs fois par jour en moisson.
- **Les automatismes** : dans chaque site, des automates commandent la ventilation des cellules de stockage, à partir de sondes de température placées dans le grain, et les séchoirs de maïs. Le prestataire BRUNAVENT Automatismes les surveille et les règle à distance, grâce à un accès permanent ouvert sur chaque site. Selon M. LANGERAC, un arrêt de la ventilation de plus de deux jours en été peut faire chauffer le grain stocké et le déclasser.
- **Les postes des ponts-bascules** : les 62 postes de pesée fonctionnent sous un système d'exploitation que son éditeur ne met plus à jour depuis 2020. Le logiciel de pesée ne fonctionne pas sur une version plus récente ; son fournisseur annonce une nouvelle version pour 2030.
- **Les tablettes** : les 120 itinérants travaillent sur des tablettes qui contiennent les fiches, les parcelles et les contrats des adhérents qu'ils suivent, soit plusieurs dizaines d'adhérents par tablette. Une dizaine de tablettes ont été perdues ou volées en 2027-2028 ; aucune n'a été retrouvée.
- **Les courriels piégés** : en avril 2028, une trentaine d'itinérants ont reçu un courriel qui imitait la messagerie de la coopérative et leur demandait de « confirmer leur mot de passe ». Six l'ont saisi. L'un des comptes a ensuite servi à envoyer à des adhérents de faux avis de changement des coordonnées bancaires de la coopérative ; deux adhérents ont payé leur facture d'engrais sur le compte frauduleux.
- **Une coopérative voisine** : en juillet 2027, en pleine moisson, une coopérative céréalière voisine a subi un rançongiciel, entré par l'accès à distance d'un prestataire de maintenance. Ses ponts-bascules et sa gestion se sont arrêtés pendant quatre jours ; elle a refusé les bennes, et ses adhérents ont livré leur récolte à des négociants. Selon un écho dans la presse agricole, une partie d'entre eux ne sont pas revenus.
- **Le séchoir du secteur est** : en octobre 2027, pendant le séchage du maïs, une sonde a détecté une surchauffe et l'automate a déclenché une alarme, qui aurait dû être transmise au téléphone de l'agent d'astreinte. La liaison du site était coupée : l'alarme n'est jamais arrivée. Un chauffeur de passage a vu la fumée et prévenu l'agent ; l'incendie a été évité de peu.
- **La moisson** : l'essentiel de la collecte arrive pendant les six semaines de la moisson, quand les silos travaillent sept jours sur sept, de 6 h à 22 h, avec environ 150 saisonniers.

### ANNEXE 3.3 – Les comptes des adhérents et les tableaux de marge (note de M. Bruno ESCARVILLE, directeur administratif et financier, août 2028)

- **Le compte de l'adhérent** : chaque adhérent dispose dans le PGI d'un compte unique. Y figurent, d'un côté, ses achats d'approvisionnement (engrais, semences, produits de protection des plantes, aliments du bétail) et les prestations de conseil facturées ; de l'autre, les paiements de sa récolte, dont le montant résulte des règles fixées par le conseil d'administration. Un relevé mensuel est publié sur l'extranet et envoyé par courrier aux adhérents qui ne l'utilisent pas.
- **Les avoirs et les remises** : environ 6 000 avoirs et remises ont été saisis à la main en 2027-2028 (remises de quantité sur les engrais, retours de marchandises, gestes commerciaux). Le PGI n'impose ni motif, ni plafond, ni validation : un commercial peut accorder une remise de n'importe quel montant, et le même agent du service des comptes des adhérents peut saisir un avoir et le mettre en paiement.
- **La facturation du conseil** : les prestations de conseil facturées (analyses de sol, plans de fumure), environ 1 500 par an, sont relevées chaque trimestre par un export de l'outil de préconisation en ligne. L'export est retraité dans un tableur par une assistante de la direction agronomique, qui ajoute les tarifs et rapproche à la main chaque nom d'adhérent de son numéro dans le PGI, puis le service des comptes des adhérents ressaisit les factures dans le PGI. Personne ne vérifie que toutes les prestations exportées ont été facturées, ni qu'aucune ne l'a été deux fois.
- **Les tableaux de marge** : chaque mois, le contrôle de gestion construit les tableaux de marge par activité et par silo présentés au comité de direction et, chaque trimestre, au conseil d'administration. Il copie une quinzaine d'extractions du PGI dans un classeur de tableurs, puis les corrige à la main (reclassements entre silos, frais de séchage répartis à la main). En février 2028, une erreur de formule avait attribué pendant quatre mois les frais de séchage du silo de la vallée à un autre silo ; en mars 2028, trois versions du tableau du même mois circulaient, avec trois marges différentes pour le même silo.
- **Les réclamations** : environ 800 réclamations d'adhérents sur leur relevé en 2027-2028 ; selon le service des comptes des adhérents, environ une sur trois tient à une remise ou à un avoir erroné, oublié ou saisi deux fois, et environ une sur dix à une prestation de conseil facturée deux fois ou à tort.
- **Les droits** : environ 140 utilisateurs du PGI peuvent créer ou modifier une facture, un avoir ou une remise sur le compte d'un adhérent, dont les 75 commerciaux, les vendeurs des magasins et des stagiaires. Ces droits n'ont jamais été revus.
- **La traçabilité** : le PGI ne conserve que la dernière version d'un avoir, d'une remise ou d'une facture modifiée : on ne sait ni qui l'a modifiée, ni quand, ni pourquoi. Les corrections faites dans les tableurs ne laissent aucune trace.

Aucune écriture, aucune règle comptable et aucun audit légal ne relèvent de cette note.

### ANNEXE 3.4 – La sécurité du système d'information (note de M. Loïc SARVENTIN, responsable de la sécurité du système d'information, et échelle d'évaluation des risques, août 2028)

**A. Note du responsable de la sécurité du système d'information**

Je consacre la moitié de mon temps à la sécurité depuis 2026 ; je suis rattaché au directeur des systèmes d'information. Mme BRASSELIN souhaite soumettre une politique de cybersécurité au conseil d'administration lors de sa séance du jeudi 25 janvier 2029.

- **Aucune règle écrite** : ORGELANDE n'a pas de politique de sécurité du système d'information. La charte informatique date de 2012 ; elle est signée à l'embauche, puis oubliée ; aucune sensibilisation n'a été organisée depuis 2019, et les saisonniers n'en reçoivent aucune.
- **Les sauvegardes du PGI** : elles sont faites chaque nuit sur un serveur situé dans la même salle informatique que le PGI, au siège. Il n'existe aucune copie hors ligne ni hors du siège, et aucune restauration n'a jamais été essayée.
- **Les silos** : sur chaque site, le poste du pont-bascule s'ouvre avec un mot de passe unique, partagé par tous les agents et les saisonniers, et souvent noté sur une étiquette collée sur l'écran.
- **Les prestataires** : les consultants de MOISSANDRE Logiciels se connectent au PGI à distance, à tout moment et sans prévenir, avec un compte d'administrateur commun. BRUNAVENT Automatismes accède en permanence aux automates des 62 sites avec un même identifiant, inchangé depuis 2015. Aucune trace de ces connexions n'est conservée.
- **Le réseau** : dans chaque site, les automates, le poste du pont-bascule et l'analyseur sont reliés au même réseau, lui-même relié sans séparation au réseau de gestion du siège, où se trouve le PGI.
- **Les tablettes** : elles ne sont pas chiffrées, aucun code de verrouillage n'est imposé et on ne peut pas les effacer à distance. La messagerie et le module mobile du PGI s'ouvrent avec un simple mot de passe.
- **La contrainte des métiers** : M. LANGERAC rappelle qu'aucune mesure ne doit arrêter la collecte en moisson, et que les automatismes doivent continuer de fonctionner même lorsque la liaison d'un site est coupée.

**B. Échelle d'évaluation des risques retenue par la direction générale**

| Niveau | Vraisemblance | Gravité |
|---|---|---|
| 1 | minime : jamais observé dans le secteur ; vulnérabilités maîtrisées | mineure : gêne interne, sans effet pour les adhérents |
| 2 | significative : déjà observé dans le secteur ; quelques vulnérabilités | significative : données de quelques adhérents exposées, ou arrêt d'un site pendant moins d'une journée |
| 3 | forte : survenu dans une organisation proche ou annoncé par des incidents dans la coopérative ; vulnérabilités connues et non traitées | grave : données de plusieurs dizaines d'adhérents exposées, ou arrêt de plusieurs sites, ou arrêt de la collecte pendant moins de deux jours |
| 4 | maximale : déjà survenu plusieurs fois dans la coopérative au cours de l'année | critique : arrêt de la collecte pendant plus de deux jours en moisson, atteinte à la sécurité des personnes, ou données de la plupart des adhérents exposées |

Un risque est **prioritaire** lorsque sa vraisemblance et sa gravité sont toutes deux au moins de niveau 3.

### ANNEXE 3.5 – Un numérique responsable pour les adhérents (note de Mme Coralie FRESNAVAL, responsable de la responsabilité sociétale, et demande de la commission « adhérents » du conseil d'administration, juillet 2028)

**A. Note de la responsable de la responsabilité sociétale**

Je suis rattachée à la directrice générale depuis 2027. ORGELANDE ne publie aucun rapport de durabilité ; le plan « ORGELANDE 2032 » veut « un numérique utile à tous les adhérents, y compris les moins équipés, et sobre ».

- **Les adhérents qui n'utilisent pas l'extranet (45 %, environ 1 900)** : interrogés au printemps 2028, ils donnent pour première raison : « c'est trop compliqué » ou « je ne sais pas m'en servir » (35 %) ; « je n'ai ni ordinateur ni téléphone adapté » (30 %) ; « le réseau est insuffisant à la ferme » (25 %) ; « je préfère le papier ou mon technicien » (10 %). Environ 30 % des exploitations sont situées dans des zones mal couvertes par le réseau mobile et sans accès à l'internet à haut débit. Pour réduire ses coûts, la direction administrative et financière propose de supprimer en 2029 l'envoi des relevés par courrier.
- **L'extranet** : il ne s'affiche correctement que sur un ordinateur ; ses caractères sont petits et ses contrastes faibles ; le relevé d'apports pèse environ 8 Mo. L'outil EcoIndex lui attribue la note F, sur une échelle de A à G.
- **Les préconisations** : les préconisations de fertilisation de l'outil en ligne sont envoyées aux adhérents sans explication. L'éditeur présente son outil comme « fondé sur l'intelligence artificielle », sans en expliquer ni les données ni la méthode ; les techniciens-conseil n'ont reçu aucune formation à ce sujet. M. Pascal GUÉDRANNE, adhérent du secteur est : « L'outil m'a conseillé quarante unités d'azote de plus que l'an dernier. Personne n'a su me dire pourquoi. Et c'est la coopérative qui me vend l'engrais. »
- **Les images satellitaires** : toutes les images reçues depuis 2026 sont conservées en haute définition, sans limite de durée, y compris celles que les nuages rendent inutilisables, et chacune est copiée deux fois par les sauvegardes. Leur volume a quadruplé en deux ans ; aucune durée de conservation n'a été fixée.
- **Les tablettes** : les 120 tablettes sont renouvelées toutes ensemble tous les trois ans, quel que soit leur état ; les anciennes sont rangées dans un local du siège ou jetées.
- **L'énergie** : la salle informatique du siège n'a pas de compteur propre ; sa climatisation est réglée à 18 °C toute l'année ; d'anciens serveurs, dont on ignore l'usage, restent allumés. Les postes des silos restent allumés toute l'année, y compris hors campagne. L'inventaire des équipements ne donne pas la date d'achat d'environ 40 % des postes de travail.
- **La mesure** : ORGELANDE n'a jamais mesuré la consommation ni l'empreinte environnementale de son numérique ; aucun chiffre n'est disponible.

**B. Demande de la commission « adhérents » du conseil d'administration (Mme Martine ROUSSELAY, agricultrice, présidente de la commission, 10 juillet 2028)**

« Nous demandons à la direction générale trois choses : que la coopérative n'oublie aucun adhérent en passant au numérique, que l'on nous explique les conseils que l'on nous donne, et que l'on sache enfin ce que pèse notre numérique. »

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les informations relatives aux adhérents exploitants (identité, coordonnées, apports, factures, relevés de compte) et aux salariés sont des données personnelles. Elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; les personnes sont informées des traitements qui les concernent. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est documentée et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle dans les 72 heures. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques, l'engagement de la direction et l'amélioration continue ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Bonnes pratiques de sécurité | Guide d'hygiène informatique de l'ANSSI, version de 2017, « Renforcer la sécurité de son système d'information en 42 mesures » | Guide de bonnes pratiques, et non norme : 42 mesures de base, de niveau standard ou renforcé (sensibilisation, connaissance du système d'information, authentification, sécurisation des postes et du réseau, administration, nomadisme, mises à jour, supervision, réaction aux incidents). | En vigueur |
| Appréciation des risques | EBIOS Risk Manager, version 1.5 (2024), ANSSI | Méthode française d'appréciation et de traitement des risques numériques, en cinq ateliers, qui part des sources de risque et des scénarios d'attaque, y compris par l'écosystème (prestataires, fournisseurs). | En vigueur |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel. Aucun classement d'un système n'est attendu. | Application générale depuis le 02/08/2026 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens et avec une connexion de faible débit. | Publié le 17/05/2024 |

### Travail à faire

Le conseil d'administration doute du service rendu par l'extranet « Mon ORGELANDE » et de la protection des données des adhérents. Les silos, leurs automatismes et les tablettes des itinérants sont exposés à des risques que personne n'a recensés, les comptes des adhérents et les tableaux de marge reposent sur des saisies et des tableurs non contrôlés, et ORGELANDE n'a ni politique de cybersécurité ni mesure de l'empreinte de son numérique, alors que 45 % des adhérents n'utilisent pas l'extranet. Mme BRASSELIN vous demande d'organiser l'audit de l'extranet, d'analyser les risques du système d'information, de proposer la fiabilisation des comptes des adhérents, la politique de cybersécurité et l'architecture de confiance, puis une gouvernance responsable du système d'information et la mesure de son impact environnemental. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La conduite de la mission d'audit de l'extranet « Mon ORGELANDE » (2,5 points)**

Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, la conduite de la mission d'audit de l'extranet demandée par le conseil d'administration : ses objectifs au regard de la performance, de la conformité et de la gouvernance de l'extranet, son périmètre, ses étapes et leur calendrier, ses acteurs et leurs rôles, et ses livrables. Aucun constat d'audit n'est à rédiger ; aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.2 – Les risques des silos, de leurs automatismes et des itinérants (2 points)**

Après avoir présenté la typologie des risques du système d'information (cybermenaces, défaillances opérationnelles, risques réglementaires et risques métiers), identifiez, à partir de l'annexe 3.2, quatre risques des silos, de leurs automatismes et des itinérants, formulés chacun comme un événement redouté, avec ses causes et ses conséquences pour la coopérative, et classez-les dans cette typologie. Les quatre risques couvrent au moins trois des quatre catégories. Aucune analyse d'impact chiffrée et aucun traitement ne sont attendus.

**3.3 – La fiabilisation des comptes des adhérents et des tableaux de marge (2 points)**

Après avoir indiqué ce que recouvre la fiabilisation d'un système d'information comptable et décisionnel, proposez, à partir de l'annexe 3.3, quatre mesures de fiabilisation des comptes des adhérents et des tableaux de marge, relevant respectivement des contrôles applicatifs, des interfaces, des droits d'accès et de la piste d'audit, chacune justifiée par un fait de l'annexe. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.4 – La politique de cybersécurité et l'architecture de confiance (4 points)**

a) Après avoir défini une politique de cybersécurité fondée sur l'analyse des risques, proposez, à partir des annexes 3.2 et 3.4, celle d'ORGELANDE : trois risques évalués avec l'échelle de l'annexe 3.4 B, chacun justifié, puis les principes, le périmètre (siège, silos, itinérants, prestataires) et les engagements de chacun des acteurs. Aucune démarche de reconnaissance formelle d'une norme n'est attendue.

b) Après avoir présenté la notion d'architecture de confiance, proposez, à partir des annexes 3.2 et 3.4, l'architecture de confiance des accès à distance aux automatismes et au PGI et des tablettes des itinérants, en traitant l'authentification, le chiffrement et la segmentation, et en tenant compte de la contrainte de la moisson. Aucun paramétrage d'équipement et aucun produit du marché ne sont attendus.

**3.5 – La gouvernance responsable du système d'information et la mesure de son impact environnemental (3,5 points)**

a) Après avoir défini une gouvernance du système d'information orientée vers la responsabilité sociétale, proposez-la pour ORGELANDE, à partir de l'annexe 3.5 : ses instances et ses acteurs, puis une mesure pour l'inclusion, une pour l'éthique et une pour la sobriété, chacune justifiée par un fait de l'annexe. Le RGESN et l'AI Act ne sont à citer qu'en principe.

b) Présentez la démarche et les outils de mesure de l'impact environnemental du système d'information d'ORGELANDE, puis proposez trois indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte et aucun chiffrage ne sont attendus ; aucun cadre de durabilité n'est à appliquer à ORGELANDE.
