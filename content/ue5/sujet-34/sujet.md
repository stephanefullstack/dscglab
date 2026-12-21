# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 34

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION | 13 points | 59 min |
| DOSSIER 2 | MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION | 13 points | 58 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |

Le sujet comporte 20 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation d'ALTEVANE Montagne et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | « ALTEVANE 2032 » et le système d'information (extraits du plan, note de M. Arnaud SEVRANDIER, directeur général, et notes de veille, octobre 2028) |
|  | Annexe 1.3 | Qui fait l'informatique ? (organigramme simplifié, constats et témoignages, octobre 2028) |
|  | Annexe 1.4 | La billetterie en mode SaaS (proposition de GLACERNE Solutions et note de M. Julien FARGESOL, responsable de la billetterie, octobre 2028) |
|  | Annexe 1.5 | Le renouvellement du contrat d'infogérance du progiciel (extraits du projet de contrat de BRUMANDE Informatique et note de Mme Claire DESPRAMONT, directrice administrative et financière, octobre 2028) |
|  | Annexe 1.6 | Une application « quatre saisons » (compte rendu de l'atelier du 10 octobre 2028 avec les services et l'agence LUMESCAR) |
|  | Annexe 1.7 | Le wiki technique (note de M. Gilles TERMAVOZ, chef des pistes d'Altevane 1800, et extrait de l'outil, octobre 2028) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | La production de neige de culture (note de Mme Nadine PRAVOZIN, cheffe nivocultrice, octobre 2028) |
|  | Annexe 2.2 | Prévoir l'affluence (note de M. Thierry CASTELVOIX, directeur de l'exploitation des remontées mécaniques et des pistes, et fréquentation de l'hiver 2027-2028, octobre 2028) |
|  | Annexe 2.3 | Les données des forfaits (note de M. Bruno SALVENTAZ, délégué à la protection des données, et demandes reçues, octobre 2028) |
|  | Annexe 2.4 | Le tableau de bord du SI (extrait du tableau de bord mensuel et note de M. Arnaud SEVRANDIER, directeur général, octobre 2028) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | L'audit flash de la gestion de la maintenance des remontées (note de Mme Agathe SOLVERDAN, auditrice interne, octobre 2028) |
|  | Annexe 3.2 | Des forfaits saison en jetons ? (proposition de TRAZÉLIS et note de M. Damien ROCHEBRAZ, directeur commercial et marketing, octobre 2028) |
|  | Annexe 3.3 | Les installations connectées (note de M. Kévin SORBELLAZ, chef d'équipe des automaticiens, projet de caméras et échelle d'évaluation des risques, octobre 2028) |
|  | Annexe 3.4 | Les recettes des forfaits (note de Mme Claire DESPRAMONT, directrice administrative et financière, octobre 2028) |
|  | Annexe 3.5 | L'incident du télésiège (chronologie, constats et extrait du compte rendu du comité de direction du lundi 6 mars 2028) |
|  | Annexe 3.6 | Héberger et afficher plus sobrement (note de Mme Inès MOURGEVAL, responsable RSE, inventaire et options d'hébergement, octobre 2028) |
|  | Annexe 3.7 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (13 points)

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

---

## DOSSIER 2 – MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET PILOTER LA PERFORMANCE DU SYSTÈME D'INFORMATION (13 points)

### ANNEXE 2.1 – La production de neige de culture (note de Mme Nadine PRAVOZIN, cheffe nivocultrice, octobre 2028)

**A. Ce que nous voulons suivre**

- **Les installations** : les deux domaines sont découpés en 14 secteurs d'enneigement (10 à Altevane 1800, 4 à Combrelaz). Cinq retenues d'altitude, d'une capacité totale de 1,2 million de m³ (trois à Altevane 1800 pour 900 000 m³, deux à Combrelaz pour 300 000 m³), alimentent en eau les 900 enneigeurs : 740 enneigeurs à perche et 160 à ventilateur, installés sur 70 des quelque 100 pistes. L'équipe compte 30 nivoculteurs : 10 permanents et 20 saisonniers.
- **L'hiver 2027-2028** : nous avons produit de la neige pendant 75 nuits et consommé environ 1,5 million de m³ d'eau ; les retenues, remplies à l'automne, sont réalimentées pendant l'hiver.
- **Aujourd'hui** : le logiciel de supervision fourni par l'intégrateur pilote les enneigeurs et enregistre leurs mises en route et leurs arrêts, mais il ne conserve que les trente derniers jours et ne connaît ni les pistes ni les retenues. Chaque matin, je recopie dans un tableur le volume d'eau consommé par secteur ; les nivoculteurs notent sur une feuille les secteurs dont ils ont eu la charge. Personne ne sait dire combien d'eau a reçu une piste sur un hiver, ni quelle retenue a été la plus sollicitée.
- **Le besoin** : une base de suivi de la production, alimentée chaque matin par le logiciel de supervision, qui conserve l'historique de chaque hiver. Elle doit nous dire, pour chaque nuit, chaque piste, chaque secteur et chaque retenue, l'eau consommée et le temps de fonctionnement des enneigeurs, pour produire mieux avec moins d'eau. Avant de choisir une application, je veux que l'équipe valide le modèle des données. Aucun détail technique des échanges avec le logiciel de supervision n'est à traiter.

**B. Les règles de gestion**

- **RG1** – Une retenue d'altitude est identifiée par un code ; on connaît son nom et sa capacité en mètres cubes. Une retenue alimente au moins un secteur, le plus souvent plusieurs.
- **RG2** – Un secteur d'enneigement est identifié par un code ; on connaît son nom et sa station (Altevane 1800 ou Combrelaz). Un secteur équipé d'enneigeurs est alimenté par une seule retenue ; les deux secteurs de haute altitude d'Altevane 1800, sans enneigeur, ne sont alimentés par aucune.
- **RG3** – Une piste est identifiée par un code ; on connaît son nom, son niveau de difficulté (verte, bleue, rouge ou noire) et sa longueur en mètres. Une piste est rattachée à un seul secteur ; un secteur compte au moins une piste.
- **RG4** – Un enneigeur est identifié par un numéro ; on connaît son type (à perche ou à ventilateur) et son année de mise en service. Il est installé sur une seule piste, dont il ne change jamais ; une piste peut n'en compter aucun.
- **RG5** – Un nivoculteur est identifié par un matricule ; on connaît son nom, son prénom et son statut (permanent ou saisonnier).
- **RG6** – Chaque soir, une « nuit de production » est ouverte pour chaque secteur à enneiger. Elle est identifiée par un numéro ; on connaît sa date (celle du soir où elle commence) et la température relevée au début de la nuit par la station météorologique du secteur. Une nuit de production concerne un seul secteur et elle est confiée à un seul nivoculteur. Un nivoculteur peut avoir la charge de deux secteurs la même nuit ; un nivoculteur qui vient d'être recruté n'a encore eu la charge d'aucune nuit. Un secteur peut n'avoir connu aucune nuit de production.
- **RG7** – Au cours d'une nuit de production, au moins un enneigeur fonctionne. Pour chaque enneigeur et chaque nuit de production où il fonctionne, on enregistre l'heure de mise en route, l'heure d'arrêt et le volume d'eau consommé en mètres cubes ; un enneigeur arrêté puis remis en route au cours de la même nuit fait l'objet d'un seul enregistrement (première mise en route, dernier arrêt, volume total). Un enneigeur neuf ou en panne peut n'avoir jamais fonctionné.

Les stations, les niveaux de difficulté, les types d'enneigeurs et les statuts des nivoculteurs ne sont pas à modéliser en entités. Les durées de fonctionnement et les volumes cumulés se déduisent des données enregistrées : ils ne sont pas à stocker.

### ANNEXE 2.2 – Prévoir l'affluence (note de M. Thierry CASTELVOIX, directeur de l'exploitation des remontées mécaniques et des pistes, et fréquentation de l'hiver 2027-2028, octobre 2028)

**A. Fréquentation journalière des deux stations pendant l'hiver 2027-2028, par type de journée**

| Période | Jour | Temps | Nombre de jours | Journées-skieur par jour (moyenne) | Journée la plus basse – la plus haute |
|---|---|---|---|---|---|
| Vacances scolaires (d'au moins une zone) | dimanche à vendredi | beau temps | 36 | 14 000 | 11 000 – 17 000 |
| Vacances scolaires | dimanche à vendredi | mauvais temps | 12 | 9 000 | 6 000 – 12 000 |
| Vacances scolaires | samedi | tous temps | 8 | 10 000 | 6 000 – 13 000 |
| Hors vacances | dimanche à vendredi | beau temps | 40 | 6 000 | 3 500 – 9 000 |
| Hors vacances | dimanche à vendredi | mauvais temps | 23 | 3 000 | 1 500 – 5 000 |
| Hors vacances | samedi | tous temps | 11 | 9 000 | 3 000 – 15 000 |
| **Ensemble de l'hiver** | | | **130** | **environ 8 500** | **1 500 – 17 000** |

Total : 1,1 million de journées-skieur ; les 56 jours de vacances scolaires en ont réuni 63 %. Une journée-skieur correspond à un forfait passé au moins une fois aux bornes dans la journée. Beau temps : ensoleillé ou peu nuageux ; mauvais temps : chute de neige, pluie, vent fort ou brouillard.

**B. Note du directeur de l'exploitation**

- **Les samedis** : d'un samedi à l'autre, la fréquentation varie de 3 000 à 15 000 journées-skieur. Hors vacances, un samedi de beau temps qui suit une chute de neige attire les skieurs de la région, qui viennent pour la journée ; un samedi de vacances est un jour de départs et d'arrivées des vacanciers.
- **La neige fraîche** : hors vacances, une journée de beau temps qui suit une chute de neige récente attire en moyenne deux fois plus de skieurs qu'une autre journée de beau temps.
- **Deux journées de l'hiver dernier** : un samedi de janvier 2028, après 40 cm de neige fraîche, 15 000 skieurs sont venus alors que nous en attendions 6 000 : les caisses ont été débordées et trois des quatre restaurants d'altitude que nous exploitons n'avaient plus de repas à 13 h. Un samedi de mars, 3 000 skieurs seulement sont venus, sous la pluie, alors que toutes les remontées étaient ouvertes et que les saisonniers avaient été appelés comme pour un grand samedi.
- **Ce qui dépend de l'affluence** : le planning des saisonniers aux caisses et aux remontées, fixé le jeudi pour la semaine suivante ; les remontées à ouvrir chaque jour et leurs horaires ; les secteurs où produire de la neige avant un week-end ; les commandes des restaurants d'altitude, passées le mercredi pour le week-end.
- **Aujourd'hui** : je fais la prévision au jugé, le jeudi, avec les responsables des deux stations, à partir de mon tableur et de mon expérience. Mon tableur reprend la fréquentation de chaque jour depuis 2014, saisie à la main à partir d'un état imprimé de la billetterie. Le service commercial suit les ventes en ligne dans son propre tableur ; il compte des forfaits vendus, et moi des journées-skieur : nos chiffres ne concordent jamais.
- **Mon souhait** : « Je ne demande pas une boule de cristal. Je veux savoir le jeudi, avec une marge, combien nous aurons de skieurs le week-end et la semaine suivante, et pouvoir le revoir chaque jour. »

**C. Les données disponibles**

| Donnée | Où elle se trouve | Depuis | Remarque |
|---|---|---|---|
| Passages aux bornes (forfait, borne, date et heure) | logiciel de billetterie et de contrôle d'accès | 2014 | environ 15 millions de passages par hiver |
| Ventes en ligne (date d'achat, premier jour et durée du forfait) | site de vente en ligne et application | 2016 | 45 % des forfaits ; les forfaits vendus aux caisses le sont presque tous le jour même |
| Prévisions météorologiques à cinq jours | abonnement à un service de prévisions | 2022 | les prévisions passées n'ont pas été conservées ; le temps observé est noté chaque jour par les pisteurs |
| Hauteur de neige et chutes de neige | relevés quotidiens des pisteurs, tableur de l'exploitation | 2014 | — |
| Taux de remplissage des hébergements des deux stations | office de tourisme intercommunal, chaque lundi par courriel | 2020 | prévision pour les deux semaines suivantes |
| Calendrier des vacances scolaires | calendrier publié | — | trois zones |

**D. Trois options d'outil décisionnel (première estimation de la DSI, sommes rondes)**

| | Option 1 : tableurs améliorés | Option 2 : module décisionnel de l'éditeur de billetterie | Option 3 : outil de visualisation en libre-service alimenté par un entrepôt de données |
|---|---|---|---|
| Principe | un modèle de tableur commun, partagé, alimenté chaque semaine par des extractions | module complémentaire du logiciel de billetterie de GLACERNE Solutions, avec des tableaux prédéfinis | un entrepôt de données réunit toutes les sources ; les services construisent eux-mêmes leurs tableaux de bord |
| Données couvertes | celles qui sont extraites ou saisies | ventes et passages de la billetterie seulement | toutes les sources du tableau C, et d'autres demain |
| Prévision | faite à la main | comparaison avec la même période de l'hiver précédent | fonctions de prévision de l'outil, mises en œuvre par un analyste de données |
| Délai de mise en place | 1 mois | 3 mois | 9 mois |
| Coût annuel estimé | 10 k€ | 40 k€ | 90 k€ |
| Compétences | tableur | paramétrage par l'éditeur | un analyste de données à recruter ou à former ; entrepôt administré par la DSI |

Aucun calcul statistique, aucun développement et aucun nom de logiciel ne sont attendus.

### ANNEXE 2.3 – Les données des forfaits (note de M. Bruno SALVENTAZ, délégué à la protection des données, et demandes reçues, octobre 2028)

**A. Note du délégué à la protection des données**

- **Les skieurs identifiés** : environ 180 000 skieurs sont identifiés chaque hiver, par leur compte sur le site ou l'application (nom, prénom, date de naissance, adresse postale, adresse électronique, téléphone) ou par un forfait nominatif. Environ un forfait nominatif sur quatre est celui d'un enfant, acheté par un parent.
- **Les forfaits saison** : les quelque 9 000 forfaits saison portent la photo de leur titulaire. Au contrôle, la photo s'affiche sur le terminal de l'agent, qui la compare à l'œil au visage du skieur ; aucune reconnaissance automatique n'est utilisée. Les photos sont conservées depuis 2015.
- **Les passages** : environ 15 millions de passages horodatés sont enregistrés chaque hiver (forfait, borne, date et heure). Pour un forfait nominatif, ils retracent les déplacements de son titulaire sur le domaine. Ils sont conservés depuis 2014 : aucune donnée n'a jamais été supprimée.
- **La qualité** : un skieur qui achète en ligne puis à une caisse a souvent deux comptes ; un contrôle de septembre 2028 estime à 15 % la part des comptes en double. Environ 10 % des adresses électroniques sont invalides.
- **L'organisation** : personne n'est responsable de ces données. Le responsable de la billetterie administre le logiciel ; le service commercial et la direction de l'exploitation reçoivent chaque semaine des extractions en tableur, par courriel ; une quarantaine de tableurs contenant des noms de skieurs circulent ainsi. Chacun corrige ce qu'il voit, dans son propre fichier.
- **La conformité** : le registre des traitements décrit la vente des forfaits, mais ni le contrôle des passages, ni les photos, ni les extractions. Aucune durée de conservation n'est fixée.
- **Ce qui ne figure pas dans ces données** : aucune donnée de santé ni aucune donnée biométrique n'est collectée.

**B. Trois demandes reçues en octobre 2028**

1. **L'office de tourisme intercommunal** demande, chaque semaine, la fréquentation de chaque station par jour et par pays ou région de résidence des skieurs, pour orienter sa promotion.
2. **Un groupe de résidences de tourisme**, présent dans les deux stations, demande la liste des skieurs qui ont acheté un forfait de six jours l'hiver dernier (nom, adresse électronique, dates du séjour), pour leur proposer ses hébergements ; il propose de rémunérer ce fichier.
3. **M. Damien ROCHEBRAZ, directeur commercial et marketing**, veut envoyer des offres ciblées selon l'historique des passages de chaque skieur : skieurs fidèles, skieurs qui ne viennent que par beau temps, familles, remontées préférées.

Aucune analyse juridique, aucune valorisation financière des données et aucun traitement comptable ne sont attendus.

### ANNEXE 2.4 – Le tableau de bord du SI (extrait du tableau de bord mensuel et note de M. Arnaud SEVRANDIER, directeur général, octobre 2028)

**A. Extrait du tableau de bord mensuel du système d'information (8 des 24 indicateurs)**

| Indicateur | Août 2028 | Septembre 2028 | Cible | Responsable |
|---|---|---|---|---|
| Disponibilité du système d'information (part des heures sans arrêt d'aucune application, sur douze mois glissants) | 99,6 % | 99,6 % | — | — |
| Demandes d'assistance reçues | 280 | 310 | — | — |
| Demandes d'assistance résolues | 265 | 290 | — | — |
| Postes de travail en service | 385 | 390 | — | — |
| Espace de stockage utilisé sur les serveurs du siège | 40 To | 41 To | — | — |
| Taux d'occupation des processeurs des serveurs du siège | 30 % | 32 % | — | — |
| Courriels reçus | 0,9 million | 1,0 million | — | — |
| Pages vues sur le site de vente en ligne | 0,4 million | 0,6 million | — | — |

Les seize autres indicateurs sont du même type (volumes et mesures techniques).

**B. Note du directeur général**

- **L'origine** : le tableau de bord a été créé en 2026 par l'ancien responsable informatique. Il compte 24 indicateurs mensuels, présentés de la même façon toute l'année ; aucun n'a de cible ni de responsable. Il n'a jamais été revu.
- **La diffusion** : il est envoyé par courriel le 10 de chaque mois aux 9 membres du comité de direction ; selon la messagerie, deux l'ouvrent. Il n'a jamais été examiné en comité. Sa production demande deux jours de travail par mois à l'équipe d'exploitation de la DSI.
- **La disponibilité** : 99,6 % sur douze mois, soit environ 35 heures pendant lesquelles au moins une application était arrêtée. Or 70 % du chiffre d'affaires se fait de décembre à mars. Parmi ces arrêts : la vente en ligne a été indisponible trois heures un samedi matin de février 2028, en pleines vacances, et la billetterie des caisses de Combrelaz six heures pendant les vacances de Noël.
- **Ce qui manque** : aucun indicateur sur les ventes en ligne (paiements refusés, achats abandonnés), sur les 420 bornes (environ 300 pannes l'hiver dernier, notées dans le cahier de l'exploitation) ni sur les incidents des samedis, jours où se vendent le plus de forfaits de six jours. Les dépenses du système d'information (environ 3,6 M€) ne sont connues qu'une fois par an, à la clôture de l'exercice.
- **Ma demande** : « Je veux savoir chaque lundi de la saison si le système d'information a tenu ses promesses aux skieurs le week-end, et que ce tableau soit revu, au lieu d'être empilé. »

Aucune analyse d'écarts, aucun coût complet et aucun calcul exigeant une calculatrice ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel des skieurs, des clients et des salariés sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Anonymisation | autorité de contrôle française, « L'anonymisation de données personnelles », 19 mai 2020 | des données anonymisées ne permettent plus, de façon irréversible, de reconnaître une personne ; des données pseudonymisées (un nom ou un numéro remplacés par un code) restent des données personnelles |
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |
| Tableau de bord du SI | tableau de bord prospectif appliqué aux systèmes d'information (*IT Balanced Scorecard*), Van Grembergen, 2001 | modèle théorique qui adapte le tableau de bord prospectif au système d'information, selon quatre perspectives : la contribution à l'entreprise, l'orientation vers les utilisateurs, l'excellence opérationnelle et l'orientation vers le futur |

### Travail à faire

Le plan « ALTEVANE 2032 » veut réduire l'eau consommée, vendre directement toute l'offre des stations et garantir la fiabilité du système d'information. Or la production de neige de culture n'est suivie que dans un tableur, l'affluence est prévue au jugé, les données des forfaits n'ont aucun responsable et le tableau de bord du système d'information n'est pas lu. M. SEVRANDIER vous demande de modéliser, d'analyser et de gouverner les données et de piloter la performance du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données de la production de neige de culture (4 points)**

Construisez, à partir des règles de gestion de l'annexe 2.1, le modèle conceptuel des données de la production de neige de culture, puis traduisez-le en modèle relationnel en énonçant les règles de passage utilisées. Indiquez enfin par quel chemin le modèle permet de connaître le volume d'eau consommé par chaque retenue au cours d'un hiver, et une règle de cohérence que le modèle ne garantit pas à lui seul. Aucune requête et aucun modèle physique ne sont attendus.

**2.2 – La prévision de l'affluence journalière (4,5 points)**

a) Après avoir distingué l'analyse descriptive de l'analyse prédictive, proposez, à partir de l'annexe 2.2, une démarche d'analyse prédictive de l'affluence journalière des deux stations : la variable à prévoir, quatre variables explicatives, les données mobilisées, les étapes et deux limites. Indiquez trois décisions qu'elle éclairerait.

b) Comparez les trois options d'outil décisionnel de l'annexe 2.2 selon quatre critères de votre choix, puis recommandez-en une.

Aucun calcul statistique, aucun développement et aucun nom de logiciel ne sont attendus.

**2.3 – La gouvernance des données des forfaits (2,5 points)**

Après avoir défini la gouvernance des données, proposez, à partir des annexes 2.3 et 2.5, les principes d'une gouvernance stratégique des données des forfaits : les rôles à attribuer, puis une mesure pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation (en indiquant la réponse à donner à chacune des trois demandes reçues) et le cycle de vie. Aucune analyse juridique n'est attendue.

**2.4 – La revue du tableau de bord du système d'information (2 points)**

Appréciez, à partir des annexes 2.4 et 2.5, le tableau de bord du système d'information en relevant trois insuffisances, puis proposez sa revue et son amélioration continue : trois améliorations, deux indicateurs définis chacun par sa formule, sa source, sa fréquence, sa cible et son axe, et un rythme de revue adapté à la saison. Aucune analyse d'écarts n'est attendue.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE DURABLE LE SYSTÈME D'INFORMATION (14 points)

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
