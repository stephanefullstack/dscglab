# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 147

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 49, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2029. Le groupe DORMENAC distribue du matériel électrique, de plomberie, de chauffage et de génie climatique aux professionnels du bâtiment et de la maintenance : 31 000 clients actifs, pour l'essentiel des électriciens, des plombiers-chauffagistes et des entreprises de génie climatique, mais aussi les services de maintenance d'industriels et de collectivités. Sa société de tête, DORMENAC Distribution, est une société par actions simplifiée fondée en 1979, dont le siège et la plateforme logistique principale sont à Vernistal, une ville moyenne du centre-est de la France ; elle est détenue à 84 % par la famille fondatrice, au travers d'une holding, et à 16 % par 52 cadres. En mars 2027, elle a racheté la totalité du capital d'HALDREVIN, un distributeur régional de plomberie, de chauffage et de génie climatique qui exploite 18 agences et son propre entrepôt. Le groupe compte 88 agences, ouvertes de 7 h à 18 h du lundi au samedi midi, qui associent un comptoir de vente, une zone de libre-service et un stock ; il propose 140 000 références de 650 fabricants. En 2028, il a réalisé un chiffre d'affaires de 560 M€ (470 M€ pour DORMENAC Distribution et 90 M€ pour HALDREVIN), dont 46 % au comptoir des agences, 36 % par des livraisons sur les chantiers et 18 % par son site et son application de commande en ligne pour les professionnels. Il emploie 1 480 salariés : 1 060 dans les agences (dont 140 technico-commerciaux itinérants), 260 dans la logistique (dont 120 chauffeurs-livreurs) et 160 au siège. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « Cap Chantier 2032 », adopté en 2028, fixe quatre objectifs : devenir le partenaire des installateurs dans la rénovation énergétique (pompes à chaleur, panneaux solaires, bornes de recharge), avec des services de dimensionnement, de devis et de préparation des chantiers ; livrer sur les chantiers en moins de trois heures dans les grandes agglomérations et porter la commande en ligne à 30 % du chiffre d'affaires ; intégrer HALDREVIN et ouvrir dix agences ; réduire l'empreinte environnementale des livraisons, des emballages et du système d'information. La direction des systèmes d'information, de 40 personnes, gère le progiciel de gestion du négoce utilisé depuis 2015 (achats, stocks, ventes, prix, facturation), hébergé dans la salle informatique du siège ; le logiciel de gestion de la plateforme logistique, automatisée depuis 2026 ; le logiciel de gestion des tournées et les terminaux des chauffeurs ; le logiciel de gestion de la relation client des technico-commerciaux ; un outil décisionnel ; la messagerie et la bureautique, en mode SaaS. Le site et l'application de commande en ligne sont gérés par une équipe de la direction commerciale. Depuis 2026, les factures du groupe sont émises et reçues par une plateforme agréée de facturation électronique. HALDREVIN garde son propre progiciel, sa salle informatique et une équipe informatique de 6 personnes. Les dépenses du système d'information du groupe se sont élevées à environ 9,5 M€ en 2028.

Vous êtes le directeur (la directrice) administratif et financier du groupe, en poste depuis 2027 et rattaché(e) à la directrice générale, Mme Agnès FALCORANE. Le président, M. Édouard DORMENAC, est le fils du fondateur ; le directeur des systèmes d'information, M. Yannick SORVANDE, vous est rattaché. La directrice générale vous confie trois travaux : aligner, organiser et outiller le système d'information du groupe (dossier 1) ; architecturer, analyser et gouverner les données et piloter la performance logistique (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe DORMENAC et chiffres clés

Le groupe DORMENAC distribue du matériel électrique, de plomberie, de chauffage et de génie climatique aux professionnels du bâtiment et de la maintenance. Sa société de tête, DORMENAC Distribution, est une société par actions simplifiée fondée en 1979 ; son siège et sa plateforme logistique principale sont à Vernistal, une ville moyenne du centre-est de la France. Son capital est détenu à 84 % par la famille fondatrice, au travers d'une holding, et à 16 % par 52 cadres. En mars 2027, elle a racheté la totalité du capital d'HALDREVIN, un distributeur régional de plomberie, de chauffage et de génie climatique. Le président est M. Édouard DORMENAC, fils du fondateur ; la directrice générale est Mme Agnès FALCORANE ; M. Yannick SORVANDE est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2028, clos le 31 décembre 2028, est le dernier exercice clos.

**DORMENAC en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Clients | 31 000 clients professionnels actifs : électriciens, plombiers-chauffagistes, entreprises de génie climatique, services de maintenance d'industriels et de collectivités |
| Agences | 88, dont les 18 agences d'HALDREVIN ; ouvertes de 7 h à 18 h du lundi au samedi midi ; chacune associe un comptoir de vente, une zone de libre-service et un stock |
| Offre | 140 000 références de 650 fabricants |
| Logistique | plateforme logistique principale à Vernistal, automatisée depuis 2026 ; entrepôt propre d'HALDREVIN |
| Chiffre d'affaires | 560 M€, dont DORMENAC Distribution 470 M€ et HALDREVIN 90 M€ |
| Répartition du chiffre d'affaires | comptoir des agences 46 % ; livraisons sur les chantiers 36 % ; site et application de commande en ligne pour les professionnels 18 % |
| Salariés | 1 480 : 1 060 dans les agences (dont 140 technico-commerciaux itinérants), 260 dans la logistique (dont 120 chauffeurs-livreurs), 160 au siège |
| Direction des systèmes d'information | 40 personnes, au siège |
| Équipe informatique d'HALDREVIN | 6 personnes |
| Dépenses du système d'information du groupe | environ 9,5 M€ |

**Le système d'information en quelques lignes**

- un progiciel de gestion du négoce, utilisé depuis 2015 (achats, stocks, ventes, prix, facturation), hébergé dans la salle informatique du siège ;
- un logiciel de gestion de la plateforme logistique, automatisée depuis 2026 ;
- un logiciel de gestion des tournées et les terminaux des chauffeurs ;
- un logiciel de gestion de la relation client des technico-commerciaux ;
- un outil décisionnel ;
- la messagerie et la bureautique, en mode SaaS ;
- le site et l'application de commande en ligne pour les professionnels, gérés par une équipe de la direction commerciale ;
- une plateforme agréée de facturation électronique, par laquelle les factures du groupe sont émises et reçues depuis 2026 ;
- chez HALDREVIN : un progiciel propre, une salle informatique propre et une équipe informatique de 6 personnes.

**Le plan stratégique « Cap Chantier 2032 » (2028)**

1. Devenir le partenaire des installateurs dans la rénovation énergétique (pompes à chaleur, panneaux solaires, bornes de recharge), avec des services de dimensionnement, de devis et de préparation des chantiers.
2. Livrer sur les chantiers en moins de trois heures dans les grandes agglomérations et porter la commande en ligne à 30 % du chiffre d'affaires.
3. Intégrer HALDREVIN et ouvrir dix agences.
4. Réduire l'empreinte environnementale des livraisons, des emballages et du système d'information.

### ANNEXE 3.1 – L'audit flash des stocks en agence (notes de travail de Mme Solène BRIZARDEL, auditrice interne du groupe, avril 2029)

**A. Le périmètre et la méthode**

L'audit flash porte sur les stocks des 70 agences de DORMENAC Distribution, gérés dans le progiciel de gestion du négoce ; les 18 agences d'HALDREVIN, qui utilisent un autre progiciel, seront auditées en 2030. J'ai visité dix agences en mars 2029 et examiné les extractions du progiciel pour l'année 2028.

**Un point fort** : à la plateforme logistique de Vernistal, les automates tiennent un inventaire permanent ; les écarts entre le stock compté et le stock enregistré y portent sur moins de 0,5 % des références.

**B. Mes observations, dans l'ordre de mes visites**

- **Observation 1 – Des inventaires tournants abandonnés** : la procédure de 2027 demande à chaque agence de compter chaque mois 200 références tirées au hasard par le progiciel. En 2028, seules 35 des 70 agences ont fait tous leurs comptages ; dix n'en ont fait aucun. Les responsables d'agence invoquent le manque de temps aux heures d'affluence.
- **Observation 2 – Des ajustements de stock libres** : les quelque 600 vendeurs des agences peuvent tous saisir un ajustement de stock, c'est-à-dire corriger la quantité en stock d'une référence dans le progiciel, sans motif obligatoire ni validation. En 2028, environ 48 000 ajustements ont été saisis ; trois sur quatre diminuent le stock, pour environ 1,6 M€ au prix d'achat. Personne ne revoit les ajustements, et le progiciel n'en produit aucun état.
- **Observation 3 – Des transferts qui ne concordent pas** : la plateforme expédie environ 40 000 lignes de transfert par mois vers les agences. Le logiciel de la plateforme enregistre la quantité expédiée ; une interface quotidienne la transmet au progiciel, où l'agence enregistre la quantité reçue. En mars 2029, 800 lignes présentaient une quantité reçue différente de la quantité expédiée ; l'agence corrige alors la quantité à la main, sans que la plateforme en soit informée. Personne ne rapproche les totaux expédiés et reçus.
- **Observation 4 – Des retours de matériel remis en rayon sans contrôle** : le vendeur qui reçoit un matériel rapporté par un installateur l'enregistre lui-même, rembourse le client et remet l'article en rayon, sans lien obligatoire avec la vente d'origine ni contrôle de son état. Dans les dix agences visitées, 30 des 300 retours examinés ne correspondaient à aucune vente au client, et 20 articles remis en rayon étaient incomplets.
- **Observation 5 – Des comptes d'anciens salariés toujours actifs** : sur environ 1 000 comptes actifs du progiciel de négoce, 80 appartiennent à des salariés qui ont quitté le groupe ; 5 ont servi après le départ de leur titulaire, notamment pour saisir des ajustements de stock. Les agences signalent les départs à la direction des systèmes d'information « quand elles y pensent ».
- **Observation 6 – Une démarque inconnue en forte hausse** : la démarque inconnue (stock enregistré dans le progiciel mais introuvable lors du comptage de fin d'année) des 70 agences est passée d'environ 1,5 M€ en 2026 à 2,0 M€ en 2027, puis 3,0 M€ en 2028. Dix agences en concentrent la moitié ; neuf d'entre elles figurent aussi parmi les dix agences qui saisissent le plus d'ajustements de stock.

**C. La demande du président**

M. Édouard DORMENAC : « Je veux une page, pas un rapport : ce qui est grave, ce que l'on fait, qui le fait et pour quand. Je la lirai avant le comité de direction de juin 2029. »

Aucune règle comptable, aucune écriture, aucun audit légal et aucune norme d'audit ne sont attendus.

### ANNEXE 3.2 – Le registre des prix dérogatoires (note de M. Philippe GANDRELOT, directeur des achats, et proposition de la jeune entreprise TRESSALYS, avril 2029)

**A. Le circuit des prix dérogatoires**

1. Pour un chantier important (par exemple quarante pompes à chaleur pour une résidence), un installateur demande à son agence un prix spécial.
2. L'agence transmet la demande au fabricant, par courriel ou sur le portail propre au fabricant.
3. Le fabricant accorde au groupe un prix d'achat réduit pour ce chantier, pour des quantités et une durée limitées : c'est l'accord de prix dérogatoire.
4. L'agence vend le matériel à l'installateur au prix convenu.
5. Chaque mois, la direction des achats demande au fabricant le remboursement de la différence entre le prix d'achat habituel et le prix accordé, pour les quantités vendues.

**B. Les constats de la direction des achats (2028)**

- Environ 10 000 accords de prix dérogatoires ont été conclus avec 180 fabricants ; les dix premiers fabricants représentent 60 % des accords.
- Les demandes de remboursement ont atteint environ 12 M€ ; environ 11 M€ ont été remboursés sans contestation. Les fabricants ont contesté environ 1 M€ (accord introuvable, quantités supérieures à celles accordées, vente hors de la durée de l'accord) ; environ 400 k€ ont été abandonnés faute de pouvoir produire l'accord. Le remboursement intervient en moyenne 75 jours après la demande.
- Les accords sont conservés dans les messageries des agences, sur les portails de trente fabricants et dans des tableurs ; trois gestionnaires de la direction des achats les rapprochent à la main des ventes.
- Le progiciel de négoce comporte une fonction de gestion des accords de prix dérogatoires (numéro d'accord, quantités, durée, rattachement de chaque vente à l'accord), que le groupe n'a jamais mise en service. La direction des systèmes d'information estime sa mise en service à environ 60 k€, puis 10 k€ par an, et peut y ajouter un échange mensuel de fichiers avec les fabricants qui le souhaitent.
- M. GANDRELOT : « Un registre infalsifiable partagé avec les fabricants réglerait tous nos litiges. »

**C. La proposition de TRESSALYS**

- **Le principe** : un registre distribué à permission, partagé entre DORMENAC et les fabricants. Le fabricant y inscrit chaque accord ; le groupe y inscrit chaque vente au prix dérogatoire ; une règle automatique calcule le montant à rembourser, visible des deux parties. Chaque inscription est horodatée, chaînée aux précédentes et ne peut plus être modifiée ; elle est validée par les nœuds des participants, tous identifiés, sans calcul intensif.
- **Les nœuds** : TRESSALYS exploiterait, sur ses propres serveurs, les nœuds des fabricants qui ne souhaitent pas en installer.
- **Le contenu inscrit** : l'accord complet, avec le nom de l'installateur, l'adresse du chantier, les références, les quantités et les prix.
- **Les coûts pour le groupe** : un abonnement de 150 k€ par an ; la direction des systèmes d'information estime à environ 90 k€ le raccordement du registre au progiciel de négoce ; chaque fabricant paierait son propre raccordement.
- **L'accueil des fabricants** : trois des 180 fabricants se sont déclarés intéressés ; ils représentent environ 5 % des accords. Les deux premiers fabricants de pompes à chaleur ont refusé : ils préfèrent leur propre portail.

Aucun droit de la concurrence, aucune règle comptable, aucun développement de chaîne de blocs et aucun jeton ne sont attendus.

### ANNEXE 3.3 – Cinq situations à risque (relevé de la direction des systèmes d'information, avril 2029)

**A. Les situations**

| N° | Situation | Faits |
|---|---|---|
| S1 | Des courriels qui imitent le groupe | De février à avril 2029, trois vagues de courriels reprenant le logo du groupe et la signature de responsables d'agence, envoyés depuis une adresse proche de celle du groupe, ont demandé aux installateurs de régler leurs factures sur « notre nouveau compte bancaire ». Ces courriels citaient des commandes réelles. Soixante installateurs les ont signalés ; sept ont payé, pour environ 210 k€ au total, et demandent au groupe de supporter leur perte. On ignore comment les fraudeurs ont obtenu les données des commandes. |
| S2 | Le rançongiciel d'HALDREVIN | Du lundi 16 au jeudi 19 octobre 2028, un rançongiciel a chiffré les serveurs d'HALDREVIN : ses 18 agences n'ont pu vendre qu'au comptoir, sur papier, pendant quatre jours ; les livraisons sur les chantiers ont été arrêtées, pour une perte de chiffre d'affaires estimée à environ 0,6 M€. Les sauvegardes, sur un serveur du même réseau, avaient été chiffrées elles aussi ; la dernière copie exploitable datait de neuf jours, et les commandes ont été ressaisies à partir des documents papier. En mai 2029, les sauvegardes d'HALDREVIN sont toujours sur le même réseau que ses serveurs, et ce réseau est relié à celui du groupe depuis 2027. L'enquête n'a pas permis de savoir si des données avaient été copiées. |
| S3 | L'assistant d'IA générative des vendeurs | Selon une enquête de mars 2029 auprès de 300 vendeurs et technico-commerciaux, un sur trois utilise chaque semaine, avec un compte personnel gratuit, un assistant d'IA générative grand public pour rédiger des devis et des courriels. Ils y collent les prix nets, le nom et les coordonnées des installateurs, parfois l'adresse du chantier et le nom du particulier. Les conditions du service prévoient que les contenus saisis peuvent servir à l'améliorer. En mars 2029, un devis indiquait une puissance de pompe à chaleur inventée par l'assistant ; l'installateur l'a relevée avant la commande. Le groupe ne fournit ni n'encadre aucun outil d'IA. |
| S4 | La fin du support du progiciel de négoce | En janvier 2029, l'éditeur du progiciel de négoce a annoncé qu'il ne fournirait plus aucun correctif, y compris de sécurité, pour la version utilisée par le groupe après le 31 décembre 2031. Le passage à la version courante est en préparation. Selon l'éditeur, un tel passage dure environ deux ans, et un projet sur trois dépasse son calendrier de plus d'un an. |
| S5 | Un prix erroné sur le site de commande | Le mardi 10 avril 2029, à la suite de l'import d'un tableur de tarifs mal formé, une borne de recharge a été affichée sur le site et l'application de commande en ligne au dixième de son prix pendant six heures : 90 commandes ont été passées, pour un manque à gagner d'environ 60 k€, et le directeur commercial a décidé de les honorer. L'erreur a été découverte grâce à l'appel d'un installateur. Deux erreurs de prix plus courtes s'étaient déjà produites en 2028. Les tarifs importés ne font l'objet d'aucun contrôle de vraisemblance. |

**B. L'échelle de cotation des risques du groupe**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | rare : non attendu dans les trois prochaines années | faible : gêne interne, sans effet pour les clients |
| 2 | possible : pourrait se produire dans les trois prochaines années | modéré : quelques clients touchés, perte inférieure à 100 k€ |
| 3 | probable : déjà arrivé dans le groupe, ou attendu dans l'année | grave : de nombreux clients touchés, perte de 100 k€ à 1 M€, ou atteinte à des données personnelles |
| 4 | quasi certain : se produit déjà, plusieurs fois par an ou de façon continue | critique : activité de nombreuses agences arrêtée ou réduite à un mode dégradé plus d'une journée, ou perte supérieure à 1 M€ |

Le niveau de risque est le produit de la probabilité et de l'impact : **zone rouge** de 9 à 16 (à traiter sans délai), **zone orange** de 4 à 8 (à traiter dans l'année), **zone verte** de 1 à 3 (à surveiller).

Aucune qualification pénale, aucune sanction, aucun test technique de sécurité et aucun paramétrage d'équipement ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – Le réseau et les accès (description par M. Yannick SORVANDE et extrait résumé de la doctrine Zero Trust, avril 2029)

**A. L'architecture actuelle**

| Élément | Description |
|---|---|
| Réseau | un réseau unique relie les 70 agences de DORMENAC Distribution, la plateforme logistique automatisée et le siège : depuis n'importe quel poste d'agence, on peut joindre les serveurs du siège et les automates de la plateforme ; le réseau d'HALDREVIN (18 agences et entrepôt) y est relié depuis 2027, sans séparation ; en octobre 2028, le rançongiciel d'HALDREVIN ne s'est pas propagé au groupe parce que la liaison était coupée ce jour-là pour maintenance |
| Postes de comptoir | environ 350 postes, ouverts le matin par une session commune à l'agence ; chaque vendeur doit ensuite se connecter au progiciel de négoce par son identifiant et son mot de passe, mais, aux heures d'affluence, les vendeurs restent souvent sous l'identifiant du premier arrivé ; aucun second facteur |
| Technico-commerciaux itinérants | 140 ordinateurs portables, non chiffrés, qui contiennent les prix nets et les coordonnées de leurs clients ; accès au logiciel de gestion de la relation client et au progiciel de négoce depuis n'importe quel réseau, par identifiant et mot de passe ; quatre portables volés en 2028 |
| Chauffeurs-livreurs | 120 terminaux, sans code de verrouillage, qui affichent la tournée, l'adresse des chantiers, le nom et le téléphone des installateurs et les photos des livraisons ; six terminaux perdus ou volés en 2028 |
| Installateurs clients | environ 9 000 entreprises clientes commandent en ligne ; un seul compte par entreprise, protégé par un identifiant et un mot de passe, souvent partagé entre le dirigeant et ses salariés ; il donne accès aux prix nets, à l'historique des commandes et aux adresses des chantiers ; en mars 2029, un installateur a découvert douze commandes passées sur son compte par un ancien salarié et livrées sur un autre chantier |
| Télémaintenance des automates | l'éditeur des automates de la plateforme dispose d'un accès permanent, de jour comme de nuit, par un compte unique partagé par tous ses techniciens ; personne ne sait qui se connecte, ni quand ; par le réseau unique, cet accès permet aussi de joindre les serveurs du siège |
| Devis | environ 25 000 devis par an, souvent de plusieurs dizaines de milliers d'euros pour les pompes à chaleur, sont envoyés par courriel en PDF et acceptés par une simple réponse « bon pour accord » ; en 2028, 40 litiges ont porté sur la version, les quantités ou les prix d'un devis accepté |

**B. La doctrine Zero Trust (résumé, par la direction des systèmes d'information, de l'avis de l'ANSSI de 2021)**

- Être dans le réseau de l'entreprise ne donne droit à aucune confiance : un utilisateur, un équipement ou un flux n'est pas réputé sûr du fait de sa place.
- Chaque accès à une ressource est décidé au cas par cas, selon l'identité vérifiée de l'utilisateur, l'état de son équipement et le contexte de la demande, pour le seul besoin, puis il reste surveillé.
- Le système est découpé en zones dont les échanges sont restreints et contrôlés.
- Il s'agit d'un cadre d'architecture qui se met en place par étapes, et non d'un produit ; il s'ajoute à la défense en profondeur sans la remplacer.

**C. La demande de M. Yannick SORVANDE**

« Aujourd'hui, une session de comptoir, un terminal oublié dans un camion ou l'accès d'un technicien de l'éditeur des automates suffit pour aller partout. Je veux que chaque accès soit vérifié, sans ralentir le comptoir à 7 heures du matin. »

Aucun paramétrage d'équipement, aucun test technique de sécurité et aucune démarche de certification ne sont attendus.

### ANNEXE 3.5 – Le regroupement des salles informatiques et deux projets (note de M. Yannick SORVANDE, avril 2029)

**A. Les deux salles informatiques**

Le groupe exploite deux salles : celle du siège, créée en 2008 (60 serveurs), et celle d'HALDREVIN (25 serveurs). Leur refroidissement, par des climatiseurs anciens à remplacer avant 2031, est très énergivore : pour 100 kWh consommés par les serveurs, la salle du siège en consomme environ 100 de plus pour le refroidissement et l'alimentation (indicateur d'efficacité énergétique, ou PUE, d'environ 2). La moitié des 85 serveurs a moins de cinq ans. Je propose de regrouper les deux salles en 2030 et j'ai étudié trois options.

| Critère | Option 1 – Salle du siège modernisée | Option 2 – Centre de données régional en colocation | Option 3 – Nuage public d'un grand fournisseur |
|---|---|---|---|
| Principe | regroupement des deux salles au siège, refroidissement remplacé | serveurs du groupe installés dans un centre de données situé à 50 km de Vernistal, exploité par une entreprise régionale | applications déplacées dans le nuage d'un grand fournisseur dont le siège est hors de l'Union européenne |
| PUE annoncé | 1,6 | 1,3 | 1,2 (moyenne annoncée par le fournisseur pour l'ensemble de ses centres) |
| Électricité | contrat actuel, sans engagement sur son origine | électricité bas-carbone garantie par contrat | origine variable selon les centres ; engagement global du fournisseur, sans données propres au groupe |
| Chaleur dégagée | rejetée dans l'air | récupérée pour alimenter le réseau de chaleur d'un quartier voisin | rejetée, sauf dans certains centres |
| Serveurs existants | les plus récents conservés | les plus récents conservés | tous arrêtés, sans réemploi prévu |
| Continuité | un seul site | deux salles séparées dans le centre ; la salle du siège, réduite, peut servir de secours | plusieurs centres dans le même pays |
| Localisation des données | en France, dans les locaux du groupe | en France, chez un prestataire établi en France ; accès aux serveurs réservé au groupe | dans un autre pays de l'Union européenne ; fournisseur soumis aussi au droit de son pays d'origine |
| Dépendance | aucune | contrat de cinq ans ; serveurs propriété du groupe | outils propres au fournisseur ; données sortantes facturées |
| Progiciel de négoce | inchangé | inchangé | version actuelle non prise en charge par son éditeur dans ce nuage |
| Coût (ordre de grandeur) | 1,2 M€ de travaux, puis 0,3 M€ par an | 0,3 M€ de déménagement, puis 0,4 M€ par an | 0,4 M€ de migration, puis 0,5 à 0,7 M€ par an selon l'usage |
| Délai | 12 mois | 6 mois | 18 mois |

**B. L'assistant de l'outil de dimensionnement**

L'outil de dimensionnement en préparation calculera la puissance des installations selon les règles de calcul de la profession. La direction de l'offre veut y ajouter un assistant conversationnel qui aide l'installateur à décrire le logement et à choisir le matériel. Deux modèles ont été essayés sur les mêmes 1 000 questions de technico-commerciaux.

| | Grand modèle généraliste | Modèle spécialisé plus petit |
|---|---|---|
| Fourniture | service en ligne d'un grand fournisseur, facturé à la question | modèle adapté aux notices des fabricants et aux règles de dimensionnement, hébergé avec les serveurs du groupe |
| Réponses justes à l'essai | 85 % | 90 % |
| Questions sans rapport avec le dimensionnement | il répond à tout | il ne répond qu'au dimensionnement et aux produits du groupe |
| Électricité consommée par réponse à l'essai | environ dix fois celle du modèle spécialisé | référence |
| Données des logements | transmises au fournisseur | conservées dans le système d'information du groupe |
| Coût annoncé pour un million de questions par an | 150 k€ par an | 200 k€ de mise en place, puis 60 k€ par an |

**C. Le catalogue en ligne**

- Les 140 000 références du catalogue en ligne sont illustrées par environ 1,1 million d'images en haute définition (huit par référence en moyenne) et 20 000 vidéos ; la direction de l'offre veut une vidéo en très haute définition pour chaque pompe à chaleur.
- Les images sont envoyées en pleine résolution, y compris aux téléphones : une page de produit pèse en moyenne 8 Mo et met environ 10 secondes à s'afficher en réseau mobile sur un chantier, alors que 70 % des consultations se font depuis un téléphone.
- La moitié des références n'a été consultée aucune fois en 2028.
- Les images et les vidéos sont conservées en trois copies (site, application, sauvegarde) ; leur volume atteint 60 To et augmente d'environ 30 % par an.

**D. La demande de la directrice générale**

Mme Agnès FALCORANE veut, pour le quatrième objectif de « Cap Chantier 2032 », une trajectoire du système d'information en trois étapes jusqu'en 2032, suivie par des indicateurs.

Aucun calcul d'émissions et aucun calcul de rentabilité ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des installateurs et de leurs salariés, des particuliers chez qui ont lieu les chantiers (adresse, photos) et des salariés du groupe sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; une violation de données présentant un risque pour les personnes est notifiée à l'autorité de contrôle dans les 72 heures |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué…) ; ce n'est pas une norme d'exigences |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment le contrôle des accès, l'authentification, la cryptographie, la sauvegarde, la sécurité des réseaux et les relations avec les fournisseurs |
| Appréciation des risques numériques | EBIOS Risk Manager, méthode de l'ANSSI, version 1.5 (2024) | méthode qui apprécie et traite les risques numériques en cinq ateliers : cadrage et socle de sécurité, sources de risque et objectifs visés, scénarios stratégiques (dont l'écosystème : partenaires, prestataires, clients), scénarios opérationnels, traitement du risque |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : voir le résumé de l'annexe 3.4 B |
| Services de confiance | règlement (UE) n° 910/2014 (eIDAS), révisé par le règlement (UE) 2024/1183 du 11 avril 2024 (eIDAS 2), en vigueur | cadre européen de l'identification électronique et des services de confiance (signature électronique, cachet électronique, horodatage électronique) ; trois niveaux de signature électronique : simple ; avancée, liée au signataire de manière univoque, qui permet de l'identifier et de détecter toute modification ultérieure du document ; qualifiée, signature avancée créée par un dispositif qualifié et reposant sur un certificat qualifié, équivalente à une signature manuscrite |
| Écoconception des services numériques | référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom avec l'ADEME | critères d'écoconception regroupés par thèmes (stratégie, spécifications, architecture, expérience utilisateur, contenus, hébergement, algorithmes et IA…) : par exemple, un service utilisable sur des équipements anciens, des contenus adaptés à l'écran qui les affiche, une déclaration d'écoconception |

Aucune analyse juridique n'est attendue.

### Travail à faire

Les stocks des agences s'évaporent sans que personne ne contrôle les ajustements, la direction des achats rêve d'un registre infalsifiable pour ses prix dérogatoires, de faux courriels, un rançongiciel et des assistants d'IA grand public exposent le groupe et ses clients, un simple poste de comptoir donne accès à tout le réseau, et deux salles informatiques énergivores doivent être regroupées au moment où le groupe veut réduire l'empreinte de son système d'information. La directrice générale vous demande d'auditer, de sécuriser et de rendre responsable le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'audit flash des stocks en agence (2,5 points)**

Présentez les techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse. Hiérarchisez ensuite, à partir de l'annexe 3.1, les six observations de l'auditrice interne en justifiant votre classement, puis rédigez le diagnostic de trois d'entre elles, en précisant pour chacune le constat, le risque, la recommandation, la priorité et l'échéance. Rédigez enfin la note de synthèse d'une page demandée par le président, en vingt lignes au plus.

Aucune règle comptable, aucune écriture, aucun audit légal et aucune norme d'audit ne sont attendus.

**3.2 – Un registre distribué des prix dérogatoires ? (1 point)**

Présentez les critères d'analyse de la valeur ajoutée d'un projet de registre distribué (chaîne de blocs). Appréciez ensuite, à partir des annexes 3.2 et 3.6, le besoin réel auquel répondrait le registre proposé par TRESSALYS, proposez une alternative centralisée, relevez deux limites ou coûts du projet et donnez votre recommandation.

Aucun développement de chaîne de blocs, aucun jeton et aucune règle comptable ne sont attendus.

**3.3 – Les risques du système d'information (3,5 points)**

Présentez une typologie des risques liés au système d'information et la démarche qui permet de les détecter, de les évaluer et de les traiter en intégrant leurs dimensions réglementaires, éthiques et technologiques. Classez ensuite, à partir des annexes 3.3 et 3.6, les cinq situations selon cette typologie, placez-les sur la cartographie probabilité × impact en justifiant chaque cotation, et proposez un traitement pour les trois risques les plus élevés. Indiquez enfin ce que l'intelligence artificielle peut apporter à la détection et au traitement de ces risques, et ses limites.

Aucune qualification pénale, aucune sanction, aucun test technique de sécurité et aucun paramétrage d'équipement ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – L'architecture de confiance du groupe (3,5 points)**

Présentez les principes d'une architecture de confiance : le modèle Zero Trust, l'authentification forte, l'accès conditionnel, la micro-segmentation, le chiffrement et la signature électronique. Proposez ensuite, à partir des annexes 3.4 et 3.6, l'architecture de confiance du groupe : l'authentification adaptée à quatre publics (les vendeurs au comptoir, les technico-commerciaux itinérants, les chauffeurs-livreurs et les installateurs clients), deux règles d'accès conditionnel, la segmentation du réseau, le chiffrement et la signature des devis. Définissez enfin un indicateur d'efficacité de cette architecture par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun paramétrage d'équipement, aucun test technique de sécurité et aucune démarche de certification ne sont attendus.

**3.5 – Une trajectoire de numérique responsable (3,5 points)**

Présentez les leviers d'une stratégie de transition numérique responsable : le choix de l'hébergement, des modèles d'IA frugaux et la sobriété des services numériques. Comparez ensuite, à partir des annexes 3.5 et 3.6, les trois options d'hébergement selon quatre critères de votre choix et retenez-en une. Prenez position, en argumentant, sur le modèle de l'assistant de dimensionnement et sur le catalogue en ligne. Proposez enfin une trajectoire en trois étapes jusqu'en 2032, suivie par deux indicateurs définis chacun par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun calcul d'émissions et aucun calcul de rentabilité ne sont attendus ; aucun assujettissement à un cadre n'est à déterminer.
