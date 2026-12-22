# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 116

**DOSSIER 2 – MODÉLISER, ANALYSER ET GOUVERNER LES DONNÉES ET REVOIR LE PILOTAGE (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 39, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. ROVANDIS est un groupe de location de matériel aux professionnels du bâtiment, des travaux publics, de l'industrie et de l'événementiel, fondé en 1978 et dont le siège est à Orvaucelle, une ville du nord de la France. La société mère est une société anonyme dont les actions sont cotées sur un marché réglementé depuis 2012 ; la famille fondatrice détient 38 % du capital. Le groupe a racheté en 2025 un loueur spécialisé dans les nacelles et les groupes électrogènes, puis en 2026 un loueur de bâtiments modulaires, qui sont devenus deux filiales. Il loue un parc de 150 000 matériels à 70 000 clients actifs depuis 290 agences en France. En 2027, il a réalisé un chiffre d'affaires consolidé de 760 M€ et employé en moyenne 4 100 collaborateurs. Dans le champ de la directive européenne sur la publication d'informations en matière de durabilité, il publie un état de durabilité conforme aux ESRS depuis l'exercice 2024. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « ROVANDIS 2031 », adopté par le conseil d'administration en décembre 2027, fixe quatre objectifs. Le premier est d'intégrer les deux filiales et d'offrir à chaque client un service unique, quel que soit le réseau. Le deuxième est d'augmenter le taux d'utilisation du parc et de développer la location connectée. Le troisième est de réduire l'empreinte environnementale du parc et de fiabiliser les données de durabilité. Le quatrième est de sécuriser les données et les systèmes. Le système d'information comprend trois logiciels de gestion de la location (un par réseau : réservations, contrats, facturation), un progiciel de gestion intégré pour la comptabilité et les achats, un outil de gestion de la relation client, une plateforme télématique en mode SaaS qui reçoit les données des boîtiers installés sur 55 % des matériels, un logiciel de gestion des ateliers de maintenance, un portail et une application pour les clients, un entrepôt de données et des tableurs pour le reporting de durabilité. La direction des systèmes d'information du groupe compte 65 personnes au siège ; 18 informaticiens restent rattachés aux deux filiales ; les dépenses du système d'information se sont élevées à environ 24 M€ en 2027.

Vous êtes consultant(e) senior dans un cabinet de conseil en management des systèmes d'information. Le président-directeur général de ROVANDIS est M. Frédéric LANCERVAL ; la directrice générale déléguée, Mme Sophie TARDAVEL, a confié à votre cabinet une mission d'appui au directeur des systèmes d'information du groupe, M. Yannick GALVERDIN. Elle vous demande trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; modéliser, analyser et gouverner les données et revoir le pilotage (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe ROVANDIS et chiffres clés

ROVANDIS est un groupe de location de matériel aux professionnels du bâtiment, des travaux publics, de l'industrie et de l'événementiel, fondé en 1978 ; son siège est à Orvaucelle, une ville du nord de la France. La société mère est une société anonyme dont les actions sont cotées sur un marché réglementé depuis 2012 ; la famille fondatrice détient 38 % du capital. Le groupe est dirigé par M. Frédéric LANCERVAL, président-directeur général, et par Mme Sophie TARDAVEL, directrice générale déléguée, entourés d'un comité exécutif. M. Yannick GALVERDIN est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les trois réseaux du groupe**

| Réseau | Activité | Entrée dans le groupe |
|---|---|---|
| ROVANDIS (réseau historique) | matériel généraliste : engins de terrassement, chariots, outillage | dès la fondation, en 1978 |
| SELMORAC Élévation | nacelles et groupes électrogènes | filiale rachetée en 2025 |
| MORLEVANT Modulaire | bâtiments modulaires | filiale rachetée en 2026 |

Les trois réseaux livrent les matériels sur les chantiers et les entretiennent dans des ateliers de maintenance.

**ROVANDIS en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Parc loué | 150 000 matériels, dont 55 % équipés d'un boîtier télématique |
| Clients actifs | 70 000 |
| Agences | 290, en France |
| Chiffre d'affaires consolidé | 760 M€ |
| Collaborateurs (effectif moyen) | 4 100 |
| Direction des systèmes d'information (DSI) du groupe | 65 personnes, au siège |
| Informaticiens rattachés aux deux filiales | 18 |
| Dépenses du système d'information | environ 24 M€ |

**Le système d'information en quelques lignes**

- trois logiciels de gestion de la location, un par réseau (réservations, contrats, facturation) ;
- un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ;
- un outil de gestion de la relation client ;
- une plateforme télématique en mode SaaS, fournie par TRAMELYS, qui reçoit les données des boîtiers installés sur les matériels (heures de fonctionnement, position, consommation, alertes) ;
- un logiciel de gestion des ateliers de maintenance ;
- un portail et une application pour les clients ;
- un entrepôt de données et des tableurs pour le reporting de durabilité.

**Le plan « ROVANDIS 2031 » (décembre 2027)**

1. Intégrer les deux filiales et offrir à chaque client un service unique, quel que soit le réseau.
2. Augmenter le taux d'utilisation du parc et développer la location connectée.
3. Réduire l'empreinte environnementale du parc et fiabiliser les données de durabilité.
4. Sécuriser les données et les systèmes.

**La durabilité**

Dans le champ de la directive européenne sur la publication d'informations en matière de durabilité, le groupe publie un état de durabilité conforme aux ESRS depuis l'exercice 2024.

### ANNEXE 2.1 – Les règles de gestion de la location (note de la DSI pour le futur logiciel commun de gestion de la location, février 2028)

**A. Pourquoi un modèle commun**

Aujourd'hui, chacun des trois logiciels de gestion de la location numérote à sa façon les agences, les clients, les matériels et les contrats : un même client ou un même matériel peut porter trois numéros différents. Avant tout choix de logiciel, la DSI veut faire valider par les trois réseaux un modèle des données de la location, commun au groupe, construit à partir des règles ci-dessous.

**B. Les règles de gestion**

- **RG1** – Une agence est identifiée par un code unique dans le groupe ; on connaît son nom, son réseau (ROVANDIS, SELMORAC Élévation ou MORLEVANT Modulaire) et sa commune.
- **RG2** – Un modèle de matériel est identifié par un code ; on connaît sa désignation, sa famille (par exemple engins de terrassement, nacelles, bâtiments modulaires), son constructeur et son prix de location de base par jour. Un modèle peut figurer au catalogue avant l'arrivée de son premier matériel.
- **RG3** – Un matériel est identifié par un numéro de parc unique dans le groupe ; on connaît son numéro de série, son année de mise en service et s'il est équipé d'un boîtier télématique (oui ou non). Un matériel appartient à un seul modèle. Il est rattaché à une seule agence, celle qui en a la charge à la date du jour ; une agence a la charge d'au moins un matériel. Lorsqu'un matériel change d'agence, seule la nouvelle agence de rattachement est conservée.
- **RG4** – Un client est identifié par un numéro unique dans le groupe ; on connaît sa raison sociale, son numéro SIREN, son adresse de facturation et son secteur (bâtiment, travaux publics, industrie ou événementiel). Un client dont le compte vient d'être ouvert n'a encore conclu aucun contrat.
- **RG5** – Un contrat de location est identifié par un numéro ; on connaît sa date et l'adresse du chantier. Un contrat est conclu par un seul client, auprès d'une seule agence ; une agence qui vient d'ouvrir peut n'avoir encore établi aucun contrat.
- **RG6** – Un contrat porte sur un ou plusieurs matériels. Pour chaque matériel loué dans un contrat, on enregistre la date de départ, la date de retour, les heures relevées au compteur au départ et au retour, et le prix de location convenu par jour, qui peut différer du prix de base du modèle. Un matériel figure au plus une fois dans un même contrat ; il peut figurer dans plusieurs contrats successifs, ou dans aucun s'il vient d'entrer dans le parc.

Les réseaux, les familles de matériels, les constructeurs et les secteurs des clients ne sont pas à modéliser en entités. Les durées de location, les heures de fonctionnement d'une location et les montants facturés se déduisent des données enregistrées : ils ne sont pas à stocker. Aucune requête, aucun modèle physique et aucune normalisation au-delà de la troisième forme normale ne sont attendus.

### ANNEXE 2.2 – Un client, trois fiches (note de M. Hugues TALBRIER, directeur commercial du groupe, février 2028)

**A. Un exemple : le groupe TRAVESSOL**

Le groupe TRAVESSOL, entreprise de bâtiment et de travaux publics présente dans toute la France, loue chaque mois environ 1 200 matériels dans les trois réseaux. Il a trois numéros de client, un par logiciel de gestion de la location, sous trois raisons sociales écrites différemment (« TRAVESSOL », « Groupe Travessol », « TRAVESSOL BTP ») et avec deux adresses de facturation. L'outil de gestion de la relation client lui attribue 14 contacts, dont 5 en double. Personne ne sait dire combien il a loué au groupe en 2027, ni quels matériels.

**B. Les constats**

- **Des clients en plusieurs exemplaires** : les 70 000 clients actifs correspondent à 79 000 fiches actives dans les trois logiciels de gestion de la location ; environ 7 000 clients, soit 10 %, louent dans au moins deux réseaux et ont une fiche dans chacun.
- **Une relation client peu fiable** : les commerciaux créent eux-mêmes les fiches dans l'outil de gestion de la relation client ; un contrôle de janvier 2028 y estime à 18 % la part des fiches en double. Les adresses et les contacts diffèrent souvent d'un logiciel à l'autre, et personne ne sait lequel est juste.
- **Un entrepôt de données incomplet** : l'entrepôt de données, créé en 2015, est alimenté chaque nuit par le seul logiciel du réseau historique ; les deux filiales envoient chaque mois des tableurs, repris à la main dans les rapports.
- **Des données télématiques inexploitées** : les 82 500 boîtiers envoient leur position et leurs relevés toutes les dix minutes, soit environ 12 millions de messages par jour (heures de fonctionnement, position, consommation, alertes). Ces données restent sur la plateforme de TRAMELYS, qui les conserve depuis 2022 ; seules les heures de fonctionnement sont reprises chaque nuit dans le logiciel du réseau historique. Personne ne les rapproche des contrats ni des interventions des ateliers.

**C. Les besoins**

- une vision unique de chaque client : une seule fiche de référence, partagée par les trois logiciels de gestion de la location, l'outil de gestion de la relation client et le portail ;
- des rapports par client sur les trois réseaux : chiffre d'affaires, matériels loués, agences utilisées ;
- l'exploitation des données télématiques pour suivre l'utilisation du parc et anticiper la maintenance.

**D. Trois idées entendues au comité exécutif de février 2028**

- « Branchons les deux filiales sur l'entrepôt de données et le sujet sera réglé. » (le directeur financier)
- « Versons toutes nos données, y compris celles des boîtiers, dans un lac de données ; nous verrons ensuite ce que nous en tirons. » (un consultant venu présenter son offre)
- « Il nous faut d'abord un référentiel unique des clients, sinon nous ne ferons que déplacer les doublons. » (M. Hugues TALBRIER)

Aucun nom de produit, aucun détail technique des échanges et aucun chiffrage du projet ne sont attendus.

### ANNEXE 2.3 – Le taux d'utilisation du parc (tableau du contrôle de gestion, graphique présenté au comité exécutif et déclaration de Mme Isabelle VARNESSON, directrice des opérations du groupe, février 2028)

**A. Le taux d'utilisation du parc de 2025 à 2027**

Taux d'utilisation = jours loués / jours disponibles × 100, calculé chaque année par le contrôle de gestion à partir des trois logiciels de gestion de la location et de la plateforme télématique (liste des matériels équipés). Les taux sont déjà calculés.

| Réseau | Famille de matériels | Matériels fin 2027 | Part équipée d'un boîtier | 2025 | 2026 | 2027 | 2027, matériels équipés | 2027, matériels non équipés |
|---|---|---|---|---|---|---|---|---|
| ROVANDIS (réseau historique) | Engins de terrassement | 30 000 | 90 % | 67 % | 68 % | 70 % | 70 % | 68 % |
| ROVANDIS (réseau historique) | Chariots et matériels de levage | 25 000 | 82 % | 63 % | 65 % | 65 % | 66 % | 63 % |
| ROVANDIS (réseau historique) | Outillage et petits matériels | 45 000 | 20 % | 48 % | 49 % | 49 % | 50 % | 49 % |
| SELMORAC Élévation | Nacelles | 20 000 | 90 % | 71 % | 73 % | 74 % | 74 % | 71 % |
| SELMORAC Élévation | Groupes électrogènes | 20 000 | 40 % | 59 % | 61 % | 61 % | 62 % | 60 % |
| MORLEVANT Modulaire | Bâtiments modulaires | 10 000 | 0 % | — | 61 % | 62 % | — | 62 % |
| **Ensemble** | | **150 000** | **55 %** | **60 %** | **61 %** | **62 %** | **67 %** | **55 %** |

MORLEVANT Modulaire a été rachetée en 2026 : son taux de 2025 n'est pas disponible. Les boîtiers ont été posés à partir de 2022, d'abord sur les matériels neufs des familles les plus demandées ; en 2027, l'âge moyen des matériels équipés est de 3 ans, celui des matériels non équipés de 7 ans.

**B. Ce que l'on sait des données (constats du contrôle de gestion)**

- **Des boîtiers muets** : au 31 décembre 2027, 5 000 boîtiers, soit environ 6 % des boîtiers, n'avaient rien transmis depuis plus de trente jours ; leurs matériels restent comptés parmi les matériels équipés.
- **Des matériels comptés deux fois** : en 2027, environ 7 000 matériels ont été prêtés d'un réseau à l'autre ; pendant le prêt, chacun figure dans le parc des deux réseaux, et ses jours disponibles sont comptés deux fois.
- **Des jours d'atelier comptés comme disponibles** : les logiciels des deux filiales comptent comme disponibles les jours où le matériel est en réparation ou en entretien à l'atelier ; celui du réseau historique les exclut. Les matériels anciens passent plus de jours à l'atelier que les matériels récents.
- **Des heures de fonctionnement aberrantes** : environ 2 % des relevés quotidiens transmis par les boîtiers sont aberrants (plus de 24 heures de fonctionnement en un jour, compteur qui recule après le remplacement d'un boîtier). Ces relevés seront repris dans l'entrepôt de données pour suivre l'usage réel des matériels loués.

**C. Le graphique présenté au comité exécutif de janvier 2028**

Le tableau de bord présenté au comité exécutif comporte deux graphiques, côte à côte :
- à gauche, une **jauge** en demi-cercle intitulée « Taux d'utilisation du parc 2027 : 62 % », graduée de 55 % à 65 % ; la zone de 55 % à 60 % est en rouge, celle de 60 % à 62 % en orange, celle au-delà de 62 % en vert ; l'aiguille est à la limite du vert ;
- à droite, deux **barres verticales**, « Matériels équipés : 67 % » et « Matériels non équipés : 55 % », dont l'axe vertical commence à 50 % : la barre des matériels équipés paraît plus de trois fois plus haute que l'autre.

Aucune définition, aucune source, aucune cible, aucune évolution ni aucun détail par réseau ou par famille n'y figurent.

**D. La déclaration de Mme Isabelle VARNESSON au comité exécutif**

« Les chiffres parlent d'eux-mêmes : les matériels équipés de boîtiers sont 12 points plus utilisés que les autres. Équipons tout le parc, dès 2028, y compris l'outillage et les bâtiments modulaires. »

Aucun calcul statistique n'est attendu ; le nettoyage des données est à décrire, non à exécuter.

### ANNEXE 2.4 – Qui veut nos données télématiques ? (trois demandes reçues et état des lieux de la DSI, février 2028)

**A. Trois demandes reçues en janvier 2028**

1. **DRAMBERG Machines**, constructeur d'engins de terrassement qui fournit environ un tiers des engins du réseau historique, demande à recevoir en continu les heures de fonctionnement et les alertes de ses machines louées par ROVANDIS, pour améliorer sa maintenance et ses futurs modèles. En échange, il propose une remise de 2 % sur les achats d'engins neufs. Depuis 2026, DRAMBERG Machines loue aussi ses engins directement aux entreprises de travaux publics, dans plusieurs pays européens.
2. **Le groupe TRAVESSOL**, client du bâtiment et des travaux publics, demande un accès en continu aux positions, aux heures de fonctionnement et aux consommations des matériels qu'il loue, pour suivre ses chantiers et la consommation de carburant de ses engins.
3. **MURVALIS Assurances**, assureur, propose de réduire de 10 % la prime d'assurance des matériels du groupe en échange de l'accès permanent aux positions et aux usages détaillés de tous les matériels équipés (horaires d'utilisation, lieux, alertes), pour fonder sa tarification sur les comportements des utilisateurs.

**B. État des lieux de la DSI**

- **Les données** : heures de fonctionnement, position, consommation et alertes de 82 500 matériels, transmises toutes les dix minutes à la plateforme de TRAMELYS, en mode SaaS.
- **Les responsabilités** : aucun propriétaire n'est désigné pour ces données. Chaque direction (opérations, ateliers, commerce, durabilité) extrait de la plateforme ce dont elle a besoin, dans des tableurs ; 57 comptes ont accès à la plateforme, dont 12 comptes partagés par plusieurs personnes et 6 comptes de salariés partis du groupe.
- **La conservation** : aucune durée de conservation n'est fixée ; rien n'a été supprimé depuis 2022.
- **Les personnes** : la position d'un matériel en service renseigne sur l'activité du conducteur qui l'utilise, salarié ou préposé du client ; sur les nacelles, le conducteur habilité s'identifie par un badge nominatif. Le registre des traitements ne mentionne ni la géolocalisation des matériels ni les badges.
- **La qualité** : aucun contrôle n'est fait sur les données reçues (voir les boîtiers muets et les heures aberrantes de l'annexe 2.3).
- **Les règles de partage** : aucune règle ne dit quelles données peuvent être partagées, avec qui, sous quelle forme et à quelles conditions.

Aucune analyse juridique, aucune clause contractuelle et aucune valorisation financière des données ne sont attendues.

### ANNEXE 2.5 – Le reporting mensuel des agences (extrait et constats de Mme Nathalie CORBESSAN, contrôleuse de gestion du groupe, février 2028)

**A. Extrait du tableau envoyé à l'agence n° 112 du réseau historique (8 des 60 indicateurs)**

| Indicateur | Janvier 2028 | Cible (fixée en 2022) |
|---|---|---|
| Chiffre d'affaires de location (k€) | 420 | 400 |
| Taux d'utilisation du parc de l'agence | 66 % | 60 % |
| Contrats ouverts | 540 | 500 |
| Part du parc de l'agence en atelier | 9 % | 10 % |
| Réclamations de clients | 14 | 10 |
| Devis émis | 310 | — |
| Part des contrats livrés sur un chantier | 38 % | 35 % |
| Ramettes de papier consommées | 45 | 50 |

**B. Constats de la contrôleuse de gestion**

- **Un tableau unique et chargé** : 60 indicateurs sur neuf pages, identiques pour les 290 agences, quels que soient leur réseau et leur taille.
- **Des cibles jamais revues** : les cibles ont été fixées en 2022, avant les deux rachats, pour le seul réseau historique. Depuis 2025, les 160 agences dont plus de la moitié du parc est équipée d'un boîtier dépassent chaque mois la cible de 60 % de taux d'utilisation. La cible de réclamations est de 10 par mois pour toutes les agences, quelle que soit leur activité.
- **Des filiales absentes** : les 70 agences de SELMORAC Élévation et de MORLEVANT Modulaire reçoivent le même tableau, aux colonnes presque toutes vides, car leurs données n'alimentent pas l'entrepôt de données.
- **Aucune suite** : aucun indicateur n'a de responsable ; le tableau ne comporte ni commentaire ni action décidée ; aucune réunion ne l'examine. Dans une enquête de janvier 2028, 7 responsables d'agence sur 10 déclarent piloter leur agence avec leur propre tableur.
- **Un envoi tardif** : le tableau part par courriel le 20 du mois suivant, après quatre jours de consolidation manuelle.
- **Des angles morts** : rien sur les boîtiers muets, la qualité des données ni la satisfaction des clients.

**C. La demande de Mme Sophie TARDAVEL**

« Je veux un tableau que les responsables d'agence utilisent pour décider, où les filiales ont leur place, et qui soit revu au lieu d'être reconduit. »

Aucune analyse d'écarts et aucun calcul de coût ne sont attendus.

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des conducteurs et préposés des clients (identité, habilitation, position des matériels qu'ils utilisent) et des salariés sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix ; les produits connectés mis sur le marché après le 12 septembre 2026 doivent être conçus pour que ces données soient, par défaut, accessibles à l'utilisateur |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage se revoit en boucle : on fixe les objectifs et les indicateurs, on les met en œuvre, on mesure leur utilité et leurs résultats, puis on ajuste les indicateurs, les cibles et les actions |

Aucune analyse juridique n'est attendue.

### Travail à faire

Le plan « ROVANDIS 2031 » veut offrir à chaque client un service unique, quel que soit le réseau, et augmenter le taux d'utilisation du parc. Or chaque réseau numérote ses clients et ses matériels à sa façon, l'entrepôt de données ignore les deux filiales, le taux d'utilisation repose sur des données fragiles et sert un raisonnement hâtif, les données télématiques sont convoitées sans que personne en soit responsable, et le reporting des agences n'est plus lu. Mme TARDAVEL vous demande de modéliser, d'analyser et de gouverner les données et de revoir le pilotage. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Le modèle des données de la location (2,5 points)**

Construisez, à partir des règles de gestion de l'annexe 2.1, le modèle conceptuel des données de la location, puis traduisez-le en modèle logique (relationnel) en énonçant les règles de passage utilisées. Justifiez la place que vous donnez au prix de location convenu par jour. Aucune requête et aucun modèle physique ne sont attendus.

**2.2 – Une architecture orientée données pour les clients et la télématique (1,5 point)**

Comparez, à partir de l'annexe 2.2, l'entrepôt de données, le lac de données et le référentiel de données maîtres selon trois critères de votre choix appliqués au cas de ROVANDIS, puis recommandez une architecture cible et l'ordre de sa mise en place, en vous prononçant sur les trois idées entendues au comité exécutif. Aucun nom de produit, aucun détail technique des échanges et aucun chiffrage du projet ne sont attendus.

**2.3 – La chaîne de traitement et la lecture du taux d'utilisation du parc (4 points)**

a) Décrivez, à partir de l'annexe 2.3, la chaîne de traitement qui produira le taux d'utilisation du parc, de la collecte à la restitution, en précisant pour trois des défauts relevés leur effet sur le taux et leur traitement.

b) Critiquez le graphique présenté au comité exécutif en relevant trois défauts, appréciez la déclaration de la directrice des opérations, puis proposez une représentation adaptée du taux d'utilisation.

Aucun calcul statistique n'est attendu ; le nettoyage des données est à décrire, non à exécuter.

**2.4 – La gouvernance des données télématiques (2 points)**

Proposez, à partir des annexes 2.4 et 2.6, une gouvernance stratégique des données télématiques : les rôles à attribuer, une mesure pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation et le cycle de vie, puis la réponse de principe à donner à chacune des trois demandes reçues. Aucune analyse juridique et aucune clause contractuelle ne sont attendues.

**2.5 – La revue du reporting mensuel des agences (2 points)**

Relevez, à partir de l'annexe 2.5, trois faiblesses du reporting mensuel des agences, puis proposez une démarche de revue et d'amélioration continue fondée sur la roue de Deming (une action par étape), en précisant comment revoir les cibles, et deux indicateurs définis chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.
