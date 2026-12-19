# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 102

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 34, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en novembre 2028. ALTEVANE Montagne est une société publique locale, société anonyme dont le capital est détenu par le Département, la communauté de communes des vallées d'Altevane et les communes d'Altevane et de Combrelaz, dans un massif des Alpes du Nord. Créée en 2009, elle exploite les domaines skiables de deux stations : Altevane 1800, station d'altitude (de 1 650 à 2 750 mètres, 38 remontées mécaniques, 110 kilomètres de pistes), et Combrelaz, station-village (de 1 150 à 1 850 mètres, 12 remontées mécaniques, 30 kilomètres de pistes), où elle ouvre aussi l'été une télécabine aux piétons, des pistes de VTT de descente et une luge sur rail. Sur l'exercice 2027-2028, clos le 30 septembre 2028, elle a vendu 1,1 million de journées-skieur et réalisé un chiffre d'affaires de 62 M€, dont 87 % de forfaits de ski ; 45 % des forfaits ont été vendus en ligne. Elle emploie 320 salariés permanents et recrute chaque hiver environ 650 saisonniers. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ALTEVANE 2032 », adopté par le conseil d'administration en juin 2028, fixe quatre objectifs. Le premier est d'adapter les deux stations au changement climatique en développant les activités hors de l'hiver, surtout à Combrelaz, dont l'enneigement naturel diminue. Le deuxième est de vendre directement et simplement toute l'offre des stations, avec les partenaires (écoles de ski, loueurs de matériel, office de tourisme intercommunal). Le troisième est de garantir la sécurité et la fiabilité des installations et du système d'information, y compris des systèmes industriels. Le quatrième est de réduire les consommations d'eau, d'énergie et de ressources numériques. Le système d'information comprend un logiciel de billetterie et de contrôle d'accès acquis en 2014 et installé sur les serveurs du siège, qui pilote 420 bornes lisant les forfaits à puce sans contact ; un site de vente en ligne et une application mobile maintenus par une agence web ; un progiciel de gestion intégré (finance, achats, paie) hébergé et maintenu par une entreprise de services du numérique ; un logiciel de gestion de la maintenance des remontées mécaniques ; un logiciel de supervision de la production de neige de culture, fourni avec les 900 enneigeurs par leur intégrateur ; 130 écrans d'affichage dynamique et un réseau Wi-Fi public. La direction des systèmes d'information compte 11 personnes au siège, à Combrelaz ; 9 techniciens automaticiens, rattachés à la direction de l'exploitation, entretiennent les automatismes des remontées et de la production de neige. Les dépenses du système d'information se sont élevées à environ 3,6 M€ en 2027-2028.

Vous êtes directeur (directrice) des systèmes d'information et du numérique depuis septembre 2028, membre du comité de direction et rattaché(e) au directeur général, M. Arnaud SEVRANDIER ; la présidente du conseil d'administration est Mme Josiane MARVOISIN, conseillère départementale, et le directeur de l'exploitation des remontées mécaniques et des pistes est M. Thierry CASTELVOIX. Le directeur général vous confie trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; modéliser, analyser et gouverner les données et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ALTEVANE Montagne et chiffres clés

ALTEVANE Montagne est une société publique locale, société anonyme dont le capital est détenu par quatre collectivités : le Département, la communauté de communes des vallées d'Altevane et les communes d'Altevane et de Combrelaz. Créée en 2009, elle exploite les domaines skiables de deux stations d'un massif des Alpes du Nord ; son siège est à Combrelaz. Elle est dirigée par M. Arnaud SEVRANDIER, directeur général ; son conseil d'administration est présidé par Mme Josiane MARVOISIN, conseillère départementale ; M. Thierry CASTELVOIX dirige l'exploitation des remontées mécaniques et des pistes. Le directeur (la directrice) des systèmes d'information et du numérique, en fonction depuis septembre 2028, est membre du comité de direction et rattaché(e) au directeur général. L'exercice va du 1er octobre au 30 septembre : l'exercice 2027-2028, clos le 30 septembre 2028, est le dernier exercice clos.

**Les deux stations**

| Station | Caractère | Altitudes | Remontées mécaniques | Pistes | Activités d'été |
|---|---|---|---|---|---|
| Altevane 1800 | station d'altitude | de 1 650 à 2 750 m | 38 | 110 km | — |
| Combrelaz | station-village | de 1 150 à 1 850 m | 12 | 30 km | télécabine ouverte aux piétons, pistes de VTT de descente, luge sur rail |

Les deux domaines sont équipés au total de 900 enneigeurs.

**ALTEVANE Montagne en quelques chiffres (exercice 2027-2028)**

| Donnée | Valeur |
|---|---|
| Journées-skieur vendues | 1,1 million |
| Chiffre d'affaires | 62 M€, dont 87 % de forfaits de ski |
| Forfaits vendus en ligne (site et application) | 45 % |
| Salariés permanents | 320 |
| Saisonniers recrutés chaque hiver | environ 650 |
| Direction des systèmes d'information (DSI) | 11 personnes, au siège, à Combrelaz |
| Techniciens automaticiens | 9, rattachés à la direction de l'exploitation |
| Dépenses du système d'information | environ 3,6 M€ |

**Le système d'information en quelques lignes**

- un logiciel de billetterie et de contrôle d'accès acquis en 2014, installé sur les serveurs du siège, qui pilote 420 bornes lisant les forfaits à puce sans contact ;
- un site de vente en ligne et une application mobile, maintenus par une agence web ;
- un progiciel de gestion intégré (finance, achats, paie), hébergé et maintenu par une entreprise de services du numérique ;
- un logiciel de gestion de la maintenance des remontées mécaniques ;
- un logiciel de supervision de la production de neige de culture, fourni avec les 900 enneigeurs par leur intégrateur ;
- 130 écrans d'affichage dynamique et un réseau Wi-Fi public.

**Le plan « ALTEVANE 2032 » (juin 2028)**

1. Adapter les deux stations au changement climatique en développant les activités hors de l'hiver, surtout à Combrelaz, dont l'enneigement naturel diminue.
2. Vendre directement et simplement toute l'offre des stations, avec les partenaires (écoles de ski, loueurs de matériel, office de tourisme intercommunal).
3. Garantir la sécurité et la fiabilité des installations et du système d'information, y compris des systèmes industriels.
4. Réduire les consommations d'eau, d'énergie et de ressources numériques.

### ANNEXE 3.1 – L'audit flash de la gestion de la maintenance des remontées (note de Mme Agathe SOLVERDAN, auditrice interne, octobre 2028)

**A. La mission**

- À la demande du directeur général, l'auditrice interne, qui lui est rattachée, a conduit en octobre 2028 un audit flash de deux semaines sur la gestion de la maintenance des 50 remontées mécaniques des deux stations : entretiens avec le responsable de la maintenance, les chefs d'atelier et les automaticiens ; examen du logiciel de gestion de la maintenance ; échantillon de 40 dossiers d'intervention de l'hiver 2027-2028.
- Le directeur général présentera la note de synthèse de l'audit au comité de direction du lundi 4 décembre 2028, avant l'ouverture de la saison, le samedi 16 décembre 2028.
- Le directeur général vous demande de rédiger, à partir de ces constats, la note de synthèse qu'il présentera, la DSI et la direction de l'exploitation devant porter ensemble le plan d'action.
- La réglementation technique des remontées mécaniques et leur contrôle par l'État n'entrent pas dans le périmètre de l'audit.

**B. Les constats**

| N° | Constat |
|---|---|
| 1 | **Planification annuelle** : chaque printemps, le responsable de la maintenance planifie dans le logiciel toutes les opérations préventives de l'année pour les 50 remontées, soit environ 6 000 opérations ; le plan est complet et validé par le directeur de l'exploitation. |
| 2 | **Fiches de visite** : chaque type d'appareil dispose de fiches de visite détaillées et à jour, qui décrivent les points à vérifier et les valeurs attendues. |
| 3 | **Contrôles quotidiens** : chaque matin d'ouverture, le conducteur de chaque remontée fait les contrôles prévus avant l'ouverture au public et les note sur un carnet papier ; les techniciens les ressaisissent dans le logiciel, en principe en fin de semaine. Dans l'échantillon de février 2028, un tiers des contrôles ont été ressaisis plus de dix jours après ; trois carnets de Combrelaz ont été perdus. |
| 4 | **Opérations préventives en retard** : en 2027-2028, 20 % des opérations préventives ont été faites après la date prévue, dont la moitié plus d'un mois après. Le logiciel peut éditer un état des retards, mais personne ne le consulte. |
| 5 | **Pièces de rechange** : le stock (environ 4 000 références) est suivi par le magasinier dans un tableur, hors du logiciel ; les dossiers d'intervention n'indiquent pas les pièces utilisées. En janvier 2028, une pièce notée en stock manquait : un télésiège de Combrelaz est resté arrêté deux jours pendant les vacances. |
| 6 | **Comptes partagés** : les 30 techniciens de maintenance utilisent trois comptes, un par atelier ; les mots de passe n'ont pas changé depuis 2021 et sont affichés dans les ateliers. On ne sait pas qui a saisi ni qui a validé une intervention. |
| 7 | **Historique incomplet** : pour trois télésièges d'Altevane 1800, les grandes inspections faites par le constructeur en 2026 et en 2027 ne figurent pas dans le logiciel ; ses rapports, reçus par courriel, sont restés dans la messagerie du responsable de la maintenance. |
| 8 | **Logiciel non mis à jour** : la version installée sur les serveurs du siège date de 2021 ; l'éditeur a publié trois versions depuis et ne corrige plus celle-ci depuis janvier 2026. Aucune mise à jour n'a été planifiée, faute de responsable désigné entre la DSI et la direction de l'exploitation. |

**C. L'appréciation de l'auditrice**

« La maintenance est bien préparée, mais ce qui a été fait, par qui et quand ne se prouve pas toujours. »

### ANNEXE 3.2 – Des forfaits saison en jetons ? (proposition de TRAZÉLIS et note de M. Damien ROCHEBRAZ, directeur commercial et marketing, octobre 2028)

**A. Extraits de la proposition de TRAZÉLIS, jeune pousse créée en 2026**

- **Le principe** : chacun des quelque 9 000 forfaits saison vendus chaque hiver serait émis sous la forme d'un jeton non fongible inscrit sur une chaîne de blocs publique et conservé dans un portefeuille numérique que le skieur ouvre sur son téléphone.
- **La revente** : un skieur qui ne skie plus pourrait revendre son forfait saison à un autre skieur sur la place de marché de TRAZÉLIS ; la place de marché encaisserait le prix en euros et reverserait à ALTEVANE Montagne une commission de 10 % de chaque revente, tandis qu'un programme inscrit sur la chaîne de blocs enregistrerait le transfert du jeton au nouveau détenteur. La chaîne conserverait l'historique de tous les détenteurs successifs de chaque forfait.
- **Les souvenirs numériques** : chaque soir, le skieur recevrait un jeton « souvenir » de sa journée (remontées empruntées, dénivelé descendu, photo du domaine), qu'il pourrait collectionner et échanger.
- **Les coûts annoncés** : 150 k€ de mise en place, puis un abonnement de 60 k€ par an ; les frais de transaction de la chaîne de blocs, dus à chaque revente et à chaque jeton émis, sont réglés par TRAZÉLIS dans la monnaie de cette chaîne et refacturés en euros aux skieurs. TRAZÉLIS estime les commissions de revente à environ 40 k€ par an.
- **Les paiements** : les forfaits, les reventes et les frais restent payés en euros, par les moyens de paiement habituels ; ni ALTEVANE Montagne ni les skieurs ne détiennent de cryptoactif.
- TRAZÉLIS ne précise pas le mode de validation de la chaîne de blocs retenue.

**B. Note du directeur commercial et marketing**

- « L'idée séduira les jeunes skieurs et donnera une image innovante à nos deux stations. »
- « La revente existe déjà, sans nous : l'hiver dernier, les agents ont repéré environ 150 forfaits saison utilisés par une autre personne que leur titulaire, souvent achetés sur des sites d'annonces. Nos conditions de vente interdisent aujourd'hui le prêt et la revente. »
- « Les forfaits saison portent la photo de leur titulaire, que les agents comparent à l'œil au visage du skieur. Qui changera la photo à chaque revente ? Faudra-t-il inscrire la photo ou le nom sur la chaîne de blocs ? »
- « Nos 420 bornes ne lisent que les cartes à puce sans contact : le jeton devrait rester rattaché à une carte, et notre logiciel de billetterie devrait être relié à la chaîne de blocs. Son éditeur ne l'a jamais fait. »
- « Beaucoup de nos clients sont des familles et des skieurs âgés : ouvriront-ils un portefeuille numérique ? »
- « Notre plan veut réduire nos consommations de ressources numériques : que consommeront ces jetons et ces souvenirs envoyés chaque soir ? »

Aucune analyse juridique, aucune règle fiscale et aucune règle des comptes ne sont attendues ; aucun jeton n'est à classer dans une catégorie juridique.

### ANNEXE 3.3 – Les installations connectées (note de M. Kévin SORBELLAZ, chef d'équipe des automaticiens, projet de caméras et échelle d'évaluation des risques, octobre 2028)

**A. Note du chef d'équipe des automaticiens**

- **La supervision de la neige** : les six postes de supervision de la production de neige (quatre à Altevane 1800, deux à Combrelaz) fonctionnent sous un système d'exploitation dont l'éditeur ne publie plus de correctif de sécurité depuis 2020. Selon FRIMAZEL, l'intégrateur des enneigeurs, le logiciel de supervision ne fonctionnera sur un système récent qu'avec sa prochaine version, annoncée pour 2030. Ces postes servent aussi à lire la messagerie et à échanger des fichiers par clé USB.
- **La télémaintenance du constructeur** : CORVAZIN, constructeur de 20 des 50 remontées, accède à distance à leurs automates par un accès ouvert jour et nuit, avec un identifiant et un mot de passe uniques, inchangés depuis 2019 et connus de tous ses techniciens. Nous ne savons pas quand il se connecte ni ce qu'il modifie.
- **Un seul intégrateur pour les enneigeurs** : FRIMAZEL est le seul à connaître le paramétrage des 900 enneigeurs et du logiciel de supervision ; aucun document ne le décrit. En novembre 2027, son unique technicien spécialisé était en congé : la production de neige a été arrêtée trois nuits sur deux secteurs de Combrelaz, avant l'ouverture.
- « Ces installations tournent bien ; mais le jour où l'une d'elles s'arrête, nous ne savons pas faire sans nos prestataires. »

**B. Le projet de caméras aux départs des remontées (présenté par M. Thierry CASTELVOIX et M. Damien ROCHEBRAZ)**

- **Le dispositif** : 40 caméras aux départs des 25 remontées les plus fréquentées ; un logiciel d'intelligence artificielle, fourni par une entreprise spécialisée, compterait les personnes présentes dans chaque file d'attente et estimerait le temps d'attente, affiché toutes les cinq minutes sur les 130 écrans et dans l'application, pour mieux répartir les skieurs sur le domaine.
- **Le comptage** : le logiciel compte des silhouettes ; il ne reconnaît aucune personne.
- **Les images** : le fournisseur propose de conserver toutes les images dans son centre de données, sans durée fixée, « au cas où » (litige, accident, amélioration de son logiciel). Aucune information des skieurs n'est prévue à ce stade ; le délégué à la protection des données n'a pas été consulté.
- **L'essai** : un essai d'une semaine sur trois remontées, en mars 2028, a donné de bons résultats par beau temps ; sous la neige et à contre-jour, le logiciel a affiché cinq minutes d'attente quand les skieurs attendaient vingt minutes.

Aucun droit de la vidéoprotection n'est à traiter.

**C. Échelle d'évaluation des risques d'ALTEVANE Montagne**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | rare : moins d'une fois en dix ans | mineure : gêne limitée, sans arrêt d'installation ni atteinte aux personnes |
| 2 | possible : une fois en trois à dix ans | significative : arrêt d'une installation pendant quelques heures hors des jours de pointe, réclamations isolées |
| 3 | probable : une fois en un à trois ans | grave : arrêt d'un secteur ou d'une station un jour de pointe, atteinte aux données personnelles ou à la confiance des skieurs |
| 4 | fréquente : plusieurs fois par an | critique : atteinte possible à la sécurité des personnes, arrêt de plusieurs jours ou mise en cause publique de la société |

Niveau de risque = probabilité × gravité : de 1 à 3, faible ; de 4 à 6, moyen ; 8 ou 9, élevé ; 12 ou 16, critique.

### ANNEXE 3.4 – Les recettes des forfaits (note de Mme Claire DESPRAMONT, directrice administrative et financière, octobre 2028)

- **Trois canaux de vente** : en 2027-2028, les forfaits ont rapporté environ 54 M€. En nombre, 45 % ont été vendus en ligne, sur le site et l'application, et payés par carte auprès d'un prestataire de paiement, qui reverse les sommes tous les deux jours, déduction faite de sa commission ; environ 45 % aux 20 caisses des deux stations (14 à Altevane 1800, 6 à Combrelaz), payés en espèces ou par carte ; environ 10 % par environ 200 revendeurs (comités d'entreprise, hébergeurs), qui paient sur facture à 30 jours.
- **De la billetterie au progiciel** : chaque matin, une comptable exporte du logiciel de billetterie les ventes de la veille, les retravaille dans un tableur (regroupements par tarif, corrections des erreurs repérées) et les saisit à la main dans le progiciel de gestion intégré. Les fichiers retravaillés ne sont pas conservés. Les reversements du prestataire de paiement et les règlements des revendeurs sont rapprochés des ventes une fois par mois, dans un autre tableur.
- **Les caisses** : chaque soir, chaque caissier compte sa caisse ; le chef de caisse reporte le total dans un tableur. Tout caissier peut annuler une vente, sans validation ni motif.
- **Les écarts** : au 30 septembre 2028, environ 150 k€ d'écart restent inexpliqués entre les ventes enregistrées par le logiciel de billetterie et les sommes encaissées.
- **Les forfaits gratuits** : environ 30 000 forfaits gratuits sont délivrés chaque hiver (personnel et familles, enfants de moins de cinq ans, invitations) : le caissier choisit le tarif « gratuit », sans justificatif, sans noter le bénéficiaire ni la personne qui l'a demandé.
- **Les tarifs** : les trois chefs de caisse paramètrent les tarifs et les promotions dans le logiciel de billetterie et encaissent aussi ; ils partagent avec le responsable de la billetterie, M. Julien FARGESOL, un même compte d'administration. En février 2028, un skieur a signalé qu'un forfait de six jours était vendu en ligne au prix d'un forfait d'une journée depuis le matin ; personne ne sait qui avait modifié le tarif.
- « Je ne veux plus présenter au conseil d'administration un écart que personne ne sait expliquer. »

Le logiciel de billetterie actuel est conservé. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

### ANNEXE 3.5 – L'incident du télésiège (chronologie, constats et extrait du compte rendu du comité de direction du lundi 6 mars 2028)

**A. Chronologie**

| Date et heure | Événement |
|---|---|
| vendredi 18 février 2028, 22 h | un technicien de CORVAZIN installe à distance une mise à jour du programme de l'automate du principal télésiège d'Altevane 1800, qui dessert le cœur du domaine ; ni les automaticiens ni la DSI n'en sont informés |
| samedi 19 février 2028, 8 h 30 | samedi de vacances scolaires : à l'ouverture, le télésiège refuse de démarrer ; l'automate signale un défaut |
| 9 h | les deux automaticiens d'astreinte recherchent une panne mécanique ou électrique |
| 10 h | appel de l'assistance de CORVAZIN, qui ouvre à 10 h le samedi |
| 11 h | CORVAZIN identifie sa mise à jour de la veille ; la DSI, qui n'a pas d'astreinte le week-end, est prévenue par téléphone |
| 12 h 30 | CORVAZIN réinstalle à distance la version précédente : le télésiège redémarre après quatre heures d'arrêt |

**B. Constats établis après l'incident**

- Les files d'attente ont dépassé une heure aux remontées voisines ; environ 400 réclamations de skieurs ont été reçues et l'arrêt a eu un écho dans la presse régionale.
- Un seul réseau, sans cloisonnement, relie la bureautique du siège et des stations, les 20 caisses, les 420 bornes, les postes de supervision de la neige et les automates des remontées ; seul le Wi-Fi public en est séparé. Depuis n'importe quel poste de bureau, on peut joindre l'automate d'un télésiège.
- Les automates et les postes de supervision s'ouvrent avec des comptes communs, dont les mots de passe sont connus de tous les automaticiens et des techniciens des prestataires.
- Les accès à distance de CORVAZIN et de FRIMAZEL ne sont ni chiffrés ni enregistrés. Leurs contrats de maintenance ne disent rien de la sécurité ni de l'information d'ALTEVANE Montagne avant une intervention.
- ALTEVANE Montagne n'a aucun responsable de la sécurité du système d'information. Le directeur de l'exploitation répond de la sécurité des installations et des personnes transportées. M. Bruno SALVENTAZ, juriste, est délégué à la protection des données à mi-temps.

**C. Extrait du compte rendu du comité de direction du lundi 6 mars 2028**

- **M. Thierry CASTELVOIX, directeur de l'exploitation** : « Les automates commandent la sécurité des remontées : c'est mon domaine. Je ne veux pas qu'une décision prise au siège puisse arrêter un télésiège. »
- **M. Hervé CALMONDIN, responsable de l'exploitation et de l'assistance à la DSI** : « La DSI gère l'informatique de gestion ; les automates ne sont pas de notre ressort. Mais tout passe par notre réseau. »
- **M. Arnaud SEVRANDIER, directeur général** : « Je veux savoir qui décide quoi, et que plus personne ne touche à un automate sans que nous le sachions. »
- **Décisions** : créer un poste de responsable de la sécurité du système d'information, à pourvoir au début de 2029, dont le rattachement reste à fixer ; présenter chaque année la sécurité des systèmes industriels au conseil d'administration, comme l'a demandé sa présidente, Mme Josiane MARVOISIN.

Aucun paramétrage d'équipement, aucun test technique de sécurité et aucune démarche de certification ne sont attendus.

### ANNEXE 3.6 – Héberger et afficher plus sobrement (note de Mme Inès MOURGEVAL, responsable RSE, inventaire et options d'hébergement, octobre 2028)

**A. Note de la responsable RSE**

- Le quatrième objectif d'« ALTEVANE 2032 » vise aussi les ressources numériques. Le système d'information n'a aujourd'hui aucune règle de sobriété ni de durabilité, et son empreinte n'a jamais été mesurée ; aucun chiffre n'est demandé à ce stade.
- **Mme Josiane MARVOISIN, présidente du conseil d'administration** : « Le Département a ouvert un centre de données public mutualisé dont la chaleur chauffe une piscine. Je comprendrais mal que notre société publique l'ignore ; mais je ne veux pas d'un choix de façade. »
- **Un maire administrateur** : « En mai, Altevane 1800 est fermée, et nos écrans y restent allumés toute la nuit. C'est ce que voient les habitants. »
- **M. Damien ROCHEBRAZ, directeur commercial et marketing** : « Les écrans sont notre vitrine : nous y diffusons l'ouverture des pistes, la météo, les images des webcams et les publicités de nos partenaires. »

**B. Inventaire (octobre 2028)**

| Élément | Quantité | Pratique actuelle |
|---|---|---|
| Salle informatique du siège, à Combrelaz | aménagée en 2012 ; 25 serveurs physiques, dont environ un tiers peu ou pas utilisés | climatisation d'origine, tombée en panne deux fois pendant l'été 2028 ; elle héberge le logiciel de billetterie, le logiciel de gestion de la maintenance, la messagerie et les fichiers partagés |
| Salle de secours à Altevane 1800 | aménagée en 2016 ; 8 serveurs | serveurs allumés en permanence, qui tiennent une copie de la billetterie ; aucun essai de bascule depuis 2022 ; station fermée de fin avril à début décembre |
| Écrans d'affichage dynamique | 130, installés en 2017 (90 à Altevane 1800, 40 à Combrelaz) | allumés jour et nuit toute l'année, y compris quand les stations sont fermées ; luminosité maximale ; contenus vidéo en boucle |
| Postes de caisse | 20, avec leurs imprimantes de forfaits | renouvelés tous les trois ans, par lot complet, quel que soit leur état ; les anciens postes sont remis à un collecteur de déchets électroniques |

**C. Trois options pour héberger les serveurs du siège (première étude de la DSI)**

| | Option 1 : rénover la salle du siège | Option 2 : hébergeur en nuage de dimension mondiale | Option 3 : centre de données public mutualisé du Département |
|---|---|---|---|
| Principe | nouvelle climatisation ; serveurs regroupés sur moins de machines par la virtualisation ; salle de secours conservée | serveurs remplacés par des services loués à l'usage, dans les centres de données de l'hébergeur situés dans l'Union européenne | serveurs d'ALTEVANE Montagne installés ou recréés dans le centre ouvert en 2025 par le Département à 50 km du siège, déjà utilisé par plusieurs collectivités |
| Énergie et efficacité | petite salle, refroidie moins efficacement qu'un grand centre | centres très efficaces ; l'hébergeur annonce une électricité « majoritairement renouvelable », sans détail par site ni information sur la fabrication de ses serveurs | centre récent et efficace ; chaleur récupérée pour chauffer une piscine ; consommations publiées chaque année |
| Maîtrise et localisation | sur place, maîtrise complète ; compétences d'exploitation à garder à la DSI | siège de l'hébergeur hors de l'Union européenne : données soumises aussi au droit de son pays d'origine ; dépendance à ses conditions et à ses prix | dans le département, opérateur public ; capacité limitée : une place est réservée à ALTEVANE Montagne jusqu'au printemps 2029 ; pas d'équipe de support la nuit |
| Résilience | dépend de la salle de secours, jamais éprouvée | plusieurs centres de données, bascule automatique | un seul site ; liaison réseau avec les stations à renforcer |
| Délai | travaux pendant l'intersaison 2029 | quelques mois ; certaines applications à adapter | installation possible à l'automne 2029 |

Aucun chiffrage n'est fourni. Aucun calcul d'empreinte et aucune procédure de choix d'un prestataire ne sont attendus.

### ANNEXE 3.7 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des skieurs, des clients et des salariés, y compris les images où une personne peut être reconnue, sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) ; aucun système d'IA du cas n'est à classer dans une catégorie de risque |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, rôles et responsabilités définis, appréciation et traitement des risques, amélioration continue ; ses mesures couvrent notamment les relations avec les fournisseurs et le contrôle des accès |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; chaque accès est authentifié, autorisé selon le besoin et contrôlé ; le réseau est découpé en zones dont les échanges sont limités ; ce modèle complète la défense en profondeur sans la remplacer |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Cryptoactifs | règlement (UE) 2023/1114 du 31 mai 2023 (MiCA), applicable depuis le 30 décembre 2024 | il encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les prestataires de services sur cryptoactifs. Il ne s'applique pas aux cryptoactifs uniques et non fongibles. Aucun jeton n'est à classer dans une catégorie juridique |
| Écoconception des services numériques | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié le 17 mai 2024 par l'Arcep et l'Arcom, en lien avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…) : vérifier l'utilité d'un service, le dimensionner au juste besoin, alléger ses contenus, le rendre utilisable sur des équipements anciens |
| Empreinte environnementale du numérique | loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | sensibiliser au numérique responsable, limiter le renouvellement des terminaux, promouvoir l'écoconception des services numériques, rendre les centres de données et les réseaux moins énergivores |

### Travail à faire

La saison 2028-2029 ouvre le 16 décembre 2028. L'audit flash de la maintenance des remontées montre que ce qui a été fait ne se prouve pas toujours ; une jeune pousse propose des forfaits saison en jetons ; les installations connectées dépendent de prestataires et un projet de caméras se prépare ; les recettes des forfaits présentent un écart inexpliqué ; en février 2028, une mise à jour faite à distance a arrêté un télésiège pendant quatre heures ; enfin, les élus demandent un système d'information plus sobre. M. SEVRANDIER vous demande d'auditer, de sécuriser et de rendre durable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.7 ainsi que vos connaissances professionnelles.

**3.1 – La note de synthèse de l'audit flash (2 points)**

Après avoir indiqué en deux phrases au plus ce qu'est une note de synthèse d'audit et ce qui la distingue du rapport d'audit, rédigez, à partir de l'annexe 3.1, la note de synthèse de l'audit flash adressée au directeur général, en vingt lignes au plus : appréciation d'ensemble, constats majeurs et risques, recommandations priorisées avec leur responsable et leur échéance.

Aucune démarche d'audit n'est à décrire ; aucune réglementation technique des remontées et aucun audit légal ne sont attendus.

**3.2 – Des forfaits saison en jetons ? (1 point)**

Après avoir défini un jeton non fongible, appréciez, à partir des annexes 3.2 et 3.7, la valeur ajoutée, les coûts et les limites du projet de forfaits saison en jetons proposé par TRAZÉLIS, puis concluez.

Aucun développement de chaîne de blocs et aucune analyse juridique ne sont attendus.

**3.3 – Les risques des installations connectées et du projet de caméras (2,5 points)**

Après avoir indiqué en quoi un risque lié au système d'information peut être réglementaire, éthique ou technologique, identifiez, à partir des annexes 3.3 et 3.7, quatre risques des installations connectées et du projet de caméras, qui couvrent ces trois dimensions. Pour chacun, précisez sa dimension principale, évaluez-le avec l'échelle de l'annexe 3.3 en justifiant sa probabilité et sa gravité, et proposez un traitement organisationnel.

L'architecture du réseau relève de la question 3.5. Aucune reconnaissance des personnes, aucun droit de la vidéoprotection et aucun test technique de sécurité ne sont attendus.

**3.4 – Fiabiliser la chaîne des recettes des forfaits (1,5 point)**

Après avoir indiqué en une phrase ce que recouvre la fiabilisation d'un système d'information comptable et de gestion, proposez, à partir de l'annexe 3.4, quatre mesures de fiabilisation de la chaîne des recettes des forfaits, de la vente au progiciel de gestion intégré : une mesure de contrôle applicatif, une mesure portant sur l'interface, une mesure de séparation des tâches et une mesure de piste d'audit, chacune justifiée par un constat de l'annexe.

Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus.

**3.5 – La gouvernance et l'architecture de confiance des systèmes critiques (3,5 points)**

a) Après avoir défini un système critique, proposez, à partir des annexes 3.3, 3.5 et 3.7, la répartition des rôles et des responsabilités dans la gouvernance des systèmes critiques d'ALTEVANE Montagne entre la direction générale, le directeur de l'exploitation, la DSI, le responsable de la sécurité du système d'information à désigner, dont vous proposerez le rattachement, les automaticiens, le constructeur et l'intégrateur, et le délégué à la protection des données. (2 points)

b) Présentez les principes d'une architecture de confiance entre l'informatique de gestion et les systèmes industriels (segmentation, authentification des accès à distance, chiffrement), en les appliquant au cas. (1,5 point)

Aucun paramétrage d'équipement, aucun test technique de sécurité et aucune démarche de certification ne sont attendus ; aucun assujettissement n'est à déterminer.

**3.6 – Un système d'information responsable (3,5 points)**

a) Après avoir défini une stratégie du système d'information responsable, proposez, à partir des annexes 3.6 et 3.7, trois principes de durabilité et de sobriété pour le système d'information d'ALTEVANE Montagne, chacun appliqué au cas, et indiquez les exigences de la loi REEN et du RGESN mobilisables en principe. (1,5 point)

b) Appréciez les trois options d'hébergement de l'annexe 3.6 au regard de leurs effets environnementaux, de la maîtrise des données et de la résilience, recommandez-en une, puis proposez la transition de l'affichage dynamique des deux stations. (2 points)

Aucun chiffre d'étude nationale, aucun calcul d'empreinte et aucune procédure de choix d'un prestataire ne sont attendus.
