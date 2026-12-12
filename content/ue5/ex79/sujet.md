# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 79

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION DU RÉSEAU SUR « ORBANELLE 2031 » ET PRÉPARER SES PROJETS AVEC LES FRANCHISÉS (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 27, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. ORBANELLE est une société par actions simplifiée créée en 2004 à Calvagne, une ville moyenne du Centre-Est. Elle anime le réseau de boulangeries-pâtisseries « Les Fournils d'Orbanelle » : 120 boulangeries, toutes franchisées, exploitées par 85 franchisés, entrepreneurs indépendants dont certains possèdent plusieurs magasins. Le franchiseur apporte l'enseigne, les recettes et le savoir-faire, la formation, le référencement des fournisseurs, la communication et le système d'information du réseau ; il est rémunéré par des droits d'entrée et des redevances. En 2027, les boulangeries du réseau ont réalisé 180 M€ de chiffre d'affaires hors taxes et 22 millions de passages en caisse, avec 1 400 personnes ; ORBANELLE a réalisé 19 M€ de chiffre d'affaires avec 150 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Orbanelle 2031 », adopté en novembre 2027, fixe quatre objectifs. Le premier est de passer de 120 à 160 boulangeries, avec un système d'information commun à tous les magasins. Le deuxième est de porter de 4 % à 15 % la part des ventes passées par la commande en ligne et l'application de fidélité. Le troisième est de réduire les invendus de 9 % à 5 % de la production. Le quatrième est de réduire l'empreinte environnementale du réseau, y compris celle de son numérique, et de mieux protéger ses données. Le système d'information du réseau reste hétérogène : une caisse commune installée dans 70 magasins, des caisses d'autres éditeurs dans les 50 autres, une application de fidélité, un extranet de commande vieillissant, des fours connectés dans 40 magasins et de nombreux tableurs.

Vous êtes directeur (directrice) des services aux franchisés et du numérique d'ORBANELLE depuis octobre 2027, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la présidente, Mme Agathe VERNOUILLAC. Elle vous demande trois travaux : aligner le système d'information du réseau sur « Orbanelle 2031 » et préparer ses projets avec les franchisés (dossier 1) ; organiser, analyser et valoriser les données du réseau (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information des boulangeries (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ORBANELLE et chiffres clés

ORBANELLE est une société par actions simplifiée créée en 2004 à Calvagne, une ville moyenne du Centre-Est, par Mme Agathe VERNOUILLAC, sa présidente et actionnaire majoritaire ; le reste du capital est détenu par des cadres de la société. Son siège, son laboratoire de recettes et son centre de formation sont installés à Calvagne. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Le franchiseur et son modèle**

| Élément | Description |
|---|---|
| Enseigne | « Les Fournils d'Orbanelle » : boulangeries-pâtisseries situées dans des villes moyennes et des centres commerciaux |
| Franchisés | entrepreneurs indépendants qui exploitent les boulangeries ; ORBANELLE n'en exploite aucune |
| Services rendus par le franchiseur | enseigne, recettes et savoir-faire, formation, référencement des fournisseurs, communication, système d'information du réseau |
| Rémunération du franchiseur | droits d'entrée ; redevance d'exploitation, proportionnelle au chiffre d'affaires des magasins ; redevance informatique, mensuelle et par magasin ; formation |
| Approvisionnement | chaque franchisé commande lui-même la farine auprès de deux meuniers référencés, les Moulins de TERNAUVE et la Minoterie GERBAUDEL, et les autres produits auprès de fournisseurs référencés, par l'extranet du franchiseur ou directement ; ORBANELLE n'a ni centrale d'achat ni entrepôt |

**Le réseau en 2027**

| Donnée | Valeur |
|---|---|
| Boulangeries franchisées | 120 |
| Franchisés | 85, dont certains possèdent plusieurs magasins |
| Personnes travaillant dans les magasins (salariés des franchisés : boulangers, pâtissiers, vendeurs, apprentis, saisonniers) | 1 400 |
| Passages en caisse | 22 millions |
| Chiffre d'affaires hors taxes des magasins | 180 M€ |
| Invendus | 9 % de la production |
| Part des ventes passées par la commande en ligne et l'application de fidélité | 4 % |
| Clients inscrits au programme de fidélité | 260 000 |

**ORBANELLE en 2027**

| Donnée | Valeur |
|---|---|
| Salariés au 31/12/2027 | 150, dont 14 à la direction des systèmes d'information (DSI) |
| Chiffre d'affaires | 19 M€ |
| Dépenses du système d'information du réseau | environ 2,4 M€ |

**Le système d'information du réseau en quelques lignes**

- **Caisses** : la caisse commune, logiciel accessible en ligne sur abonnement de l'éditeur OPALDIS Logiciels, dans 70 magasins ; des caisses de trois autres éditeurs dans les 50 autres, exploités par des franchisés venus d'autres enseignes. Les ventes remontent au siège chaque jour pour la caisse commune, par un fichier mensuel pour les autres caisses.
- **Commandes** : un extranet de commande développé en 2012.
- **Clients** : une application de fidélité et le site de l'enseigne ; la commande en ligne avec retrait en magasin, en test dans 12 magasins.
- **Fournils et magasins** : des fours connectés dans 40 magasins ; des écrans d'affichage dynamique.
- **Siège** : l'ERP du franchiseur (facturation des redevances, comptabilité) ; la messagerie et la bureautique ; une salle informatique ; de nombreux tableurs, au siège comme dans les magasins.
- **Projet** : généraliser la caisse commune et la commande en ligne aux 120 magasins avec l'ESN SERVALDÈNE Numérique ; le contrat est en négociation au début de 2028.

**Le plan « Orbanelle 2031 » (novembre 2027)**

1. Passer de 120 à 160 boulangeries en 2031, avec un système d'information commun à tous les magasins.
2. Porter de 4 % à 15 % la part des ventes passées par la commande en ligne et l'application de fidélité.
3. Réduire les invendus de 9 % à 5 % de la production.
4. Réduire l'empreinte environnementale du réseau, y compris celle de son numérique, et mieux protéger ses données.

**Organigramme simplifié (mars 2028)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | présidence | Mme Agathe VERNOUILLAC, présidente ; elle réunit chaque mois le comité de direction |
| Présidente | direction administrative et financière | M. Bruno CASTELMORE |
| Présidente | direction du développement du réseau (recrutement des franchisés, ouvertures, animateurs de secteur) | M. Thibault SALVARGUE |
| Présidente | direction des produits et de la formation (laboratoire de recettes, centre de formation) | Mme Élodie MONTRIVEL |
| Présidente | direction du marketing (enseigne, site, application de fidélité) | Mme Camille ROUSTEAUX |
| Présidente | direction des services aux franchisés et du numérique | vous, depuis octobre 2027 ; sous votre autorité, la DSI (14 personnes), dirigée par M. Nicolas BERTHEVAL, responsable de la DSI |
| — | comité des franchisés | huit franchisés élus par leurs pairs, présidé par M. Alain GRESSOUD ; il est consulté sur la vie du réseau et n'a aucun pouvoir de décision sur le système d'information |

Le comité de direction réunit la présidente et les cinq directeurs (directrices).

### ANNEXE 1.2 – « Orbanelle 2031 » et le réseau (extraits du plan et note de M. Thibault SALVARGUE, directeur du développement du réseau, janvier 2028)

**A. Ce que le plan attend de chaque objectif (extraits)**

| Objectif | Ce que le plan en attend |
|---|---|
| 1. 160 boulangeries et un SI commun | ouvrir environ dix magasins par an de 2028 à 2031 ; accueillir de nouveaux franchisés, dont certains viendront d'autres enseignes ; des magasins qui fonctionnent tous avec les mêmes outils dès leur ouverture |
| 2. 15 % des ventes par la commande en ligne et l'application | permettre au client de commander la veille ou le matin et de retirer en magasin à l'heure choisie ; reconnaître le client fidèle dans tous les magasins ; tenir des promesses de retrait fiables |
| 3. Invendus ramenés à 5 % de la production | produire au plus près de la demande de chaque magasin, à chaque moment de la journée |
| 4. Empreinte réduite et données mieux protégées | des choix numériques et des équipements plus sobres ; des données des clients et des magasins mieux protégées |

**B. Qui fait quoi dans le réseau (note de M. SALVARGUE)**

| Acteur | Activité | Ce qu'elle recouvre | Outils actuels |
|---|---|---|---|
| Franchiseur | sélection et ouverture des franchisés | recruter les candidats, choisir les emplacements, ouvrir les magasins | tableurs et dossiers partagés de la direction du développement |
| Franchiseur | formation | formation initiale de six semaines des nouveaux franchisés au centre de Calvagne ; stages des boulangers et des vendeurs | planning sur tableur, supports papier |
| Franchiseur | recettes et produits | créer et améliorer les recettes au laboratoire, les diffuser aux magasins | fiches techniques en PDF envoyées par courriel ; vidéos |
| Franchiseur | référencement des fournisseurs | négocier avec les deux meuniers et 28 autres fournisseurs (beurre, chocolat, fruits, emballages) les produits et les conditions offerts aux franchisés | extranet de commande (2012), contrats |
| Franchiseur | marketing et communication | enseigne, promotions, site, application de fidélité, écrans des magasins | application de fidélité, site, écrans d'affichage dynamique |
| Franchiseur | animation du réseau | six animateurs de secteur, chacun chargé d'environ 20 magasins, conseillent et contrôlent les magasins | visites, comptes rendus sur tableur |
| Franchiseur | système d'information du réseau | choisir, déployer et faire fonctionner les outils communs, assister les magasins | DSI (14 personnes) |
| Franchisé | approvisionnement | estimer les besoins, commander la farine et les autres produits, réceptionner | extranet, courriel, téléphone, tableurs |
| Franchisé | fabrication | pétrir, façonner, cuire au fournil, plusieurs fournées par jour, dès 4 heures du matin | fours connectés dans 40 magasins ; fiches techniques imprimées |
| Franchisé | vente | vendre au comptoir, préparer les commandes à retirer | caisses (quatre éditeurs) ; commande en ligne dans 12 magasins |
| Franchisé | fidélisation | reconnaître et récompenser les clients fidèles | application de fidélité, reliée à la seule caisse commune |

M. SALVARGUE ajoute : « Le franchiseur ne vend pas de pain : il vend un concept qui marche. Si les magasins gagnent de l'argent, nous recrutons des franchisés ; s'ils peinent, nous n'en recrutons plus. Or ce qui fait la différence se joue au fournil et au comptoir, et notre système d'information s'arrête souvent à la porte du magasin. »

**C. Ce qu'attendent trois franchisés (entretiens de décembre 2027)**

- **M. Alain GRESSOUD, franchisé depuis 2006, trois magasins, président du comité des franchisés** : « Je veux savoir chaque soir ce que chaque magasin a vendu, produit par produit et heure par heure, pour décider des fournées du lendemain. Aujourd'hui, mes chefs boulangers font de tête. »
- **Mme Inès BOUVRANDE, franchisée depuis 2026, un magasin** : « La formation de Calvagne est excellente, mais une fois seule, j'ai mis trois mois à trouver mes repères : où commander quoi, quelle est la bonne version d'une recette, à qui poser une question. »
- **M. Damien TRESSALVE, venu d'une autre enseigne en 2024 avec quatre magasins** : « Ma caisse me convient. Je n'en changerai que si la caisse commune m'apporte quelque chose : la commande en ligne, le client fidèle reconnu, des chiffres utiles. Et je ne veux pas jeter des terminaux qui marchent. »

**D. Le marché (faits relevés par la direction du développement)**

- Depuis 2025, des chaînes de terminaux de cuisson (pain cuit sur place à partir de pâtons surgelés, prix bas, horaires larges) ont ouvert près de 15 magasins du réseau.
- 20 magasins se sont inscrits seuls, sans en informer le franchiseur, sur des plateformes de livraison de repas, qui prélèvent une commission sur chaque vente ; les commandes y sont ressaisies à la main dans la caisse.
- Les clients interrogés en 2027 demandent surtout de pouvoir commander la veille, de retirer sans attendre et d'être reconnus comme clients fidèles dans tous les magasins.

### ANNEXE 1.3 – Qui décide du SI du réseau ? (note de M. Nicolas BERTHEVAL, responsable de la DSI, compte rendu du comité des franchisés et tableau de bord de la DSI, janvier 2028)

**A. Note du responsable de la DSI**

- **Les demandes** : en 2027, la DSI a reçu 90 demandes de nouveaux outils ou d'évolutions : 40 par les animateurs de secteur, 30 par la direction du marketing et 20 par des franchisés influents, qui appellent directement la présidente ou le responsable de la DSI. Aucune grille ne permet de les comparer ; la présidente tranche au cas par cas les plus visibles et la DSI traite les autres « selon la charge ».
- **La caisse commune** : elle a été choisie en 2023 par le comité de direction, sans consulter les franchisés. Les règles du réseau permettent au franchiseur d'imposer certains outils aux nouveaux magasins : tous les magasins ouverts depuis 2023 l'ont donc reçue ; les autres l'ont adoptée volontairement ou ont gardé leur caisse.
- **Les écrans d'affichage dynamique** : déployés en 2025 dans 90 magasins à la demande de la direction du marketing ; ils sont éteints dans 30 de ces magasins. Ceux qui fonctionnent restent allumés jour et nuit.
- **La redevance informatique** : depuis septembre 2027, 12 franchisés, à la tête de 20 magasins, refusent de payer la redevance informatique pour des outils « qu'on ne leur a pas demandés », en citant les écrans.
- **Les équipements des magasins** : caisses, tablettes et écrans sont achetés par les franchisés ; à l'échelle du réseau, personne ne connaît leur nombre ni leur âge : seuls les terminaux de caisse des 50 magasins à basculer ont été recensés, pour le projet de généralisation (annexe 1.5).
- **Le pilotage** : la DSI présente chaque mois au comité de direction le tableau ci-dessous ; il n'a jamais été présenté au comité des franchisés.

**B. Compte rendu de la réunion du comité des franchisés du 18 janvier 2028 (extraits)**

- Les membres regrettent de « découvrir les outils en même temps que la facture » et demandent à « peser sur les choix qui touchent les magasins ».
- Plusieurs franchisés se portent volontaires pour tester les nouveaux outils dans leurs magasins avant leur généralisation.
- Un membre relève que les fours connectés enregistrent chaque fournée, mais que « personne n'en fait rien ».
- M. GRESSOUD conclut : « Nous ne demandons pas de tout décider. Nous demandons de savoir qui décide, sur quels critères, et d'être entendus avant, pas après. »

**C. Tableau de bord mensuel de la DSI (décembre 2027)**

| Indicateur | Valeur de décembre 2027 |
|---|---|
| Disponibilité de l'extranet de commande | 98 % |
| Disponibilité de la caisse commune (mesurée par OPALDIS Logiciels) | 99,6 % |
| Tickets d'assistance reçus des magasins et du siège | 1 000 |
| Délai moyen de résolution d'un ticket | 2 jours |
| Projets en cours à la DSI | 9 |

Aucun indicateur ne porte sur la satisfaction des franchisés, sur les demandes reçues et leur traitement, sur les équipements des magasins, sur la formation des équipes aux outils ni sur la contribution des projets à « Orbanelle 2031 ».

### ANNEXE 1.4 – Comment un magasin commande (description du processus actuel et schéma des flux, établis par la DSI, février 2028)

**A. Le processus actuel**

1. **Estimer les besoins** : chaque jour, le chef boulanger ou le franchisé estime les quantités de farine et de produits à commander, de tête ou sur son propre tableur. Les ventes enregistrées par la caisse et les fournées enregistrées par les fours connectés ne sont pas utilisées.
2. **Commander la farine** : les 80 magasins servis par les Moulins de TERNAUVE commandent par l'extranet, qui envoie chaque commande au meunier sous la forme d'un fichier ; le meunier le recharge dans son propre logiciel. Les 40 magasins servis par la Minoterie GERBAUDEL commandent par courriel ou par téléphone : la minoterie n'est pas reliée à l'extranet.
3. **Commander les autres produits** : 12 des 30 fournisseurs référencés, dont les Moulins de TERNAUVE, sont accessibles par l'extranet ; pour les autres, le franchisé commande directement, par courriel, par téléphone ou sur le site du fournisseur.
4. **Réceptionner** : le franchisé contrôle la livraison avec le bon de livraison papier, puis met à jour à la main son tableur des stocks.
5. **Transmettre au cabinet comptable** : chaque mois, le franchisé envoie à son cabinet comptable les bons de livraison papier et son tableur des stocks ; le cabinet les rapproche à la main des factures des fournisseurs, car les désignations des articles diffèrent d'un document à l'autre ; les 85 franchisés travaillent avec 25 cabinets différents.

**B. Le schéma des flux**

| Flux | De → vers | Support | Remarque de la DSI |
|---|---|---|---|
| Ventes | caisse → siège | quotidien pour la caisse commune ; fichier mensuel pour les 50 autres magasins | aucun retour vers le magasin pour préparer les commandes |
| Fournées | four connecté → aucun | enregistrées dans le four | données inutilisées |
| Commande de farine | magasin → extranet → Moulins de TERNAUVE | fichier rechargé par le meunier | un même article porte trois codes différents : celui de l'extranet, celui du meunier et celui du tableur des stocks du magasin |
| Commande de farine | magasin → Minoterie GERBAUDEL | courriel, téléphone | aucune trace dans l'extranet ; les deux meuniers ne désignent pas les farines de la même façon |
| Commande des autres produits | magasin → extranet ou fournisseur | extranet pour 12 fournisseurs ; courriel, téléphone ou site pour les autres | catalogue de l'extranet mis à jour à la main par la DSI |
| Réception | fournisseur → magasin | bon de livraison papier | ressaisie dans le tableur des stocks |
| Livraisons et stocks | franchisé → cabinet comptable | bons de livraison papier, tableur | rapprochement manuel avec les factures par chacun des 25 cabinets |

**C. Quelques chiffres de 2027**

| Donnée | Valeur |
|---|---|
| Commandes passées par les magasins | environ 30 000, soit environ 250 par magasin |
| Part des commandes passées par l'extranet | 55 % |
| Livraisons comportant une erreur (produit, quantité) | 1 800, soit 6 % des commandes |
| Ruptures de farine ou d'un produit clé signalées par les animateurs de secteur | 900 |
| Temps passé par un franchisé aux commandes et aux ressaisies | environ 4 heures par semaine et par magasin |

M. BERTHEVAL ajoute : « L'extranet de 2012 ne sait pas échanger avec la caisse ni avec les meuniers autrement que par fichier. Chaque nouveau magasin, chaque nouveau fournisseur, c'est du travail à la main. »

### ANNEXE 1.5 – La négociation avec l'ESN SERVALDÈNE Numérique (proposition de l'ESN, points en suspens et notes de la DSI, février 2028)

**A. Le projet et le prestataire**

- **Objet** : généraliser la caisse commune d'OPALDIS Logiciels aux 50 magasins qui ne l'ont pas encore et aux futurs magasins, déployer la commande en ligne avec retrait dans les 120 magasins en la reliant à la caisse, reprendre les données des magasins, former les franchisés et leurs équipes, puis assister les magasins pendant trois ans.
- **Le prestataire** : SERVALDÈNE Numérique, ESN de 120 salariés, partenaire d'OPALDIS Logiciels depuis six ans ; elle est l'une des deux seules ESN partenaires de cet éditeur. ORBANELLE représenterait environ 20 % de son activité. Aucune procédure de choix d'un prestataire n'est à organiser : la présidente a retenu SERVALDÈNE Numérique en décembre 2027.
- **L'éditeur** : ORBANELLE est abonnée directement auprès d'OPALDIS Logiciels depuis 2023. L'éditeur publie quatre nouvelles versions de la caisse par an, qui s'imposent à tous ses clients. SERVALDÈNE Numérique n'a aucun engagement d'OPALDIS Logiciels sur la disponibilité de la caisse.

**B. La proposition de SERVALDÈNE Numérique et les points en suspens**

| Point | Proposition de SERVALDÈNE Numérique (janvier 2028) | Demande d'ORBANELLE | Note de la DSI |
|---|---|---|---|
| 1. Calendrier | 18 mois, en trois vagues de 15, 20 puis 15 magasins ; la commande en ligne dans les 120 magasins à la fin | 12 mois, pour équiper aussi les magasins qui ouvriront en 2028 | les franchisés refusent toute bascule entre mi-novembre et mi-janvier, période des fêtes |
| 2. Reprise des données | articles et prix seulement ; l'historique des ventes et les fichiers de clients restent « à la charge des franchisés » | reprise de deux ans d'historique des ventes de chaque magasin | sans historique, les magasins repartent de zéro pour estimer leurs besoins |
| 3. Formation | une demi-journée à distance par magasin | une journée sur place dans chaque magasin, à la bascule | les équipes commencent à 4 heures ; beaucoup n'ont jamais utilisé la caisse commune |
| 4. Niveau de service de la caisse | « meilleurs efforts », sans engagement chiffré, la caisse étant hébergée par l'éditeur | disponibilité de 99,5 % pendant les heures d'ouverture, de 6 h à 20 h, sept jours sur sept, soit au plus une demi-heure d'interruption environ par semaine | le samedi et le dimanche font 40 % des ventes de la semaine |
| 5. Assistance des magasins | du lundi au samedi, de 8 h à 18 h, sous-traitée à un centre d'appels | de 6 h à 20 h, sept jours sur sept, par des techniciens qui connaissent les magasins | les incidents de caisse surviennent surtout à l'ouverture et le dimanche |
| 6. Pénalités | plafonnées à 2 % de la facture mensuelle | plafonnées à 10 % | — |
| 7. Réversibilité | non prévue | restitution des données et des paramétrages, assistance au changement de prestataire | — |
| 8. Développements | le connecteur entre la caisse et la commande en ligne, développé pour ORBANELLE, reste la propriété de l'ESN | le connecteur appartient à ORBANELLE ou peut être repris par un autre prestataire | — |
| 9. Terminaux de caisse | remplacer les 150 terminaux recensés dans les 50 magasins | réutiliser les terminaux compatibles | selon la DSI, 100 de ces terminaux peuvent faire fonctionner la caisse commune |

**C. Notes de la DSI**

- « SERVALDÈNE Numérique est petite et nous serions un client très important pour elle : elle a besoin de ce contrat. Mais elle est l'une des deux seules ESN à bien connaître la caisse d'OPALDIS Logiciels, et une ESN étranglée par nos exigences ne nous servirait à rien. »
- « Tous les points ne se valent pas : les franchisés jugeront le projet sur la bascule de leur magasin et sur la caisse du dimanche matin. »
- « M. TRESSALVE et deux autres franchisés venus d'autres enseignes attendent de voir comment se passe la première vague. »
- Aucun chiffrage du projet n'est demandé ; aucune analyse juridique du contrat n'est attendue.

### ANNEXE 1.6 – Les recettes et les savoir-faire (constats de Mme Élodie MONTRIVEL, directrice des produits et de la formation, et témoignages, février 2028)

**A. Constats de la directrice des produits et de la formation**

- **Les fiches techniques** : le laboratoire de Calvagne tient 350 fiches techniques (recettes, temps de pousse, températures de cuisson, présentation en vitrine). Chacune est un fichier PDF, envoyé par courriel aux franchisés à chaque mise à jour. En janvier 2028, un contrôle dans 10 magasins a montré que 4 d'entre eux utilisaient une version périmée de la fiche du pain de tradition.
- **Les vidéos** : 120 vidéos de fabrication sont publiées sur une plateforme de vidéos grand public, en accès par lien ; les liens circulent hors du réseau.
- **La messagerie instantanée** : un groupe de messagerie instantanée de 300 membres, créé en 2022 par un franchisé, réunit des franchisés, des chefs boulangers et quelques salariés du siège ; personne ne le modère. On y trouve de bonnes astuces, mais aussi des conseils contraires aux fiches techniques.
- **L'intranet** : mis en service en 2015, il demande un ordinateur et un mot de passe partagé par magasin ; il reçoit environ 25 connexions par semaine.
- **Au fournil** : les boulangers n'ont pas d'ordinateur ; 30 magasins disposent d'une tablette partagée, posée au fournil.
- **Les nouveaux venus** : environ dix nouveaux franchisés par an d'ici 2031, après une formation initiale de six semaines, et environ 150 apprentis par an dans les magasins du réseau.

**B. Témoignages**

- **Un chef boulanger, vingt ans de métier** : « Ce que je sais faire, je l'ai appris en regardant les anciens. Je veux bien montrer, mais écrire une fiche, ce n'est pas mon métier. »
- **Une apprentie de première année** : « La nuit, quand une pâte ne lève pas, je cherche la vidéo sur mon téléphone, les mains pleines de farine. »
- **Mme Inès BOUVRANDE, franchisée** : « Dans le groupe de messagerie, j'ai reçu trois réponses différentes à la même question. Laquelle est la bonne ? »
- **Un franchisé de trois magasins** : « Mes astuces pour la viennoiserie, c'est ce qui me distingue du magasin de l'enseigne à dix kilomètres. Je ne vais pas les mettre en ligne. »
- **Un animateur de secteur** : « Quand un boulanger trouve une bonne idée, elle reste dans son fournil. Personne ne la valide, personne ne la diffuse. »

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Chaîne de valeur | notion de cours | décomposition des activités d'une organisation en activités principales et de soutien, pour repérer celles qui créent de la valeur ; le système d'information peut automatiser une activité, informer ceux qui la pilotent, relier les activités entre elles et avec les partenaires, ou transformer l'offre |
| Alignement stratégique du système d'information | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; elle se refait à chaque changement de stratégie et ne se réduit pas à un choix technique |
| Gouvernance du système d'information | notion de cours ; COBIT 2019 (ISACA) | ensemble des instances, des règles et des responsabilités par lesquelles la direction évalue les besoins, oriente les choix et surveille la performance et les risques du système d'information, en associant ses parties prenantes ; COBIT 2019 est un référentiel de gouvernance et de management du système d'information |
| Tableau de bord du système d'information | notion de cours | quelques indicateurs reliés aux objectifs, chacun défini par une formule, une source, une fréquence et une cible ; les dimensions environnementales, sociales et de gouvernance y sont intégrées, et non suivies à part |
| Processus métier | notion de cours | enchaînement d'activités, réalisées par plusieurs acteurs, qui produit un résultat attendu par un client interne ou externe ; son analyse repère les ressaisies, les ruptures et les activités sans valeur |
| Urbanisation et interopérabilité | notions de cours | l'urbanisation organise le système d'information en blocs faiblement couplés, reliés par des échanges maîtrisés et des référentiels de données uniques ; l'interopérabilité est la capacité de systèmes et d'organisations différents à échanger des informations et à les utiliser, au niveau technique, au niveau du sens des données et au niveau de l'organisation |
| Négociation avec un prestataire | notion de cours | préparer (besoins, priorités, rapport de forces, solution de repli), fixer pour chaque point un objectif et une limite au-delà de laquelle on ne signe pas, échanger des concessions, rendre exigible par écrit ce qui a été obtenu |
| Relation avec une ESN | notion de cours | convention de niveau de service (SLA) mesurable, pénalités, comités de suivi, clause d'audit, réversibilité ; le client reste responsable de ce qu'il externalise et doit garder la compétence pour piloter le prestataire |
| Gestion des connaissances | notions de cours | connaissances tacites (savoir-faire incorporé dans les personnes) et explicites (formalisées et transmissibles) ; GED, intranet, wiki, forum, vidéos et communautés de pratique ne servent que s'ils sont intégrés au travail, animés et appropriés ; la gestion des connaissances ne se réduit pas à la numérisation de documents |
| Règlement général sur la protection des données | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données des clients, notamment celles de la commande en ligne et du programme de fidélité, sont protégées ; un prestataire qui les traite pour le compte d'ORBANELLE agit sur ses instructions |

### Travail à faire

« Orbanelle 2031 » demande au système d'information du réseau d'accompagner quarante ouvertures, de faire passer la commande en ligne de 4 % à 15 % des ventes, d'aider les magasins à produire au plus près de la demande et de réduire l'empreinte du réseau. Or le système d'information s'arrête souvent à la porte du magasin, ses choix se font sans les franchisés, les commandes passent par des circuits multiples, le contrat de généralisation de la caisse commune reste à négocier et les savoir-faire circulent mal. Mme VERNOUILLAC vous demande de relier le système d'information à la chaîne de valeur du réseau et à son plan, de proposer une gouvernance partagée avec les franchisés, de rationaliser le processus de commande, de préparer la négociation avec SERVALDÈNE Numérique, puis d'organiser le partage des recettes et des savoir-faire. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – La chaîne de valeur du réseau et les orientations du système d'information (3,5 points)**

a) Après avoir présenté la chaîne de valeur, construisez, à partir de l'annexe 1.2, celle du réseau « Les Fournils d'Orbanelle », en distinguant les activités du franchiseur et celles des franchisés, puis montrez, pour trois de ces activités, où le système d'information crée aujourd'hui de la valeur ou pourrait en créer.

b) Après avoir défini l'alignement stratégique du système d'information et apprécié l'alignement actuel, proposez trois orientations du système d'information du réseau, chacune reliée à un objectif d'« Orbanelle 2031 », à une technologie ou à un usage à saisir et à l'attente d'un franchisé de l'annexe 1.2. Aucun chiffrage n'est demandé.

**1.2 – La gouvernance du système d'information du réseau et son tableau de bord (3 points)**

a) Après avoir défini la gouvernance du système d'information, proposez, à partir de l'annexe 1.3, une gouvernance du système d'information du réseau associant le franchiseur et les franchisés : les instances (composition, fréquence, rôle), les règles d'arbitrage des demandes, la place du comité des franchisés et un critère de durabilité à appliquer aux choix.

b) Relevez deux limites du tableau de bord actuel de la DSI, puis proposez un tableau de bord du système d'information du réseau de quatre indicateurs, dont au moins un environnemental, un social et un de gouvernance, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune mesure de l'empreinte environnementale n'est demandée.

**1.3 – Le processus de commande des magasins (2,5 points)**

a) Après avoir défini un processus métier, relevez, à partir de l'annexe 1.4, trois dysfonctionnements du processus de commande des magasins, avec l'effet de chacun, puis montrez le rôle que l'architecture du système d'information peut jouer dans sa rationalisation.

b) Après avoir défini l'interopérabilité, proposez une organisation des échanges entre les magasins, le franchiseur, les deux meuniers et les cabinets comptables des franchisés qui assure l'interopérabilité et la cohérence entre ces organisations. Aucun format ni aucun détail technique des échanges n'est demandé.

**1.4 – La négociation avec SERVALDÈNE Numérique (3 points)**

a) Présentez, à partir de l'annexe 1.5, la démarche de négociation à conduire avec SERVALDÈNE Numérique : sa préparation, vos objectifs et vos marges de négociation, puis les concessions possibles sur trois des points en suspens, en justifiant chacune.

b) Identifiez quatre risques opérationnels, financiers ou de dépendance du futur contrat, chacun appuyé sur un fait de l'annexe 1.5, et indiquez pour chacun comment le sécuriser dans la relation avec l'ESN. Aucune analyse juridique du contrat et aucun chiffrage du projet ne sont attendus.

**1.5 – Le partage des recettes et des savoir-faire (2 points)**

a) Après avoir défini la gestion des connaissances, proposez, à partir de l'annexe 1.6, l'intégration de trois outils de partage des recettes et des savoir-faire dans l'environnement du système d'information du réseau (GED, intranet, wiki, forum, vidéos), en précisant pour chacun son contenu, ses utilisateurs, son accès depuis le magasin et ses liens avec les autres applications. Aucun produit du marché n'est à nommer.

b) Proposez trois leviers d'appropriation adaptés à des boulangers peu équipés et à des franchisés réticents à partager leurs savoir-faire, chacun en réponse à un constat ou à un témoignage de l'annexe 1.6. La gestion des compétences n'est pas à traiter.
