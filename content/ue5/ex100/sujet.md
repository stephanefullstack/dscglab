# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 100

**DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 1.2 – « ALTEVANE 2032 » et le système d'information (extraits du plan, note de M. Arnaud SEVRANDIER, directeur général, et notes de veille, octobre 2028)

**A. Extraits du plan « ALTEVANE 2032 » (juin 2028)**

« À Combrelaz, la saison de ski raccourcit et devient incertaine. Nous voulons faire de nos deux stations des destinations de quatre saisons : ouvrir davantage d'activités au printemps, l'été et l'automne, et les vendre aussi facilement qu'un forfait de ski. Nos clients ne veulent plus acheter séparément leur forfait, leur cours de ski, la location de leur matériel et leur activité d'été : ils attendent un seul achat, en ligne, avec nos partenaires. Nous devons aussi ouvrir les pistes au plus juste et produire moins de neige de culture, pour ménager l'eau et l'énergie. »

**B. Note du directeur général**

- **Des priorités fixées au fil de l'eau** : ALTEVANE Montagne n'a pas de stratégie du système d'information écrite. En 2027-2028, la DSI a traité environ 40 demandes d'évolution, dans l'ordre de leur arrivée, en s'interrompant à chaque panne ; les trois quarts portaient sur l'hiver. Le comité de direction n'en a examiné aucune.
- **Une billetterie pensée pour le seul ski** : le logiciel de 2014 ne connaît que des forfaits de ski. Il ne sait vendre ni une montée à pied en télécabine, ni une descente en VTT, ni une descente en luge sur rail. Les activités d'été sont vendues aux guichets de Combrelaz et par téléphone ; aucune ne peut être achetée en ligne.
- **Des partenaires reliés par des fichiers** : les écoles de ski, les loueurs de matériel et l'office de tourisme intercommunal échangent avec nous des tableurs par courriel, chaque semaine en saison. Aucune offre combinant un forfait, un cours et une location ne peut être achetée en un seul paiement.
- **Des pistes ouvertes sur des relevés faits à la main** : chaque matin, les pisteurs mesurent la hauteur de neige à la perche en une soixantaine de points et la notent sur papier ; l'ouverture des pistes, le damage et la production de neige sont décidés à partir de ces relevés.
- **Ma demande** : « Je veux un système d'information qui serve les quatre saisons, pas seulement l'hiver. Dites-moi où aller, et ce que les nouvelles technologies peuvent vraiment nous apporter. »

**C. Notes de veille de la DSI (septembre 2028)**

Les montants et les résultats annoncés (colonne « Ce qu'en disent les exploitants équipés ») sont présentés par les offreurs ou par d'autres exploitants ; ils sont fictifs, arrondis et non vérifiés par ALTEVANE Montagne. Les autres données concernent ALTEVANE Montagne.

| Technologie repérée | Principe | Ce qu'en disent les exploitants équipés | Points d'attention relevés |
|---|---|---|---|
| **Mesure de la hauteur de neige par les engins de damage** | les 22 engins de damage sont équipés d'un positionnement par satellite et d'une carte numérique du terrain sans neige : à chaque passage, la hauteur de neige est calculée et cartographiée en continu | environ 10 % de neige de culture produite en moins ; damage mieux réparti ; ouverture des pistes décidée sur une carte à jour | relevé préalable du terrain à faire l'été ; précision à contrôler par des mesures sur le terrain ; conducteurs à former ; données stockées par le fournisseur de l'équipement |
| **Forfait dématérialisé dans le téléphone** | le forfait acheté dans l'application est chargé dans le téléphone et lu sans contact par les bornes | file d'attente aux caisses réduite ; achat possible jusqu'à la dernière minute ; moins de cartes à puce fabriquées | 250 des 420 bornes ne savent pas lire un téléphone ; batteries sensibles au froid ; clients sans téléphone compatible ; dépendance aux systèmes des fabricants de téléphones |
| **Assistant conversationnel d'IA générative** | sur le site et dans l'application, un assistant répond dans plusieurs langues, jour et nuit, aux questions des visiteurs (ouvertures, tarifs, activités, accès) ; environ un tiers des skieurs d'Altevane 1800 viennent de l'étranger | environ 40 % des questions écrites traitées sans intervention humaine | réponses plausibles mais parfois fausses (une piste annoncée ouverte alors qu'elle est fermée) ; information des visiteurs sur le fait qu'ils échangent avec une IA ; questions contenant des données personnelles |
| **Jumeau numérique du domaine** | réplique numérique en trois dimensions des deux domaines, alimentée par les données des remontées, de l'enneigement, des passages et de la météo, pour simuler des décisions avant de les prendre | outil de décision et de présentation aux élus ; quelques grands domaines en font l'essai | coût annoncé d'environ 2 M€ sur trois ans, soit plus de la moitié des dépenses annuelles du système d'information ; suppose des données fiables et reliées, qui n'existent pas encore |

### ANNEXE 1.3 – Qui fait l'informatique ? (organigramme simplifié, constats et témoignages, octobre 2028)

**A. Organigramme simplifié**

| Équipe | Effectif | Rattachement | Lieu | Missions |
|---|---|---|---|---|
| Direction des systèmes d'information | 11 | directeur général | siège, à Combrelaz | direction (1) ; exploitation et assistance aux utilisateurs (5, dont M. Hervé CALMONDIN, responsable) ; applications : billetterie, progiciel de gestion intégré, site et application avec l'agence web (3) ; projets (2) |
| Techniciens automaticiens | 9 | direction de l'exploitation (M. Thierry CASTELVOIX) | 6 à Altevane 1800, 3 à Combrelaz | automatismes des remontées et de la production de neige ; ils gèrent eux-mêmes les postes de supervision et les accès à distance des constructeurs et de l'intégrateur des enneigeurs |
| « Correspondants » informels | 4 | aucun | un caissier et un chef de secteur des pistes dans chaque station | dépannage des caisses, des bornes et des postes de leurs collègues, quand ils en ont le temps |

**B. Constats de la DSI**

- La DSI travaille du lundi au vendredi, de 8 h à 18 h ; elle n'a **pas d'astreinte le week-end**. Altevane 1800 est à 40 minutes de route du siège.
- De décembre à avril, les demandes d'assistance sont environ **trois fois plus nombreuses** qu'en intersaison (environ 900 par mois contre 300). Plus de la moitié des incidents des caisses et des bornes surviennent le **samedi matin**, jour d'arrivée et de départ des vacanciers ; ils sont traités **par téléphone** par M. CALMONDIN, depuis son domicile, sans que cette disponibilité soit organisée.
- La DSI apprend qu'un poste de supervision a été remplacé ou qu'un accès a été ouvert à un constructeur lorsqu'un incident survient ; aucun inventaire commun n'existe.
- Trois options sont en discussion au comité de direction :
  - **option 1** : rattacher à la DSI toute l'informatique, y compris les 9 automaticiens ;
  - **option 2** : garder deux fonctions séparées, la DSI pour l'informatique de gestion et les automaticiens à l'exploitation pour l'informatique industrielle, coordonnées par une réunion mensuelle ;
  - **option 3** : une organisation hybride, avec une DSI qui fixe les règles communes, l'architecture et la sécurité pour toute l'informatique, des automaticiens qui restent à l'exploitation, et un pôle de proximité dans chaque station pendant l'hiver.

**C. Témoignages**

- **M. Thierry CASTELVOIX, directeur de l'exploitation** : « Les automaticiens doivent rester au plus près des remontées. Une supervision qui s'arrête une nuit de novembre, c'est une piste qui n'ouvre pas le samedi. »
- **M. Kévin SORBELLAZ, chef d'équipe des automaticiens** : « Nous ne sommes pas des informaticiens de bureau. Mais quand il faut changer un poste de supervision, nous nous débrouillons seuls. »
- **M. Hervé CALMONDIN, responsable de l'exploitation et de l'assistance à la DSI** : « Le samedi à 8 h, avec trente skieurs devant une caisse en panne à Altevane 1800, le téléphone ne suffit pas. »
- **Une caissière de Combrelaz, correspondante informelle** : « Je dépanne mes collègues, mais ce n'est écrit nulle part et personne ne m'a formée. »

Aucun chiffre de masse salariale n'est fourni ; la gestion des compétences et le droit du travail ne sont pas à traiter.

### ANNEXE 1.4 – La billetterie en mode SaaS (proposition de GLACERNE Solutions et note de M. Julien FARGESOL, responsable de la billetterie, octobre 2028)

**A. Extraits de la proposition de GLACERNE Solutions, éditeur du logiciel de billetterie**

- **Fin de la version installée** : la version installée au siège ne sera plus maintenue après le 30 septembre 2030 ; l'éditeur ne publiera plus de correctif.
- **L'offre** : « GLACERNE en ligne », la même billetterie et le même contrôle d'accès fournis en mode SaaS, accessibles par un navigateur depuis les caisses, la DSI et les services. Elle ajoute un module « multi-activités » qui vend les activités d'été et les prestations des partenaires.
- **Le prix** : un abonnement de 0,20 € par journée-skieur vendue, soit environ 220 000 € par an au niveau d'activité de 2027-2028, plus un forfait annuel pour le module « multi-activités » ; contrat de cinq ans.
- **Les données** : les données des clients (comptes en ligne, achats, photos des forfaits saison) et des passages aux bornes (date, heure, remontée) sont hébergées dans les centres de données de l'éditeur, dans l'Union européenne. En fin de contrat, « les données sont restituées sur demande, dans un format à préciser ».
- **Les bornes** : les 420 bornes sont conservées et reliées au service en ligne par le réseau des stations ; en cas de coupure, chaque borne continue de lire les forfaits déjà vendus pendant 12 heures.
- **Les évolutions** : deux mises à jour par an, imposées à tous les clients, en juin et en décembre, y compris en pleine saison.
- **Le paramétrage** : les tarifs et les produits sont paramétrés directement par le service commercial dans le service en ligne ; la DSI n'exploite plus de serveurs de billetterie.

**B. Note du responsable de la billetterie**

- « La mise à jour de décembre tombera pendant les vacances de Noël, notre période la plus chargée. »
- « Le service commercial paramétrera lui-même les tarifs : qui vérifiera qu'une erreur de prix ne part pas en ligne un vendredi soir ? »
- « Les caissiers sont des saisonniers, recrutés en décembre : ils devront apprendre un nouvel écran chaque hiver. »
- « Nos 300 000 comptes clients seront chez l'éditeur : que deviennent-ils si nous partons ? »
- « La directrice administrative et financière rappelle que le logiciel et les serveurs acquis en 2014 sont déjà largement amortis ; elle demande ce que l'abonnement change pour nos comptes. »

Aucun calcul, aucune écriture et aucune procédure de choix d'un prestataire ne sont attendus.

### ANNEXE 1.5 – Le renouvellement du contrat d'infogérance du progiciel (extraits du projet de contrat de BRUMANDE Informatique et note de Mme Claire DESPRAMONT, directrice administrative et financière, octobre 2028)

**A. Extraits du projet de contrat de renouvellement (2029-2034)**

BRUMANDE Informatique, entreprise de services du numérique, héberge et maintient le progiciel de gestion intégré d'ALTEVANE Montagne depuis 2019. Le contrat en cours prend fin le 30 juin 2029. Redevance prévue : 15 000 € par mois.

- **Article 4 – Disponibilité** : « Le prestataire s'efforce d'assurer une disponibilité du progiciel de 98 % par mois, mesurée par ses soins. » Une disponibilité de 98 % admet environ 14 heures d'interruption sur un mois.
- **Article 9 – Responsabilité** : « La responsabilité du prestataire, toutes causes confondues, est limitée au montant d'un mois de redevance. »
- **Article 11 – Confidentialité** : « Le prestataire et ses salariés sont tenus à la confidentialité des informations du client. Le prestataire peut confier tout ou partie des prestations à des sous-traitants de son choix. »
- **Article 12 – Hébergement** : « Les données sont hébergées dans l'Union européenne ou chez tout partenaire du prestataire. »
- Aucun article ne traite des violations de données personnelles ni de l'aide du prestataire en ce cas.

**B. Note de la directrice administrative et financière**

- L'hiver, le progiciel produit chaque mois la paie de **près de 1 000 personnes** (permanents et saisonniers) : salaires, coordonnées bancaires, numéros de sécurité sociale. La paie est préparée pendant les trois jours ouvrés qui précèdent son versement, le dernier jour ouvré du mois.
- **Janvier 2028** : le progiciel a été interrompu 12 heures la veille de la préparation de la paie, puis très lent pendant deux jours ; la paie des saisonniers a été versée avec **trois jours de retard**. BRUMANDE Informatique a mesuré une disponibilité de 98,4 % sur le mois, conforme au contrat : aucune compensation n'a été due. Le coût de l'incident pour ALTEVANE Montagne (frais bancaires remboursés aux saisonniers, heures supplémentaires du service de la paie) a dépassé un mois de redevance.
- « Je ne veux pas revivre janvier 2028. Mais je ne sais pas quoi demander. »

Aucune analyse juridique approfondie, aucune négociation à conduire et aucune procédure de choix d'un prestataire ne sont attendues.

### ANNEXE 1.6 – Une application « quatre saisons » (compte rendu de l'atelier du 10 octobre 2028 avec les services et l'agence LUMESCAR)

**Participants** : M. Damien ROCHEBRAZ, directeur commercial et marketing ; Mme Laure PEYRASSOL, responsable des activités d'été ; M. Julien FARGESOL, responsable de la billetterie ; un représentant de l'office de tourisme intercommunal ; deux représentants des écoles de ski partenaires ; l'agence LUMESCAR, qui maintient le site et l'application actuels ; la DSI.

**Le constat** : l'application actuelle, mise en service en 2019, permet d'acheter un forfait de ski et de consulter la météo. Elle ne fonctionne pas l'été. Les clients se plaignent de ne pas pouvoir recharger leur forfait sans passer en caisse et de ne pas savoir quelles remontées sont ouvertes.

**Les besoins exprimés**

| Service | Besoin |
|---|---|
| Commercial et marketing | acheter et recharger un forfait ; acheter en un seul paiement un forfait, un cours et une location ; offres valables toute l'année |
| Activités d'été | réserver un créneau de VTT de descente, de luge sur rail ou de télécabine piétonne, avec un nombre de places limité par créneau |
| Écoles de ski partenaires | réserver leurs cours depuis l'application ; elles gèrent leurs plannings dans leurs propres logiciels |
| Office de tourisme | afficher les événements et les informations pratiques des vallées |
| Billetterie | liens avec le logiciel de billetterie et de contrôle d'accès, et avec le site de vente |
| Tous | ouverture des remontées et des pistes en temps réel ; au moins quatre langues (français, anglais, allemand, néerlandais) ; accessibilité aux personnes handicapées, en particulier malvoyantes ; paiement en ligne sécurisé |

**Les contraintes**

- Au-dessus de 2 000 mètres, le réseau mobile est faible ou absent sur une partie du domaine d'Altevane 1800.
- La pointe d'activité est le samedi matin de février, entre 7 h et 10 h.
- Mise en service visée en juin 2030, pour l'été 2030.
- Le budget n'est pas encore chiffré.

Aucun choix de méthode de projet, aucun planning et aucun chiffrage du projet ne sont attendus.

### ANNEXE 1.7 – Le wiki technique (note de M. Gilles TERMAVOZ, chef des pistes d'Altevane 1800, et extrait de l'outil, octobre 2028)

**A. Note du chef des pistes**

- Le wiki a été créé en 2025 par un automaticien, parti depuis en 2027, pour partager les procédures techniques des pistes et des remontées. Toute personne qui a un compte peut créer ou modifier une page ; aucune page n'a de responsable et personne ne valide les modifications.
- Les **saisonniers** des pistes et des remontées n'ont pas de compte et ne le consultent pas : ils travaillent avec des procédures imprimées affichées dans les cabanes, dont personne ne sait si elles sont à jour.
- Les savoirs des **anciens** (conducteurs d'engins de damage, nivoculteurs, pisteurs) se transmettent oralement, pendant le travail. Trois des plus expérimentés partiront à la retraite d'ici 2031.
- En janvier 2028, un conducteur saisonnier a réglé son engin de damage selon une fiche imprimée de 2025, devenue fausse après le changement de matériel de 2026.
- Sur les 120 comptes ouverts, 15 ont modifié au moins une page en 2027-2028.

**B. Extrait de l'outil (au 30 septembre 2028)**

| Rubrique | Pages | Pages jamais modifiées depuis leur création | Dernière modification de la rubrique |
|---|---|---|---|
| Procédures de damage | 120 | 80 | mars 2028 |
| Déclenchement préventif des avalanches | 60 | 30 | février 2027 |
| Évacuation d'un télésiège | 90 | 50 | décembre 2026 |
| Réglages des enneigeurs | 100 | 70 | novembre 2027 |
| Divers | 30 | 10 | août 2028 |
| **Total** | **400** | **240, soit 60 %** | |

La gestion des compétences n'est pas à traiter et aucun choix d'outil n'est attendu.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Stratégie du système d'information | notion de cours | ensemble d'orientations, déduites de la stratégie de l'organisation, qui fixent ce que le système d'information doit permettre, ses priorités et ses moyens ; elle est alignée quand elle sert les objectifs métiers et intègre les opportunités des technologies émergentes, appréciées selon leurs apports, leurs limites et leurs conditions |
| Organisation de la fonction SI | notion de cours | modèle centralisé (une DSI unique décide et opère), décentralisé (chaque entité gère son informatique), fédéral (une DSI centrale fixe la gouvernance, l'architecture et le socle commun ; des relais locaux servent les besoins de proximité) |
| Mode SaaS | notion de cours | application complète fournie en service par un éditeur, sur abonnement ; l'éditeur l'exploite et la met à jour ; le client reste responsable de ses données, de ses accès, de son paramétrage et de ses usages ; la réversibilité est la capacité de reprendre ses données et ses services en fin de contrat |
| Contrat de services numériques | notions de cours (principes) | niveaux de service mesurables (SLA) avec mesure contrôlable et conséquences du non-respect ; responsabilité et plafond proportionnés au risque ; confidentialité ; encadrement des sous-traitants ; localisation des données ; ITIL, référentiel de gestion des services informatiques |
| Cahier des charges | notion de cours | document qui exprime le besoin (fonctionnel : ce que la solution doit faire) et les contraintes d'environnement (technique : performance, sécurité, interfaces, accessibilité, hébergement), avec des exigences priorisées et vérifiables |
| Gouvernance d'un dispositif de connaissances | notion de cours | rôles (sponsor, responsable, référents par domaine, contributeurs), règles de publication, de validation et de mise à jour, indicateurs de pilotage |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des clients, des skieurs et des salariés sont protégées ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement (instructions, sécurité, recours à d'autres prestataires, aide en cas de violation, sort des données en fin de contrat) ; une violation présentant un risque est notifiée à l'autorité de contrôle dans les 72 heures |

### Travail à faire

ALTEVANE Montagne veut devenir une destination de quatre saisons, mais son système d'information a été pensé pour l'hiver : ses priorités sont fixées au fil des demandes, son informatique est éclatée entre la DSI, les automaticiens et des correspondants informels, sa billetterie arrive en fin de vie, le contrat d'infogérance de la paie la protège mal, son application ne sert que le ski et ses savoirs techniques se perdent. M. SEVRANDIER vous demande d'orienter, d'organiser et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – Les orientations du système d'information et les technologies émergentes (3 points)**

Après avoir défini une stratégie du système d'information alignée sur les objectifs métiers, proposez, à partir de l'annexe 1.2, quatre orientations de la stratégie du système d'information d'ALTEVANE Montagne, chacune reliée à un objectif d'« ALTEVANE 2032 » et à un constat. Appréciez ensuite l'opportunité et les limites de deux des quatre technologies repérées par la veille, de votre choix, pour mettre en œuvre ces orientations. Aucune analyse stratégique générale du modèle de la station et aucun calcul ne sont attendus.

**1.2 – L'organisation de la fonction système d'information (2,5 points)**

Après avoir présenté les modèles d'organisation de la fonction système d'information, comparez, à partir de l'annexe 1.3, les trois options en discussion au regard des systèmes industriels, de la saisonnalité de l'activité et de l'existence de deux stations. Recommandez-en une, en précisant la place des automaticiens et celle des correspondants. Aucune gestion des compétences, aucune masse salariale ni aucun droit du travail ne sont à traiter.

**1.3 – Le passage de la billetterie en mode SaaS (2,5 points)**

Après avoir défini le mode SaaS, analysez, à partir de l'annexe 1.4, les impacts organisationnels, juridiques et comptables du passage de la billetterie et du contrôle d'accès à « GLACERNE en ligne » sur les métiers d'ALTEVANE Montagne. Les impacts juridiques et comptables sont attendus en principe, sans analyse des clauses, sans calcul et sans écriture.

**1.4 – Le projet de contrat d'infogérance du progiciel (1,5 point)**

Relevez, à partir de l'annexe 1.5, trois insuffisances du projet de contrat de BRUMANDE Informatique, une au regard de la responsabilité, une au regard des niveaux de service et une au regard de la confidentialité et de la protection des données personnelles, puis proposez pour chacune le principe de la clause à obtenir. Aucune analyse juridique approfondie ni aucune négociation ne sont attendues.

**1.5 – Le cahier des charges de l'application « quatre saisons » (1,5 point)**

Présentez, à partir de l'annexe 1.6, la structure du cahier des charges fonctionnel et technique de l'application « quatre saisons », puis rédigez deux exigences fonctionnelles et deux exigences techniques, chacune assortie de son critère de vérification. Aucun choix de méthode, aucun planning et aucun chiffrage du projet ne sont attendus.

**1.6 – La gouvernance du wiki technique (2 points)**

Proposez, à partir de l'annexe 1.7, la gouvernance du wiki technique : les rôles et les responsabilités (propriétaire, contributeurs, validation, animation), les règles de mise à jour et deux indicateurs de pilotage, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. La gestion des compétences n'est pas à traiter et aucun choix d'outil n'est attendu.
