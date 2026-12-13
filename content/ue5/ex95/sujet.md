# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 95

**DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES DES PRODUITS ET DES CLIENTS (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 32, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en octobre 2028. OLMIRÈNE est une société par actions simplifiée créée en 1986 à Ambrevent, une petite ville du sud-est de la France, et contrôlée par la famille de son fondateur ; elle a pris en 2022 la qualité de société à mission. Elle formule, fabrique et vend des cosmétiques d'origine naturelle (soins du visage et du corps, produits pour les cheveux) dans les pharmacies et les parapharmacies, dans les parfumeries et les grands magasins, sur son site marchand et, à l'export, par trois filiales de distribution et des distributeurs. En 2027, elle a réalisé un chiffre d'affaires de 340 M€ et employé 1 150 salariés. En avril 2028, elle a racheté la totalité du capital de PÉTALUNE, jeune marque de cosmétiques solides vendus surtout en ligne, dont les deux fondateurs sont restés à la tête. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « OLMIRÈNE 2032 », arrêté par la présidente en juin 2028 après avis du comité de mission, fixe quatre objectifs. Le premier est d'intégrer PÉTALUNE en préservant son agilité, pour faire du groupe une référence de la cosmétique naturelle. Le deuxième est de doubler les ventes en ligne directes et de développer l'export. Le troisième est de garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons. Le quatrième est de disposer d'un système d'information sûr, sobre et cohérent avec la mission de l'entreprise. Le système d'information d'OLMIRÈNE comprend un progiciel de gestion intégré installé en 2014 dans la salle informatique du siège, un logiciel de gestion des formules développé en interne en 2006, un logiciel de gestion de l'entrepôt, un site marchand et une application développés et maintenus par une agence web, un outil de gestion de la relation client qui porte le programme de fidélité, et de nombreux tableurs ; celui de PÉTALUNE repose entièrement sur des logiciels en ligne loués.

Vous êtes responsable de la gouvernance du système d'information du groupe depuis juin 2028, rattaché(e) au directeur général, M. Anselme FERRANDAC ; la présidente est Mme Bérangère DARVILLE et la directrice des systèmes d'information est Mme Gwenaëlle CARBOUNEL. Le directeur général vous confie trois travaux : orienter et gouverner le système d'information du groupe élargi (dossier 1) ; organiser, analyser et valoriser les données des produits et des clients (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information du groupe (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'OLMIRÈNE et chiffres clés

OLMIRÈNE est une société par actions simplifiée créée en 1986 à Ambrevent, petite ville du sud-est de la France, où se trouvent son siège, son usine, son laboratoire de formulation et son entrepôt. Elle est contrôlée par la famille DARVILLE, celle de son fondateur. Depuis 2022, elle est une société à mission : un comité de mission suit les engagements qu'elle s'est fixés et donne son avis sur ses grandes orientations. Elle vend à l'export par trois filiales de distribution, en Espagne, en Italie et au Canada, et par des distributeurs dans une trentaine de pays. En avril 2028, elle a racheté la totalité du capital de PÉTALUNE SAS, dont les deux fondateurs sont restés à la tête. L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**OLMIRÈNE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires | 340 M€ |
| Références vendues | environ 900 références (soins du visage et du corps, produits pour les cheveux) |
| Programme de fidélité « Cercle OLMIRÈNE » | 1,2 million de membres |
| Saisonnalité des ventes en ligne | les mois de novembre et de décembre font environ 35 % des ventes en ligne de l'année |
| Salariés au 31 décembre 2027 | 1 150, dont environ 520 dans l'usine et l'entrepôt et 90 à la recherche et à la formulation (dont 25 formulateurs) |
| Direction des systèmes d'information (DSI) | 36 personnes, au siège |
| Dépenses du système d'information | environ 8,5 M€, soit 2,5 % du chiffre d'affaires |

**Les canaux de vente et leur part du chiffre d'affaires de 2027**

| Canal | Part du chiffre d'affaires |
|---|---|
| Pharmacies et parapharmacies, en France | 40 % |
| Parfumeries et grands magasins, en France | 15 % |
| Vente en ligne directe (site marchand et application) | 17 % |
| Export (trois filiales de distribution et distributeurs) | 28 % |

**PÉTALUNE en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Création et activité | SAS créée en 2019 ; cosmétiques solides (shampoings, savons, soins), fabriqués dans son atelier |
| Dirigeants | ses deux fondateurs : Mme Albane TRÉVISOL, présidente, et M. Nathan COURBEYRE, directeur général |
| Salariés | 70 |
| Chiffre d'affaires | 24 M€, dont 75 % en ligne (site propre et places de marché) |
| Références vendues | environ 120 références |

**L'organisation du groupe (octobre 2028)**

| Fonction | Titulaire et périmètre |
|---|---|
| Présidence | Mme Bérangère DARVILLE, présidente d'OLMIRÈNE |
| Direction générale | M. Anselme FERRANDAC, directeur général ; il réunit chaque mois le comité de direction, composé de lui-même, des six directeurs ci-dessous et de la directrice des systèmes d'information |
| Direction du marketing | M. Rodolphe QUERBANE : marque OLMIRÈNE, programme de fidélité |
| Direction du commerce en ligne | Mme Solveig MARQUENTIN : site marchand et application d'OLMIRÈNE |
| Direction de l'export | M. Damien ORSELLAC : trois filiales de distribution et distributeurs |
| Direction industrielle | M. Jérôme PALUSSIÈRE : achats, usine et entrepôt |
| Direction de la recherche et de la formulation | Mme Clotilde ARMANGEAT : laboratoire de formulation |
| Direction administrative et financière | M. Bertrand SAURVELLE : finance et comptabilité |
| Direction des systèmes d'information | Mme Gwenaëlle CARBOUNEL, rattachée au directeur général |
| Gouvernance du système d'information du groupe | vous, depuis juin 2028, rattaché(e) au directeur général |
| PÉTALUNE | Mme Albane TRÉVISOL et M. Nathan COURBEYRE, qui la dirigent |
| Comité de mission | présidé par Mme Danièle GIRVELLE, personnalité extérieure |

**Les deux systèmes d'information en quelques lignes**

- **OLMIRÈNE** : un progiciel de gestion intégré (PGI) d'un éditeur spécialisé, installé en 2014 dans la salle informatique du siège (achats, production, ventes, comptabilité) ; un logiciel de gestion des formules développé en interne en 2006 ; un logiciel de gestion de l'entrepôt ; un site marchand et une application développés et maintenus par l'agence web CORALVIS ; un outil de gestion de la relation client qui porte le programme de fidélité « Cercle OLMIRÈNE » ; de nombreux tableurs, dont les fiches des produits. Le schéma directeur du système d'information 2024-2028 arrive à échéance.
- **PÉTALUNE** : uniquement des logiciels en ligne loués : une plateforme de commerce en ligne, un logiciel de gestion commerciale et des stocks, un logiciel de comptabilité et une messagerie.

**Le plan « OLMIRÈNE 2032 » (juin 2028)**

1. Intégrer PÉTALUNE en préservant son agilité, pour faire du groupe une référence de la cosmétique naturelle.
2. Doubler les ventes en ligne directes et développer l'export.
3. Garantir l'origine des ingrédients naturels et l'authenticité des produits face aux contrefaçons.
4. Disposer d'un système d'information sûr, sobre et cohérent avec la mission de l'entreprise.

### ANNEXE 2.1 – Les données des produits des deux marques (note de M. Rodolphe QUERBANE, directeur du marketing, extraits et propositions, septembre 2028)

**A. Note du directeur du marketing**

- **Où sont les fiches des produits** : les fiches des 900 références d'OLMIRÈNE sont tenues dans des tableurs : un par gamme (visage, corps, cheveux) au marketing, puis un par pays dans chacune des trois filiales et chez une dizaine de distributeurs, qui traduisent et adaptent eux-mêmes les fiches. On compte environ 60 tableurs ; personne ne sait lequel fait foi.
- **Les applications** : le PGI ne contient que les données de gestion (code article, libellé court, prix de vente aux pharmacies, unité, poids). Le site marchand a sa propre base de produits, que l'équipe du commerce en ligne remplit à la main à partir des tableurs du marketing. Les visuels sont rangés dans un dossier partagé : environ 15 000 fichiers, avec plusieurs versions d'un même visuel. Les 120 références de PÉTALUNE sont décrites dans sa plateforme de commerce en ligne louée, avec ses propres codes ; elles n'existent pas dans le PGI.
- **Les codes** : un même produit peut porter jusqu'à quatre codes : celui du PGI, celui du site, celui de chaque filiale ou distributeur et, pour un produit vendu sur une place de marché, l'identifiant imposé par celle-ci.
- **Un contrôle de 100 fiches tirées au hasard (août 2028)** : 35 présentent au moins une différence entre le tableur du marketing, le PGI, le site et le fichier d'une filiale ou d'un distributeur (libellé, contenance, liste des ingrédients, prix public conseillé, visuel, mention de composition) ; sur 12 d'entre elles, le site affiche une liste des ingrédients qui n'est plus celle de la formule en vigueur.
- **Les places de marché** : PÉTALUNE vend sur quatre places de marché, qui exigent chacune une fiche produit à leur format (caractéristiques, photographies, code-barres) ; l'équipe de PÉTALUNE les remplit à la main. En 2027, une place de marché a suspendu 30 fiches de PÉTALUNE pour données incomplètes. OLMIRÈNE veut y vendre à son tour une partie de ses références pour doubler ses ventes en ligne.
- **Les lancements** : il faut en moyenne 6 semaines pour qu'un nouveau produit soit décrit de façon complète dans tous les canaux ; les deux marques prévoient une trentaine de lancements par an.

**B. Extrait : un même produit dans quatre fichiers (septembre 2028)**

| Donnée | Tableur du marketing (gamme visage) | PGI | Site marchand | Fichier de la filiale espagnole |
|---|---|---|---|---|
| Code | V-118 | 104512 | CC-CAL-50 | ES-2231 |
| Libellé | Crème confort au calendula 50 ml | CR CONF CALEND 50ML | Crème confort calendula – 50 ml | Crema confort caléndula |
| Contenance | 50 ml | 50 ml | 50 ml | 40 ml (ancienne contenance) |
| Liste des ingrédients | formule de mars 2027 | absente | formule de 2025 | formule de 2023 |
| Visuel | nouveau flacon | absent | ancien flacon | ancien flacon |
| Mention de composition | « 98 % d'ingrédients d'origine naturelle » | absente | « 99 % d'ingrédients d'origine naturelle » | « 97 % de ingredientes de origen natural » |

**C. Trois propositions reçues**

- **Proposition de Mme Gwenaëlle CARBOUNEL, directrice des systèmes d'information : un référentiel de données maîtres des produits**, commun aux deux marques. Chaque produit y serait décrit une seule fois, sous un code unique du groupe (avec la correspondance des anciens codes) : libellés et descriptions par langue, contenance, liste des ingrédients de la formule en vigueur, visuels validés, prix publics conseillés par pays, code-barres. Chaque fiche serait validée par les directions concernées avant d'être diffusée automatiquement au PGI, au site marchand, à la plateforme de PÉTALUNE, aux filiales, aux distributeurs et aux places de marché. Durée annoncée : un an.
- **Proposition du responsable de l'équipe décisionnelle de la DSI : un entrepôt de données du groupe**, chargé chaque nuit des ventes, des stocks et des fiches produits de toutes les sources, pour produire des tableaux de bord par produit, par canal et par pays. « Il réglera tout, puisque toutes les données seront enfin au même endroit. »
- **Proposition de l'agence web CORALVIS : un lac de données**, hébergé par l'agence, où seraient versés tels quels les tableurs, les visuels, les fiches des places de marché, les avis des clients et les journaux de navigation du site, « pour les exploiter plus tard, selon les besoins ».

M. Anselme FERRANDAC, directeur général : « Je veux qu'un produit soit décrit de la même façon partout, et pouvoir suivre les ventes du groupe par produit. »

### ANNEXE 2.2 – Les échanges avec les clients professionnels (note de M. Damien ORSELLAC, directeur de l'export, et de Mme Nadège BRUSSIÈRE, responsable de l'administration des ventes, septembre 2028)

**A. Les commandes des clients professionnels d'OLMIRÈNE en 2027 (ordres de grandeur)**

| Clients | Part du chiffre d'affaires | Réception des commandes | Commandes par an | Part des commandes ressaisies dans le PGI |
|---|---|---|---|---|
| Pharmacies et parapharmacies, par quatre grossistes répartiteurs | 24 % | un fichier tableur par grossiste, envoyé par courriel, chacun à son format et avec ses propres codes produits | 12 000 | 100 % |
| Pharmacies et parapharmacies, en direct | 16 % | bons de commande remplis par les délégués commerciaux et envoyés par courriel ; appels téléphoniques | 30 000 | 100 % |
| Parfumeries et grands magasins | 15 % | échange de données informatisé (EDI) avec les deux principales enseignes ; courriel pour les autres | 6 000 | 40 % |
| Trois filiales de distribution | 14 % | un tableur mensuel par filiale | 600 | 100 % |
| Distributeurs (une trentaine de pays) | 14 % | tableurs, PDF ou courriels, dans leur langue et avec leurs codes | 1 400 | 100 % |
| **Ensemble** | **83 %** (le reste est la vente en ligne directe) | | **50 000** | **environ 9 commandes sur 10** |

**B. Les constats**

- **La ressaisie** : l'administration des ventes compte 18 personnes, dont une dizaine consacrent l'essentiel de leur temps à ressaisir des commandes. Environ 3 % des commandes ressaisies comportent une erreur (référence, quantité ou prix), qui donne lieu à une réclamation, à un avoir ou à un renvoi de marchandise.
- **Les délais** : une commande ressaisie est enregistrée un à deux jours ouvrés après sa réception ; une commande reçue par EDI l'est en quelques minutes.
- **Les distributeurs étrangers** demandent les fiches produits à jour et les stocks disponibles ; ils reçoivent chaque mois un tableur, souvent dépassé dès sa réception. Les plus grands demandent à échanger les commandes et les factures avec leur propre système.
- **Les places de marché de PÉTALUNE** imposent chacune leur interface de programmation (API) et leur format de fiche produit et de commande. Les commandes sont récupérées automatiquement par la plateforme de commerce en ligne de PÉTALUNE, mais les stocks y sont mis à jour à la main deux fois par jour : en décembre 2027, 400 commandes ont été acceptées sur des produits déjà épuisés.
- **Les factures** : depuis le 1er septembre 2026, OLMIRÈNE émet ses factures à ses clients professionnels établis en France sous une forme électronique structurée, transmise par une plateforme agréée, et reçoit de la même façon les factures de ses fournisseurs français. Les factures adressées aux filiales et aux distributeurs étrangers partent en PDF par courriel ; plusieurs distributeurs les ressaisissent dans leur propre logiciel.

**C. Les positions**

- **M. Damien ORSELLAC** : « Nos distributeurs veulent nos fiches et nos stocks sans attendre un tableur mensuel. Pour l'export, c'est une condition pour grandir. »
- **Mme Nadège BRUSSIÈRE** : « Nos factures partent déjà en France sous une forme que les logiciels de nos clients lisent directement : pourquoi les commandes arrivent-elles encore par courriel ? »
- **Mme Gwenaëlle CARBOUNEL** : « Je ne veux pas construire une interface différente pour chaque client. »

### ANNEXE 2.3 – Avis des clients, retours et ruptures de stock (note de Mme Solveig MARQUENTIN, directrice du commerce en ligne, et tableaux tirés du site marchand, de la plateforme de PÉTALUNE et du logiciel de gestion de l'entrepôt, septembre 2028)

**A. Les avis, les retours et les ruptures par gamme (ventes en ligne directes, chiffres arrondis)**

Le nouveau flacon (verre allégé et pompe sans air) a remplacé l'ancien en mars 2027 sur la seule gamme visage d'OLMIRÈNE ; les gammes corps et cheveux gardent leurs flacons ; les produits solides de PÉTALUNE sont vendus en étui de carton, sans flacon. Un avis négatif est un avis noté 1 ou 2 sur 5. Les parts et les notes sont données ; aucun calcul n'est nécessaire.

| Gamme | Année | Avis publiés | Note moyenne (sur 5) | Part des avis négatifs | Taux de retour des commandes | Références en rupture sur le site au moins un jour en novembre-décembre | Durée moyenne d'une rupture |
|---|---|---|---|---|---|---|---|
| OLMIRÈNE visage | 2026 | 8 000 | 4,5 | 6 % | 3 % | 8 | 4 jours |
| OLMIRÈNE visage | 2027 | 9 000 | 4,2 | 11 % | 4 % | 20 | 9 jours |
| OLMIRÈNE corps | 2026 | 5 000 | 4,5 | 5 % | 2 % | 6 | 4 jours |
| OLMIRÈNE corps | 2027 | 6 000 | 4,3 | 9 % | 2 % | 15 | 8 jours |
| OLMIRÈNE cheveux | 2026 | 4 000 | 4,4 | 7 % | 3 % | 5 | 3 jours |
| OLMIRÈNE cheveux | 2027 | 5 000 | 4,2 | 11 % | 3 % | 14 | 8 jours |
| PÉTALUNE (produits solides) | 2026 | 6 000 | 4,7 | 4 % | 1 % | 3 | 3 jours |
| PÉTALUNE (produits solides) | 2027 | 8 000 | 4,4 | 9 % | 2 % | 10 | 7 jours |

**B. Les motifs des avis négatifs en 2027 (part des avis négatifs de chaque gamme)**

| Gamme | Texture | Flacon | Délai de livraison | Produit indisponible | Autres | Total |
|---|---|---|---|---|---|---|
| OLMIRÈNE visage | 15 % | 20 % | 30 % | 25 % | 10 % | 100 % |
| OLMIRÈNE corps | 15 % | 5 % | 40 % | 30 % | 10 % | 100 % |
| OLMIRÈNE cheveux | 20 % | 5 % | 35 % | 30 % | 10 % | 100 % |
| PÉTALUNE (produits solides) | 20 % | — | 40 % | 30 % | 10 % | 100 % |

En 2026, les motifs « délai de livraison » et « produit indisponible » réunissaient environ 35 % des avis négatifs de l'ensemble des gammes. En 2027, 60 % des avis négatifs ont été publiés en novembre et décembre, mois qui font environ 35 % des ventes en ligne de l'année. Sur la gamme visage, les retours pour « pompe qui ne fonctionne pas », presque inexistants en 2026, représentent environ un retour sur quatre en 2027.

**C. Note de la directrice du commerce en ligne**

- **Les prévisions** : les ventes en ligne de novembre et décembre sont prévues par le marketing dans un tableur, en ajoutant 10 % aux ventes de la même période de l'année précédente, référence par référence, sans tenir compte des promotions, des lancements ni des ventes perdues pendant les ruptures. L'usine arrête ses plans de fabrication 10 semaines à l'avance.
- **Les données disponibles** : l'historique des ventes en ligne par référence et par jour depuis 2021 (site marchand) et depuis 2023 (PÉTALUNE) ; le calendrier des promotions et des lancements, dans les tableurs du marketing ; les stocks de chaque jour, dans le logiciel de gestion de l'entrepôt ; les délais de fabrication et d'approvisionnement des ingrédients, dans le PGI ; la fréquentation du site, les mises au panier et les paniers abandonnés ; les avis des clients. Ces sources n'utilisent pas les mêmes codes produits (annexe 2.1).
- **Le souhait** : « Je veux savoir dès septembre quelles références risquent de manquer en novembre et décembre, pour que l'usine les fabrique à temps. Pour la fin de 2028, il est déjà tard ; pour 2029, je veux une méthode. »

**D. Les positions**

- **M. Rodolphe QUERBANE, directeur du marketing** : « Les avis négatifs viennent du nouveau flacon. Revenons à l'ancien dès novembre, avant les fêtes. »
- **M. Jérôme PALUSSIÈRE, directeur industriel** : « Revenir à l'ancien flacon demanderait trois mois et occuperait une ligne de conditionnement en pleine période des fêtes. »

### ANNEXE 2.4 – Une offre sur les données du programme de fidélité (proposition de TRAMÉLIS Médias, note de Mme Ophélie RANSAVET, déléguée à la protection des données, et positions, septembre 2028)

**A. La proposition de TRAMÉLIS Médias, régie publicitaire**

- TRAMÉLIS Médias propose de recevoir chaque mois le fichier des 1,2 million de membres du Cercle OLMIRÈNE : tranche d'âge, code postal, adresse électronique transformée en code, historique des achats (produits, dates, montants, canaux), préférences déclarées (textures, parfums, gammes) et réactions aux offres reçues.
- Elle en tirerait des profils pour cibler, sur les sites de son réseau, les publicités d'annonceurs tiers (mode, alimentation, voyages, autres marques de beauté). « Les données sont anonymes, puisque les adresses sont transformées en codes. »
- En contrepartie, elle verserait 900 k€ par an pendant trois ans, avec une exclusivité : OLMIRÈNE ne pourrait proposer ces données à aucune autre régie.

**B. L'alternative : un programme commun avec VERLANDINE**

VERLANDINE, chaîne de 150 parapharmacies en France, propose un programme de fidélité commun : les membres qui le choisiraient, par une adhésion distincte, cumuleraient leurs points chez les deux partenaires. Chaque partenaire ne recevrait, pour ces seuls membres, que le total de leurs achats chez l'autre par gamme et par trimestre. Aucun paiement n'est prévu ; VERLANDINE référencerait en outre les produits de PÉTALUNE dans ses 150 magasins.

**C. Note de la déléguée à la protection des données**

- Le Cercle OLMIRÈNE a été créé en 2016. À leur adhésion, les membres ont accepté que leurs données servent « à gérer leurs points et à recevoir les offres d'OLMIRÈNE » ; aucune transmission à des tiers ne leur a été annoncée. Le registre des traitements décrit le programme de fidélité avec cette seule finalité.
- « Une adresse transformée en code permet toujours de reconnaître une personne quand on dispose de la même adresse. L'autorité de contrôle rappelle qu'on ne cède pas la propriété de ses données personnelles. Toute nouvelle utilisation des données du Cercle doit m'être soumise avant d'être décidée. »

**D. Les positions**

- **M. Bertrand SAURVELLE, directeur administratif et financier** : « 900 k€ par an, sans aucun coût : c'est une recette inespérée. »
- **M. Rodolphe QUERBANE, directeur du marketing** : « Nos membres nous font confiance. S'ils reçoivent des publicités de voyages parce qu'ils ont acheté une crème, nous les perdrons. »
- **Mme Albane TRÉVISOL, présidente de PÉTALUNE** : « Être présents dans 150 parapharmacies nous ouvrirait une clientèle que nous n'atteignons pas en ligne. »
- **Mme Danièle GIRVELLE, présidente du comité de mission** : « Notre mission parle de prendre soin des personnes. Le comité de mission souhaite être consulté avant toute décision sur les données des membres. »

### ANNEXE 2.5 – Les coûts du système d'information et leur répartition (note de M. Bertrand SAURVELLE, directeur administratif et financier, septembre 2028)

**A. Les dépenses du système d'information d'OLMIRÈNE en 2027 (en milliers d'euros, sommes rondes)**

| Nature | Montant |
|---|---|
| Personnel de la DSI (36 personnes) | 3 000 |
| Licences et abonnements | 1 800 |
| Prestations (agence web, maintenance du PGI, conseil) | 2 000 |
| Matériel (postes de travail, serveurs, réseau) | 1 000 |
| Hébergement et télécommunications | 700 |
| **Total** | **8 500** |

- Environ 85 % de ces dépenses servent à faire fonctionner l'existant et 15 % aux projets.
- Les abonnements souscrits directement par PÉTALUNE (environ 300 k€ par an) et par la filiale canadienne (environ 50 k€ par an) ne figurent pas dans ces dépenses.
- Les dépenses du système d'information représentent 2,5 % du chiffre d'affaires d'OLMIRÈNE. Repère sectoriel (valeur pédagogique fictive) : 3,5 % du chiffre d'affaires pour des fabricants de cosmétiques de taille comparable.

**B. La répartition décidée en mai 2028**

Depuis mai 2028, les dépenses du système d'information sont réparties entre les entités du groupe au prorata de leur part dans le chiffre d'affaires cumulé du groupe en 2027 ; les quotes-parts des filiales et de PÉTALUNE leur sont facturées chaque trimestre.

| Entité | Clé de répartition | Quote-part annuelle (k€) |
|---|---|---|
| OLMIRÈNE (siège, usine, entrepôt, ventes en France et aux distributeurs) | 80 % | 6 800 (non facturée) |
| Filiale espagnole | 6 % | 510 |
| Filiale italienne | 4 % | 340 |
| Filiale canadienne | 4 % | 340 |
| PÉTALUNE | 6 % | 510 |
| **Total** | **100 %** | **8 500** |

**C. Quelques mesures de l'usage du système d'information (janvier à septembre 2028)**

| Entité | Utilisateurs du PGI | Demandes d'assistance traitées par la DSI | Comptes (postes et messageries) gérés par la DSI | Commandes passées sur le site marchand d'OLMIRÈNE |
|---|---|---|---|---|
| OLMIRÈNE (siège, usine, entrepôt) | 600 | 7 200 | 1 150 | 560 000 |
| Filiale espagnole | 40 | 450 | 45 | 25 000 |
| Filiale italienne | 30 | 250 | 35 | 15 000 |
| Filiale canadienne | 5 | 100 | 25 | 0 (site non ouvert au Canada) |
| PÉTALUNE | 0 | 300 | 70 | 0 |
| **Total** | **675** | **8 300** | **1 325** | **600 000** |

Pour PÉTALUNE, entrée dans le groupe en avril 2028, les mesures portent sur mai à septembre 2028.

**D. Les positions**

- **M. Nathan COURBEYRE, directeur général de PÉTALUNE** : « Nous payons 510 k€ par an pour un PGI que nous n'utilisons pas, en plus de nos propres abonnements. »
- **La directrice de la filiale canadienne** : « Notre chiffre d'affaires augmente, donc notre facture aussi, alors que nous utilisons de moins en moins le PGI. »
- **Mme Gwenaëlle CARBOUNEL** : « La DSI est vue comme une dépense dont personne ne comprend la facture. Je voudrais présenter ce que nous fournissons, service par service. »
- **M. Bertrand SAURVELLE** : « Le chiffre d'affaires est la seule clé simple et incontestable. »
- **M. Anselme FERRANDAC** : « Avec 2,5 % du chiffre d'affaires, nous dépensons moins que le secteur : est-ce une bonne nouvelle ? »

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont traitées de façon loyale et transparente, limitées à ce qui est nécessaire (minimisation) et protégées ; le responsable du traitement tient un registre de ses traitements ; le délégué à la protection des données le conseille et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Anonymisation | autorité de contrôle française, « L'anonymisation de données personnelles », 19 mai 2020 | des données anonymisées ne permettent plus, de façon irréversible, de reconnaître une personne ; des données pseudonymisées (un nom ou une adresse remplacés par un code) restent des données personnelles |
| Monétisation des données | autorité de contrôle française, « Monétisation des données personnelles : combien valent nos données ? », 17 novembre 2025 | céder un droit de propriété sur ses données personnelles n'est pas possible dans le cadre légal actuel, et l'on ne renonce pas à ses droits sur ses données ; selon un sondage qu'elle présente, environ un tiers des personnes refusent de vendre leurs données, quel qu'en soit le prix |
| Facturation électronique | généralisation de la facturation électronique entre entreprises établies en France (loi de finances pour 2024) | réception des factures électroniques par toutes les entreprises et émission par les grandes entreprises et les entreprises de taille intermédiaire depuis le 1er septembre 2026 ; émission par les PME et les micro-entreprises à compter du 1er septembre 2027 ; formats structurés Factur-X, UBL et CII |
| Plateformes de facturation | plateformes agréées par l'administration fiscale ; portail public de facturation | les factures électroniques sont transmises par des plateformes agréées ; le portail public tient l'annuaire des entreprises et concentre les données transmises à l'administration |

### Travail à faire

« OLMIRÈNE 2032 » veut intégrer PÉTALUNE, doubler les ventes en ligne directes et développer l'export. Or un même produit est décrit différemment selon les fichiers et porte plusieurs codes, neuf commandes professionnelles sur dix sont ressaisies, les avis négatifs et les ruptures de stock de la fin d'année progressent sans que leurs causes soient établies, une régie publicitaire propose d'acheter les données des membres du Cercle OLMIRÈNE, et les filiales et PÉTALUNE contestent la répartition des coûts du système d'information. M. FERRANDAC vous demande d'organiser, d'analyser et de valoriser les données des produits et des clients. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les données des produits (2,5 points)**

Comparez, à partir de l'annexe 2.1, les trois architectures orientées données proposées (référentiel de données maîtres, entrepôt de données, lac de données) selon trois critères : leur finalité, leur effet sur les incohérences des fiches produits et leurs conditions de réussite. Recommandez ensuite l'architecture adaptée aux données des produits des deux marques, en précisant trois conditions de sa réussite. Aucun modèle de données, aucun dictionnaire de données et aucun chiffrage ne sont attendus.

**2.2 – Les échanges avec les clients professionnels (2 points)**

Analysez, à partir des annexes 2.2 et 2.6, deux limites de l'organisation actuelle des échanges avec les clients professionnels, puis proposez l'organisation cible des échanges avec les pharmacies et leurs grossistes répartiteurs, les distributeurs et les places de marché, en présentant le rôle des interfaces de programmation (API) et des formats ouverts et normalisés, sur le plan technique et sur le plan organisationnel. Aucun détail technique des échanges et aucune analyse juridique de la facturation électronique ne sont attendus.

**2.3 – Les avis des clients et les ruptures de stock (4,5 points)**

a) Tirez des tableaux de l'annexe 2.3 trois constats, chacun fondé sur le rapprochement d'au moins deux informations, appréciez l'affirmation de M. QUERBANE, puis indiquez ce que ces constats changent pour les décisions de la fin d'année 2028. Aucun calcul statistique n'est attendu.

b) Après avoir distingué les analyses descriptive, exploratoire et prédictive, recommandez celle qui permettra d'anticiper les ruptures de stock en ligne de la fin d'année, en précisant les données nécessaires et deux limites de cette méthode. Aucun développement d'apprentissage automatique n'est attendu.

**2.4 – Les données du Cercle OLMIRÈNE (2 points)**

Appréciez, à partir des annexes 2.4 et 2.6, l'offre de TRAMÉLIS Médias et le programme commun proposé par VERLANDINE au regard des enjeux de la monétisation des données (modèle économique, valeur, risques, éthique) et des principes du RGPD, puis recommandez la réponse à donner à chacune, avec ses conditions. Aucune analyse juridique n'est attendue.

**2.5 – Les coûts du système d'information et leur refacturation (2 points)**

Après avoir présenté les fondamentaux du contrôle de gestion appliqué au système d'information (centre de coûts et centre de services, refacturation interne, inducteurs), appréciez, à partir de l'annexe 2.5, la répartition actuelle des coûts du système d'information, proposez une refacturation interne fondée sur trois inducteurs, puis interprétez le ratio des dépenses du système d'information rapportées au chiffre d'affaires. Aucun montant n'est à calculer ; aucune analyse d'écarts, aucun prix de cession interne et aucune règle comptable ne sont attendus.
