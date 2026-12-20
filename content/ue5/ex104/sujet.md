# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 104

**DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 35, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2028. VELMORANE Analyses est une société par actions simplifiée fondée en 1994 par M. Bernard VARGNOLLE ; sa famille en détient 65 % du capital et le fonds d'investissement ARDESCAL Partenaires 35 % depuis 2025. Elle exploite neuf laboratoires d'analyses dans l'ouest de la France, dont le laboratoire principal, à Montrévoz, où se trouve son siège : cinq laboratoires historiques et quatre laboratoires rachetés, trois au groupe SOLVÉRIC en 2026 et un laboratoire indépendant en 2027. Ses laboratoires analysent les aliments (microbiologie, contaminants, allergènes), les eaux, les sols et l'air pour 3 200 clients : industriels de l'agroalimentaire, exploitants de réseaux d'eau, bureaux d'études et collectivités. Ils sont accrédités pour la plupart de leurs analyses et n'effectuent aucune analyse médicale. En 2027, VELMORANE Analyses a traité environ 1,4 million d'échantillons, réalisé un chiffre d'affaires de 92 M€ et employé 860 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « VELMORANE 2031 », adopté par le comité stratégique en novembre 2027, fixe quatre objectifs. Le premier est d'intégrer les laboratoires rachetés en harmonisant les méthodes, les outils et les pratiques. Le deuxième est de rendre les résultats plus vite et sous une forme directement exploitable par les clients. Le troisième est de garantir l'intégrité, la confidentialité et la disponibilité des résultats, dont dépendent l'accréditation et la confiance des clients. Le quatrième est de réduire l'empreinte environnementale de l'activité et de répondre aux attentes environnementales, sociales et de gouvernance du fonds et des clients. Le système d'information comprend trois logiciels de gestion de laboratoire (celui des laboratoires historiques, développé par un éditeur en 2008, et les deux logiciels des laboratoires rachetés), qui enregistrent les échantillons, reçoivent les résultats d'environ 400 instruments connectés et éditent les rapports d'essais ; deux progiciels de gestion intégrés (finance, achats, facturation) ; un portail où les clients téléchargent leurs rapports en PDF ; un entrepôt de données construit en 2019 ; une messagerie et une bureautique en nuage. La direction des systèmes d'information compte 24 personnes, au siège et dans les deux plus grands laboratoires ; les dépenses du système d'information se sont élevées à environ 5,5 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la présidente, Mme Hélène VARGNOLLE, fille du fondateur ; le directeur des opérations des laboratoires est M. Didier CAMPERNOT. La présidente vous confie trois travaux : planifier, cartographier et conduire l'évolution du système d'information (dossier 1) ; organiser, analyser et gouverner les données et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de VELMORANE Analyses et chiffres clés

VELMORANE Analyses est une société par actions simplifiée fondée en 1994 par M. Bernard VARGNOLLE. Son capital est détenu à 65 % par la famille VARGNOLLE et, depuis 2025, à 35 % par le fonds d'investissement ARDESCAL Partenaires, qui siège à son comité stratégique. Son siège est à Montrévoz, dans l'ouest de la France, où se trouve aussi son laboratoire principal. Elle est présidée par Mme Hélène VARGNOLLE, fille du fondateur ; M. Didier CAMPERNOT dirige les opérations des laboratoires. Le directeur (la directrice) des systèmes d'information, en fonction depuis janvier 2028, est membre du comité de direction et rattaché(e) à la présidente. L'exercice correspond à l'année civile : l'exercice 2027, clos le 31 décembre 2027, est le dernier exercice clos.

**Les neuf laboratoires**

| Laboratoires | Nombre | Origine |
|---|---|---|
| Laboratoires historiques | 5, dont le laboratoire principal de Montrévoz | historiques |
| Laboratoires rachetés au groupe SOLVÉRIC | 3 | rachetés en 2026 |
| Laboratoire indépendant racheté | 1 | racheté en 2027 |
| **Total** | **9** | |

Les laboratoires analysent les aliments (microbiologie, contaminants, allergènes), les eaux, les sols et l'air. Ils sont accrédités pour la plupart de leurs analyses et n'effectuent aucune analyse médicale.

**VELMORANE Analyses en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Échantillons traités | environ 1,4 million |
| Clients | 3 200 : industriels de l'agroalimentaire, exploitants de réseaux d'eau, bureaux d'études et collectivités |
| Chiffre d'affaires | 92 M€ |
| Salariés | 860 |
| Direction des systèmes d'information (DSI) | 24 personnes, au siège et dans les deux plus grands laboratoires |
| Dépenses du système d'information | environ 5,5 M€ |

**Le système d'information en quelques lignes**

- trois logiciels de gestion de laboratoire : celui des laboratoires historiques, développé par un éditeur en 2008, et les deux logiciels des laboratoires rachetés ; ils enregistrent les échantillons, reçoivent les résultats d'environ 400 instruments connectés et éditent les rapports d'essais ;
- deux progiciels de gestion intégrés (finance, achats, facturation) ;
- un portail où les clients téléchargent leurs rapports en PDF ;
- un entrepôt de données construit en 2019 ;
- une messagerie et une bureautique en nuage.

**Le plan « VELMORANE 2031 » (novembre 2027)**

1. Intégrer les laboratoires rachetés en harmonisant les méthodes, les outils et les pratiques.
2. Rendre les résultats plus vite et sous une forme directement exploitable par les clients.
3. Garantir l'intégrité, la confidentialité et la disponibilité des résultats, dont dépendent l'accréditation et la confiance des clients.
4. Réduire l'empreinte environnementale de l'activité et répondre aux attentes environnementales, sociales et de gouvernance du fonds et des clients.

### ANNEXE 2.1 – L'entrepôt de données et les nouveaux besoins (note de Mme Armelle CORVESANT, responsable des données à la DSI, et demandes des clients, février 2028)

**A. L'entrepôt de données aujourd'hui**

- **Ce qu'il contient** : construit en 2019, l'entrepôt de données réunit les échantillons, les résultats validés et les clients des cinq laboratoires historiques. Il est alimenté chaque nuit par le seul logiciel de gestion de laboratoire de ces laboratoires. Les quatre laboratoires rachetés, qui ont traité environ 500 000 des 1,4 million d'échantillons de 2027, en sont absents : leurs chiffres arrivent une fois par mois, dans des tableurs.
- **Le chargement** : chaque nuit, l'entrepôt est vidé puis rechargé en totalité, depuis 2019. Le chargement durait deux heures en 2019 ; il en dure sept en 2027. Lancé à 23 h, il s'achève vers 6 h ; trois fois en janvier 2028, il n'était pas terminé à 8 h, quand les laboratoires et la direction commerciale consultent leurs tableaux.
- **Les sites des clients** : un même site de prélèvement d'un client (une usine, un captage, une station de traitement) est décrit différemment d'un laboratoire à l'autre : nom saisi librement, adresse ou code interne du client.
- **Les données brutes des instruments** : les courbes, les spectres et les images des boîtes de culture produits par les quelque 400 instruments connectés sont conservés sur les disques locaux de chaque laboratoire : environ 60 To, dont la moitié d'images, et environ 10 To de plus chaque année. Le nom des fichiers porte tantôt le numéro de l'échantillon, tantôt seulement la date et l'instrument. Ces données ne sont jamais réutilisées.

**B. Trois nouveaux besoins**

| Demandeur | Besoin | Ce que permet l'entrepôt actuel |
|---|---|---|
| Un groupe laitier client (40 sites de production, suivis par des laboratoires historiques et par des laboratoires rachetés) | les tendances de ses résultats de microbiologie, site par site, sur cinq ans | un historique depuis 2019 pour les seuls laboratoires historiques ; des sites décrits différemment selon les laboratoires |
| Un industriel des plats cuisinés client | être alerté dans l'heure quand un résultat validé dépasse, pour un contaminant, le seuil fixé dans son contrat | des données disponibles le lendemain matin, au mieux ; le client découvre aujourd'hui le dépassement en lisant son rapport |
| L'équipe de microbiologie de Montrévoz | réutiliser les images des boîtes de culture pour un projet d'intelligence artificielle de comptage des colonies | aucune donnée brute dans l'entrepôt |

**C. Les échanges de résultats**

- **Avec les clients** : les rapports d'essais sont remis en PDF. Les industriels de l'agroalimentaire et les exploitants de réseaux d'eau ressaisissent les résultats dans leurs propres systèmes ; le groupe laitier y consacre l'équivalent de deux personnes à temps plein et a signalé une dizaine d'erreurs de recopie en 2027. Ce groupe et un exploitant de réseaux d'eau demandent à recevoir leurs résultats par une API ; des clients plus petits demandent « au moins un fichier que l'on puisse ouvrir dans un tableur ». D'un laboratoire à l'autre, un même paramètre analysé porte un libellé et une unité différents.
- **Avec les instruments** : les quelque 400 instruments connectés, d'une trentaine de fabricants, produisent chacun leurs résultats dans un fichier au format propre à son fabricant. Chaque liaison entre un modèle d'instrument et un logiciel de gestion de laboratoire est une interface particulière : environ 150 interfaces sont à maintenir, et chaque nouvelle version du logiciel d'un instrument en rend quelques-unes inutilisables.

Aucun détail technique des échanges, aucun schéma technique et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.2 – Les délais de rendu des résultats (extrait des données et tableau de bord actuel, février 2028)

**A. Comment chaque laboratoire calcule le délai de rendu**

| Laboratoires | Point de départ | Point d'arrivée | Unité |
|---|---|---|---|
| Laboratoires historiques (A, à Montrévoz, et B à E) | enregistrement de l'échantillon dans le logiciel | validation du rapport d'essais | jours ouvrés |
| Laboratoires rachetés au groupe SOLVÉRIC (F, G et H) | réception de l'échantillon | mise à disposition du rapport au client | jours calendaires |
| Laboratoire racheté en 2027 (I) | réception de l'échantillon | mise à disposition du rapport au client | jours ouvrés |

Dans les laboratoires historiques, les échantillons reçus le vendredi après-midi ou le samedi ne sont enregistrés que le lundi.

**B. Qualité des données des délais (extraction de l'année 2027, neuf laboratoires)**

- **Horodatages manquants** : pour 8 % des échantillons, la date de réception n'est pas renseignée (échantillons déposés de nuit dans la boîte de dépôt ou remis par un transporteur) ; dans les laboratoires qui calculent le délai à partir de la réception, ils sont écartés du calcul sans que personne en soit averti.
- **Doublons** : 3 % des lignes sont des réanalyses (confirmation d'un résultat positif, nouvel essai après un incident) qui portent le même numéro d'échantillon ; chaque ligne est comptée comme un échantillon distinct, avec son propre délai.

**C. Extrait des données de janvier 2028 (six lignes)**

| N° d'échantillon | Laboratoire | Famille d'analyses | Reçu le | Enregistré le | Validé le | Rapport mis à disposition le | Délai calculé par le laboratoire |
|---|---|---|---|---|---|---|---|
| 28-A-01245 | A | microbiologie | vendredi 7 janvier, 16 h | lundi 10 janvier | mercredi 12 janvier | mercredi 12 janvier | 2 jours ouvrés |
| 28-A-01245 | A | microbiologie (réanalyse) | vendredi 7 janvier, 16 h | lundi 10 janvier | vendredi 14 janvier | vendredi 14 janvier | 4 jours ouvrés |
| 28-C-00877 | C | allergènes | jeudi 6 janvier | jeudi 6 janvier | lundi 10 janvier | lundi 10 janvier | 2 jours ouvrés |
| 28-F-00310 | F | contaminants | mardi 4 janvier | mardi 4 janvier | lundi 10 janvier | mardi 11 janvier | 7 jours calendaires |
| 28-F-00311 | F | eaux | — | mercredi 5 janvier | jeudi 6 janvier | jeudi 6 janvier | non calculé |
| 28-I-00052 | I | sols | lundi 3 janvier | mardi 4 janvier | lundi 17 janvier | mardi 18 janvier | 11 jours ouvrés |

**D. Le tableau de bord graphique actuel (diffusé chaque mois au comité de direction et aux directeurs de laboratoire)**

1. **« Échantillons par famille d'analyses »** : un camembert à douze parts, de 31 % à 1 % ; sept parts font moins de 3 % chacune et leurs couleurs sont voisines.
2. **« Délai moyen par groupe de laboratoires, janvier 2028 »** : deux barres, 3,1 jours pour les laboratoires historiques et 3,4 jours pour les laboratoires rachetés ; l'axe des ordonnées commence à 3,0 jours, si bien que la barre des laboratoires rachetés paraît quatre fois plus haute que l'autre.
3. **« Délai moyen de rendu »** : un seul chiffre pour les neuf laboratoires, 3,2 jours en 2027, affiché en vert à côté de l'objectif « moins de 5 jours ».
4. **« Évolution mensuelle des délais en 2027 »** : neuf courbes de couleurs différentes, sans légende ni unité.

**E. Ce que l'on sait par ailleurs**

- Le délai promis au client dépend de l'analyse : de 2 à 3 jours ouvrés pour la plupart des analyses de microbiologie et d'allergènes, de 5 à 10 jours ouvrés pour les contaminants et les sols.
- Un sondage de la DSI, sur les échantillons de janvier 2028 des laboratoires A et F dont toutes les dates sont renseignées, mesuré en jours calendaires de la réception à la mise à disposition du rapport : 70 % des rapports rendus en trois jours ou moins, 18 % entre quatre et sept jours, 12 % au-delà de sept jours. Ces derniers sont surtout des analyses de contaminants confiées à un autre laboratoire du groupe et des échantillons reçus le vendredi.
- Les réclamations des clients pour retard sont passées d'environ 300 en 2026 à environ 600 en 2027.
- **M. Didier CAMPERNOT, directeur des opérations des laboratoires** : « Le tableau dit que tout va bien : 3,2 jours pour un objectif de 5. Les clients, eux, se plaignent. Je veux savoir où et pourquoi nous sommes en retard. »
- **Les publics** : le comité de direction, chaque mois ; les neuf directeurs de laboratoire, chaque jour ; les clients, sur le portail, qui demandent « où en est mon échantillon ? ».

Aucun calcul statistique et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.3 – Les données d'analyse (note de M. Hervé LAMBRUSSEAU, délégué à la protection des données, et de Mme Solène VERDALIAC, directrice qualité, février 2028)

**A. Les données et leur conservation**

| Données | Où elles se trouvent | Conservation aujourd'hui | Durée exigée |
|---|---|---|---|
| Résultats validés et rapports d'essais | trois logiciels de gestion de laboratoire ; portail (PDF) | tout, depuis 2008 dans le logiciel des laboratoires historiques et depuis leur mise en service dans les deux autres | cinq ans au moins, pour l'accréditation, selon la direction qualité ; dix ans pour environ 300 clients dont le contrat le prévoit |
| Données brutes des instruments (courbes, spectres, images de boîtes de culture) | disques locaux des laboratoires | tout, sans limite, « au cas où » : environ 60 To | cinq ans au moins, avec le résultat auquel elles se rapportent |
| Informations sur les échantillons (client, site et date de prélèvement, nature, conditions de transport) | logiciels de gestion de laboratoire | aucune règle | la même durée que le résultat |
| Contacts des clients (nom, fonction, téléphone, adresse électronique) | logiciels de gestion de laboratoire, progiciels, portail | aucune règle : environ 9 000 contacts, dont une partie a quitté l'entreprise cliente | aucune durée fixée |
| Préleveurs (nom, téléphone, signature sur la fiche de prélèvement) | fiches de prélèvement numérisées, logiciels de gestion de laboratoire | aucune règle | aucune durée fixée |

**B. Constats**

- **Aucune règle d'archivage ni de suppression** : rien n'est jamais archivé ni supprimé ; les sauvegardes copient chaque semaine l'ensemble des données, anciennes comprises.
- **Aucun propriétaire** : chaque laboratoire gère ses données comme il l'entend. Quand un client demande ses résultats de 2018, ou quand l'équipe de microbiologie veut réutiliser les images des boîtes de culture, personne ne sait qui peut l'autoriser.
- **Des définitions différentes** : la « date du résultat » est la date de l'analyse dans les laboratoires historiques et la date de validation dans les laboratoires rachetés ; un résultat inférieur au seuil de quantification est écrit « < LQ », « 0 » ou « non détecté » selon les laboratoires.
- **Les données personnelles** se limitent aux contacts des clients, aux préleveurs et aux salariés (identifiant du technicien qui a réalisé l'analyse ou validé le résultat). Les laboratoires n'effectuent aucune analyse médicale : aucune donnée de santé n'est traitée.

Aucune analyse juridique et aucune exigence d'accréditation ne sont à analyser.

### ANNEXE 2.4 – Le tableau de bord du SI et la charte du fonds (extrait de la charte d'ARDESCAL Partenaires et état du suivi, février 2028)

**A. Extrait de la charte d'investissement responsable d'ARDESCAL Partenaires (2025)**

« Chaque semestre, les sociétés du portefeuille présentent à leur comité stratégique des indicateurs environnementaux, sociaux et de gouvernance, chacun avec sa valeur, sa cible et sa tendance. Pour le numérique, nous attendons au moins : la consommation d'énergie et la durée d'usage des équipements ; la cybersécurité (sensibilisation des salariés, incidents) ; l'accessibilité des services numériques offerts aux clients ; la gouvernance éthique des usages de l'intelligence artificielle (inventaire des usages, validation par une instance désignée). »

Le premier tableau est attendu au comité stratégique de juillet 2028.

**B. Ce que la DSI suit aujourd'hui**

| Ce qui est suivi | Comment |
|---|---|
| Dépenses du système d'information | une fois par an, à la clôture de l'exercice, par nature (personnel, licences, matériel, prestations) : environ 5,5 M€ en 2027, soit environ 6 % du chiffre d'affaires et environ 4 € par échantillon traité |
| Demandes d'assistance | nombre de tickets reçus chaque mois : environ 14 000 en 2027 |

Ce qui n'est pas suivi :
- **la disponibilité des trois logiciels de gestion de laboratoire** : en 2027, le logiciel des laboratoires historiques s'est arrêté trois fois pendant les heures d'ouverture des laboratoires, dont neuf heures un lundi de mars ; les échantillons ont alors été enregistrés sur papier ;
- **le délai de mise à disposition des rapports** : dans les laboratoires historiques, les rapports validés sont publiés sur le portail par un transfert toutes les heures, de 7 h à 18 h ; selon un sondage de janvier 2028, 75 % des rapports y sont disponibles dans l'heure qui suit leur validation, et ceux validés après 18 h n'y apparaissent que le lendemain matin ;
- **les risques** : les incidents de sécurité ne sont pas recensés ; 30 % des salariés, tous au siège, ont suivi une sensibilisation à la cybersécurité depuis 2025 ;
- **l'environnement** : la salle informatique du siège consomme environ 400 MWh par an (compteur dédié) ; les postes de travail sont remplacés tous les quatre ans ; ni la consommation des postes ni celle des instruments ne sont mesurées ;
- **l'accessibilité** : le portail clients n'a jamais été évalué ; deux clients ont signalé qu'un de leurs salariés malvoyants ne pouvait pas l'utiliser ;
- **l'intelligence artificielle** : aucun inventaire de ses usages n'existe ; plusieurs services en utilisent sans que personne les ait validés.

**C. La demande de Mme Hélène VARGNOLLE, présidente**

« Je veux un seul tableau de bord du système d'information, que je présenterai chaque mois au comité de direction et chaque semestre au comité stratégique, où siège le fonds : ce que le système d'information apporte aux laboratoires et aux clients, ce qu'il coûte, les risques qu'il nous fait courir, et ce que le fonds attend de nous. Une page, douze indicateurs au plus. »

Aucune analyse d'écarts, aucun coût complet et aucun calcul exigeant une calculatrice ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des préleveurs et des salariés sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : la gouvernance des données y est au centre de onze domaines (dont l'architecture, l'intégration et l'interopérabilité, les données de référence, les métadonnées, la qualité) ; il décrit les rôles de propriétaire et d'intendant des données |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Tableau de bord du SI | tableau de bord prospectif appliqué aux systèmes d'information (*IT Balanced Scorecard*), Van Grembergen, 2001 | modèle théorique qui transpose le tableau de bord prospectif au système d'information selon quatre perspectives : la contribution à l'entreprise, l'orientation vers les utilisateurs, l'excellence opérationnelle et l'orientation vers le futur |

### Travail à faire

Le plan « VELMORANE 2031 » veut rendre les résultats plus vite et sous une forme directement exploitable par les clients, et répondre aux attentes environnementales, sociales et de gouvernance du fonds. Or l'entrepôt de données ignore les laboratoires rachetés et ne suit plus, les clients ressaisissent leurs résultats, les délais de rendu sont mesurés de trois façons et mal représentés, les données d'analyse n'ont ni règle de conservation ni propriétaire, et la DSI ne suit que son budget et ses tickets. Mme VARGNOLLE vous demande d'organiser, d'analyser et de gouverner les données et de piloter la performance du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture des données et l'interopérabilité des résultats (4 points)**

a) Après avoir défini l'entrepôt de données, appréciez, à partir de l'annexe 2.1, l'entrepôt actuel au regard des trois nouveaux besoins, puis proposez l'évolution de l'architecture orientée données de VELMORANE Analyses, en justifiant chacune de ses composantes, et présentez-en deux limites. Aucun modèle de données, aucune requête et aucun choix de produit ne sont attendus.

b) Après avoir précisé ce qu'est l'interopérabilité, proposez l'organisation des échanges de résultats, d'une part avec les clients, d'autre part avec les instruments, en vous appuyant sur les standards d'interopérabilité (API, formats ouverts et normalisés) et sans omettre leur dimension organisationnelle. Aucun détail technique des échanges n'est attendu.

**2.2 – Les délais de rendu des résultats (4 points)**

a) Décrivez, à partir de l'annexe 2.2, la chaîne de traitement des données des délais de rendu, de la collecte à la restitution, en indiquant comment chacun des trois défauts relevés (définitions différentes, horodatages manquants, doublons) est traité.

b) Critiquez les quatre graphiques du tableau de bord actuel, puis proposez, pour chacun des trois publics (comité de direction, directeurs de laboratoire, clients), une représentation visuelle adaptée et le diagnostic qu'elle permet de formuler. Aucun calcul statistique n'est attendu.

**2.3 – Le cycle de vie et la gouvernance des données d'analyse (2 points)**

Après avoir rappelé les étapes du cycle de vie des données, proposez, à partir des annexes 2.3 et 2.5, les règles du cycle de vie des résultats d'analyse et des données brutes des instruments, de leur création à leur suppression, puis la répartition des rôles de la gouvernance de l'information (propriétaires, intendants des données, comité) en vous appuyant sur le DAMA-DMBOK. Aucune analyse juridique n'est attendue.

**2.4 – Le tableau de bord du système d'information (4 points)**

Après avoir défini le tableau de bord du système d'information, appréciez, à partir de l'annexe 2.4, le suivi actuel de la DSI, puis proposez, en vous appuyant sur l'annexe 2.5, la structure du tableau de bord destiné au comité de direction et au comité stratégique, qui équilibre performance, risques et coûts et intègre les dimensions environnementale, sociale et de gouvernance attendues par le fonds. Définissez enfin quatre indicateurs, dont au moins deux indicateurs environnementaux, sociaux ou de gouvernance, chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.
