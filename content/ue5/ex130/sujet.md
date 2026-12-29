# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 130

**DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 44, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2029. Le groupe CLAIRVESSE assure la propreté de bureaux, de commerces, de sites industriels, d'établissements d'enseignement et de gares, ainsi que des services aux occupants de ces bâtiments (accueil, petite maintenance). Sa société de tête, CLAIRVESSE SA, est une société anonyme à conseil d'administration non cotée, fondée en 1974, dont le siège est à Miraubès, une ville moyenne du sud-ouest de la France ; elle est détenue à 62 % par la famille fondatrice et à 38 % par ses salariés au travers d'un fonds commun de placement d'entreprise, et elle est devenue société à mission en 2023. Le groupe compte seize agences réparties entre quatre directions régionales et intervient sur 5 800 sites pour 2 300 clients. En 2028, son chiffre d'affaires a atteint 430 M€, dont 370 M€ pour la propreté et 60 M€ pour les services aux occupants. Il emploie 11 000 salariés, dont 9 900 agents qui travaillent sur les sites des clients, souvent à temps partiel. Depuis l'exercice 2026, il publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS). Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « CLAIRVESSE 2032 », adopté par le conseil d'administration en 2027, fixe quatre objectifs : proposer à tous les grands clients un nettoyage à la demande, ajusté à l'usage réel des locaux ; rendre les métiers des agents plus attractifs ; fiabiliser et sécuriser le système d'information ; tenir les engagements de la mission, notamment réduire l'usage de l'eau et des produits chimiques. Le système d'information du groupe comprend un progiciel de gestion intégré (devis, contrats, facturation, comptabilité), un logiciel de planification des interventions et de paie utilisé en ligne, une application de pointage que les agents installent sur leur téléphone personnel, un portail des clients (bons d'intervention, réclamations, contrôles de qualité), des capteurs de fréquentation installés en 2028 chez quarante clients pilotes, deux outils de planification propres à des directions régionales et de nombreux tableurs. Le service des systèmes d'information du siège compte vingt-deux personnes, et neuf correspondants informatiques travaillent dans les directions régionales ; les dépenses du système d'information se sont élevées à environ 5,6 M€ en 2028.

Vous êtes le directeur général adjoint (la directrice générale adjointe) chargé(e) des fonctions support, recruté(e) en septembre 2028 et rattaché(e) à la présidente-directrice générale, Mme Nathalie FERVALOUX ; le directeur des systèmes d'information du groupe, M. Olivier QUERVANIL, vous est rattaché depuis janvier 2029. La présidente vous confie trois travaux : orienter, organiser et faire évoluer le système d'information (dossier 1) ; organiser, gouverner et restituer les données et le pilotage du SI (dossier 2) ; auditer, sécuriser et fiabiliser le système d'information et ses données de durabilité (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du groupe CLAIRVESSE et chiffres clés

Le groupe CLAIRVESSE assure la propreté de bureaux, de commerces, de sites industriels, d'établissements d'enseignement et de gares, ainsi que des services aux occupants de ces bâtiments (accueil, petite maintenance). Sa société de tête, CLAIRVESSE SA, est une société anonyme à conseil d'administration non cotée, fondée en 1974 ; son siège est à Miraubès, une ville moyenne du sud-ouest de la France. Son capital est détenu à 62 % par la famille fondatrice et à 38 % par les salariés, au travers d'un fonds commun de placement d'entreprise. Elle est devenue société à mission en 2023. Le groupe est dirigé par Mme Nathalie FERVALOUX, présidente-directrice générale ; M. Olivier QUERVANIL est le directeur des systèmes d'information du groupe. L'exercice correspond à l'année civile : l'exercice 2028 est le dernier exercice clos.

**CLAIRVESSE en quelques chiffres (2028)**

| Donnée | Valeur |
|---|---|
| Activités | propreté (bureaux, commerces, sites industriels, établissements d'enseignement, gares) ; services aux occupants (accueil, petite maintenance) |
| Agences | 16, réparties entre 4 directions régionales |
| Sites des clients | 5 800, dont aucun établissement de santé |
| Clients | 2 300, dont 40 clients pilotes équipés de capteurs de fréquentation depuis 2028 |
| Chiffre d'affaires | 430 M€, dont propreté 370 M€ et services aux occupants 60 M€ |
| Salariés | 11 000, dont 9 900 agents qui travaillent sur les sites des clients, souvent à temps partiel |
| Service des systèmes d'information du siège | 22 personnes |
| Correspondants informatiques dans les directions régionales | 9 |
| Dépenses du système d'information | environ 5,6 M€ |

**Le système d'information en quelques lignes**

- un progiciel de gestion intégré (PGI) : devis, contrats, facturation, comptabilité ;
- un logiciel de planification des interventions et de paie, utilisé en ligne, fourni par l'éditeur HORVELIA ;
- une application de pointage que les agents installent sur leur téléphone personnel ;
- un portail des clients : bons d'intervention, réclamations, contrôles de qualité ;
- des capteurs de fréquentation installés en 2028 chez quarante clients pilotes ;
- deux outils de planification propres à des directions régionales ;
- de nombreux tableurs.

**Le plan « CLAIRVESSE 2032 » (2027)**

1. Proposer à tous les grands clients un nettoyage à la demande, ajusté à l'usage réel des locaux.
2. Rendre les métiers des agents plus attractifs.
3. Fiabiliser et sécuriser le système d'information.
4. Tenir les engagements de la mission, notamment réduire l'usage de l'eau et des produits chimiques.

**La durabilité**

Depuis l'exercice 2026, le groupe publie volontairement un état de durabilité conforme aux normes européennes d'information en matière de durabilité (ESRS).

### ANNEXE 1.2 – La mission, le plan et trois technologies (extraits des statuts et du rapport du comité de mission, note de Mme Nathalie FERVALOUX, avril 2029)

**A. La raison d'être et les engagements de la mission (statuts, 2023)**

Raison d'être : « Rendre sains et accueillants les lieux où l'on vit, travaille et voyage, en prenant soin des personnes qui les entretiennent et des ressources qu'ils consomment. »

| Engagement | Contenu |
|---|---|
| 1. Préserver les ressources | réduire la consommation d'eau et de produits chimiques des prestations |
| 2. Améliorer la qualité de l'emploi des agents | des horaires plus lisibles et plus stables, des tâches moins pénibles, une meilleure compréhension des consignes, une reconnaissance du métier |
| 3. Rendre compte aux clients | rendre compte à chaque client de l'impact de ses prestations (eau, produits, qualité du service) |

**B. Remarque du comité de mission (rapport sur l'exercice 2028, extrait)**

« Le groupe ne sait pas mesurer ses propres engagements. Les consommations d'eau et de produits ne sont connues que par les achats des agences, sans lien avec les sites ; les horaires des agents ne sont suivis que pour la paie ; aucun client ne reçoit de compte rendu de l'impact de ses prestations. Le système d'information ne fournit aujourd'hui aucune donnée sur nos trois engagements. »

**C. Trois technologies proposées par trois directions**

| Technologie | Proposée par | Description | Situation en avril 2029 |
|---|---|---|---|
| **Autolaveuses autonomes connectées** | direction des opérations | machines qui lavent seules, la nuit, les sols des grandes surfaces (halls de gare, galeries commerciales) ; elles dosent l'eau et le produit et transmettent les surfaces lavées, les consommations et les pannes | essai de deux machines prêtées par un fabricant dans une gare depuis février 2029 ; les données sont consultables sur le site internet du fabricant ; dans cette gare, le lavage des sols occupait jusqu'ici quatre agents de nuit |
| **IA de planification prédictive** | direction commerciale | un outil d'apprentissage automatique, ajouté aux capteurs de fréquentation des quarante clients pilotes, prévoit la fréquentation du lendemain à partir de l'historique des passages et propose le planning des agents | pilote conduit depuis 2028 avec une jeune entreprise, hors du service des systèmes d'information (annexes 1.3 et 1.4) ; six mois d'historique seulement |
| **Assistant d'IA générative pour les agents** | direction des ressources humaines | un assistant sur le téléphone de l'agent traduit les consignes du site dans sa langue, répond oralement à ses questions et lui propose de courtes formations | maquette présentée par un éditeur ; les agents parlent plus de vingt langues maternelles ; les consignes viendraient des fiches sites du portail (annexe 1.7) |

**D. Note de la présidente**

« Trois directions, trois projets, et aucun arbitrage : chaque direction a lancé le sien, avec son prestataire. Je ne veux pas d'un catalogue de technologies. Avant le conseil d'administration de juin 2029, je veux savoir ce que chacune apporte au plan et à la mission, à quelles conditions et avec quels risques, et quelle stratégie du système d'information nous en tirons. Le comité de mission nous attend sur ce point. »

Aucune analyse stratégique générale du secteur de la propreté, aucun calcul de rentabilité et aucune obligation liée à la qualité de société à mission ne sont attendus.

### ANNEXE 1.3 – Une informatique à plusieurs vitesses (organigramme commenté et propositions de M. Grégoire DAVRANCHE, consultant, avril 2029)

**A. Organigramme simplifié**

| Équipe | Effectif | Rattachement | Missions |
|---|---|---|---|
| Service des systèmes d'information du siège | 22 | M. Olivier QUERVANIL, directeur des systèmes d'information, rattaché au directeur administratif et financier jusqu'en décembre 2028, puis au directeur général adjoint (à la directrice générale adjointe) chargé(e) des fonctions support depuis janvier 2029 | direction (2) ; études et projets : PGI, portail des clients, logiciel de planification et de paie (8) ; production : serveurs, réseau, postes de travail du siège (6, dont un ingénieur qui consacre la moitié de son temps à la sécurité) ; assistance aux utilisateurs (6) |
| Correspondants informatiques | 9 (3 dans une direction régionale, 2 dans chacune des trois autres) | les quatre directeurs régionaux | assistance de proximité aux agences, téléphones et postes, paramétrage des outils régionaux |
| Équipe du pilote des capteurs | 3 (1 chargé d'affaires de la direction commerciale, 2 salariés d'une jeune entreprise) | directeur commercial | capteurs des quarante clients pilotes, planning proposé chaque nuit, application d'envoi des tâches aux agents |

**B. Constats**

- Jusqu'en 2028, les priorités du service des systèmes d'information étaient celles de la direction administrative et financière : paie, facturation, comptabilité. Aucun projet du plan « CLAIRVESSE 2032 » n'y a été lancé.
- Deux directions régionales ont acheté, en 2026 et en 2027, leur propre outil de planification en ligne, sans consulter le service des systèmes d'information ; les heures planifiées y sont recopiées chaque semaine dans le logiciel de planification et de paie du groupe.
- Les correspondants appliquent les priorités de leur directeur régional ; aucune règle commune ne s'impose à eux et le siège apprend leurs achats après coup.
- Le pilote des capteurs est conduit hors du service des systèmes d'information : ses données restent sur la plateforme de la jeune entreprise, et les agents doivent installer une deuxième application sur leur téléphone.
- Aucune instance ne réunit le service des systèmes d'information, les directions du siège et les directions régionales pour arbitrer les projets.

**C. Les trois options du consultant**

| Option | Principe | Avis du consultant |
|---|---|---|
| **1. Centralisation complète** | les neuf correspondants sont rattachés au service des systèmes d'information ; les outils régionaux sont abandonnés ; tout projet numérique est conduit par le siège | « Cohérence et sécurité, mais certaines agences sont à plusieurs heures de route du siège. » |
| **2. Modèle fédéral** | le service des systèmes d'information fixe pour tous l'architecture, la sécurité, les outils communs et les règles d'achat ; les correspondants deviennent des relais régionaux, rattachés fonctionnellement au directeur des systèmes d'information et hiérarchiquement à leur directeur régional | « Équilibre entre cohérence et proximité, mais exige des rôles écrits et une instance d'arbitrage. » |
| **3. Modèle bimodal** | un service des systèmes d'information « stable » pour la paie, la facturation et le PGI ; une « cellule d'innovation » de quatre personnes, rattachée à la direction commerciale, pour les capteurs, l'IA et les machines connectées, avec ses propres outils et prestataires | « Rapidité pour l'innovation, mais risque d'une informatique à deux vitesses. » |

La gestion des compétences et le droit du travail ne sont pas à traiter.

### ANNEXE 1.4 – Le nettoyage à la demande (bilan du pilote par Mme Karine POLVENIÈRE, directrice des opérations, avril 2029)

**A. Le dispositif du pilote, chez les quarante clients pilotes**

- Des capteurs comptent les passages à l'entrée des sanitaires et des salles de réunion, sans caméra et sans identifier les personnes.
- Chaque nuit, le planning du lendemain est recalculé selon les passages de la veille : une salle peu utilisée n'est plus nettoyée qu'un jour sur deux, un sanitaire très fréquenté reçoit un passage de plus.
- Les tâches du jour sont envoyées sur le téléphone de chaque agent par l'application de la jeune entreprise ; l'agent les marque « faites » une à une.
- Les chefs d'équipe contrôlent sur un écran les tâches marquées « faites », au lieu de visiter les sites.
- Les contrats des clients pilotes ne sont plus facturés au forfait mensuel, mais à la prestation réellement faite, avec un minimum mensuel ; le montant est calculé chaque mois à partir des tâches marquées « faites », puis saisi dans le PGI.

**B. Premiers résultats (six derniers mois, comparés aux six mois précédents, sites pilotes)**

| Mesure | Évolution |
|---|---|
| Heures de nettoyage effectuées | − 10 % |
| Produits consommés | − 15 % |
| Réclamations des occupants | − 30 % |

**C. Incidents**

- Un capteur est resté en panne trois jours dans la salle de réunion d'un client : la salle, considérée comme inutilisée, n'a pas été nettoyée avant une réunion de sa direction.
- Un client conteste sa facture de février 2029, supérieure de 20 % à son ancien forfait : il ne peut pas vérifier les prestations facturées.
- Les planificateurs des agences sont contournés : le planning arrive directement aux agents ; ils découvrent les changements le matin et doivent remplacer les absents sans savoir ce qui est prévu. Deux d'entre eux tiennent encore leur propre planning dans un tableur.

**D. Ce que j'entends sur le terrain**

- « Mes tâches changent tous les jours ; je ne sais plus dans quel ordre passer. » (une agente)
- « Je passe mes soirées devant l'écran ; je ne vois plus ni les agents ni les sites. » (un chef d'équipe)
- « L'outil décide, et moi je répare. » (un planificateur)
- « Avec le forfait, une facture par mois ; avec le pilote, nous rapprochons à la main les tâches faites, les contrats et le PGI. » (le service de facturation)

Aucune analyse juridique, aucune écriture, aucune règle comptable et aucun droit du travail ne sont attendus.

### ANNEXE 1.5 – Le contrat de planification et de paie (extraits du contrat signé en 2025 avec HORVELIA et note de M. Hervé LANDROSIER, responsable de la paie, avril 2029)

Depuis 2025, la planification des interventions et la paie des 11 000 salariés reposent sur le service en ligne de l'éditeur HORVELIA ; le contrat court jusqu'en décembre 2030. La paie est calculée chaque mois du 25 au 29.

**A. Extraits du contrat, commentés par le service des systèmes d'information**

| Extrait du contrat | Commentaire |
|---|---|
| **Article 4 – Disponibilité** : « HORVELIA s'engage sur une disponibilité du service de 98 %, mesurée par ses propres outils. » | aucune période de mesure précisée, aucun rapport transmis, aucune pénalité ; 98 % sur un mois, c'est près de 15 heures d'interruption admises ; rien sur les cinq jours de calcul de la paie |
| **Article 9 – Hébergement** : « Le service est hébergé par un sous-traitant de HORVELIA, dans ou hors de l'Union européenne. » | le sous-traitant n'est pas nommé ; le lieu d'hébergement est inconnu |
| **Article 14 – Fin du contrat** : « Les données sont restituées au format de l'éditeur. » | format non documenté ; ni délai, ni assistance, ni essai de restitution ; rien sur l'historique |
| **Aucun article** ne traite des données personnelles. | le service contient l'identité, les coordonnées bancaires, les plannings, les heures pointées et les éléments de paie des 11 000 salariés |

**B. Note du responsable de la paie**

- « Le 27 mars 2029, en plein calcul de la paie, le service d'HORVELIA a été interrompu pendant dix heures. La paie de mars a été versée avec deux jours de retard. HORVELIA affirme avoir respecté ses 98 % sur le mois. »
- « Ce jour-là, j'ai appelé le service des systèmes d'information : personne ne savait qui devait signaler l'incident à HORVELIA, ni dans quel délai ; l'appel a été traité le lendemain. L'assistance du service des systèmes d'information a pris mon appel, mais c'est l'équipe « études et projets » qui suit le contrat d'HORVELIA, et rien ne dit comment l'une transmet l'incident à l'autre. Entre le service des systèmes d'information et la paie, rien n'est écrit : ni horaires d'assistance pendant la paie, ni délai de prise en charge, ni qui signale l'incident à l'éditeur, ni qui prévient la direction. »
- « Si nous voulions changer d'éditeur à l'échéance du contrat, je ne sais pas si nous pourrions reprendre tout l'historique de paie depuis 2025. »

Aucune analyse juridique au-delà du principe, aucune négociation et aucun calcul de paie ne sont attendus ; aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – Le projet de cahier des charges de l'application des agents (extrait du projet du service des systèmes d'information, mars 2029, et témoignages)

**A. Extrait du projet**

> **Objet** : développer une application unique pour les agents, qui remplacera l'application de pointage et l'application du pilote des capteurs.
>
> **Besoins**
> - B1 – Développer l'application en code natif pour les deux systèmes d'exploitation des téléphones du marché.
> - B2 – Pointer l'arrivée et le départ par la position GPS du téléphone.
> - B3 – Afficher les consignes du site sous forme de document PDF.
> - B4 – Ajouter un bouton « Tâche faite » qui envoie une requête au serveur.
> - B5 – Enregistrer toutes les données dans la base du PGI.
>
> **Délai** : mise en service sur tous les sites en janvier 2030.

Le projet ne contient rien d'autre. Il a été rédigé par l'équipe « études et projets » du service des systèmes d'information ; ni agent ni chef d'équipe n'a été consulté.

**B. Témoignages**

- **Un chef d'équipe d'une agence** : « Personne ne nous a demandé notre avis. Dans les parkings en sous-sol et les locaux techniques, il n'y a pas de réseau : l'application de pointage ne fonctionne pas, et nous notons les heures sur papier. »
- **Une agente** : « Je lis mal le français. Un PDF de quatre pages, je ne l'ouvre pas. Des images et ma langue, oui. »
- **Un correspondant informatique** : « Beaucoup d'agents ont un téléphone de plus de six ans, avec peu de mémoire. »
- **La direction des ressources humaines** : « Environ un agent sur trois lit difficilement le français ; plus de vingt langues maternelles sont parlées dans le groupe. »

Aucun chiffrage du projet et aucun choix de méthode de projet ne sont attendus.

### ANNEXE 1.7 – Les fiches sites (tableau des rôles de 2026 et constats de Mme Amandine CHAULVERT, responsable de la qualité, avril 2029)

Depuis 2026, chaque site dispose d'une « fiche site » dans le portail des clients, soit 5 800 fiches : accès et horaires, zones à nettoyer et zones réservées, produits et matériels autorisés selon les surfaces, consignes particulières du client.

**A. Tableau des rôles (note de service de 2026)**

| Activité | Qui |
|---|---|
| Rédiger la fiche à l'ouverture du site | le chef d'équipe du site |
| Valider la fiche | non prévu |
| Mettre à jour la fiche | non prévu (« en cas de besoin ») |
| Consulter la fiche | les agents du site et leurs remplaçants |
| Suivre la qualité des fiches | non prévu |

**B. Constats**

- 35 % des fiches, soit environ 2 000, n'ont pas été mises à jour depuis plus d'un an.
- En novembre 2028, un agent remplaçant a utilisé un produit inadapté sur le sol en pierre naturelle du hall d'un client, rénové en 2028 : la fiche datait d'avant les travaux. Une partie du sol a dû être refaite aux frais du groupe.
- En février 2029, un agent est entré dans une zone réservée d'un site industriel, créée par le client en 2028 et absente de la fiche ; le client a adressé une réclamation.
- Les clients signalent leurs changements à leur commercial ou par une réclamation dans le portail ; personne ne les reporte dans la fiche. Quand un chef d'équipe change de site, ses fiches n'ont plus d'auteur.
- Selon les chefs d'équipe, la plupart des remplaçants ne consultent pas la fiche : ils ignorent qu'elle existe ou ne la trouvent pas depuis leur téléphone.
- Aucun indicateur ne suit l'usage ou l'actualité des fiches.

Les codes d'accès et d'alarme des sites ne sont pas à traiter dans ce dossier ; aucune règle d'hygiène ni aucune règle de sécurité des produits n'est à exposer et aucun choix d'outil n'est attendu.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec la stratégie de l'organisation |
| Organisation de la fonction SI | notion de cours | modèle centralisé (une direction des systèmes d'information unique décide et opère), décentralisé (chaque entité gère son informatique), fédéral (une direction centrale fixe la gouvernance, l'architecture, la sécurité et le socle commun ; des relais servent les besoins locaux), bimodal (un mode stable et un mode exploratoire au sein de la même direction des systèmes d'information) |
| Gouvernance du système d'information | COBIT 2019, référentiel de gouvernance et de management de l'information et des technologies d'entreprise publié par l'ISACA, en vigueur | la gouvernance évalue, oriente et surveille ; le management planifie, construit, exploite et contrôle |
| Objets connectés et services en ligne | notions de cours | un capteur mesure et transmet des données d'usage ; quand un service est fourni en ligne par un prestataire, l'organisation cliente reste responsable de ses données, de ses accès et de ses usages |
| Niveaux de service | ITIL, référentiel de bonnes pratiques de gestion des services informatiques, en vigueur | SLA : engagement de niveaux de service mesurables pris par un fournisseur, externe ou interne, envers son client, avec une mesure contrôlable et des conséquences en cas de manquement ; OLA : accord interne entre les équipes de support d'une même organisation (délais, responsabilités, transmission des incidents) qui permet de tenir un SLA |
| Contrat de services numériques | notions de cours (principes) | réversibilité : capacité de reprendre ses données et ses services en fin de contrat ; portabilité : possibilité de les transférer vers un autre environnement dans un format exploitable ; localisation des données ; encadrement des sous-traitants |
| Cahier des charges | notion de cours | le cahier des charges exprime le besoin (ce que la solution doit permettre, et pourquoi) et les contraintes de son environnement, sans imposer la solution ; chaque exigence doit être vérifiable |
| Gouvernance d'un dispositif de connaissances | notion de cours | rôles (sponsor, responsable, référents, contributeurs), règles de publication, de validation, de mise à jour et de retrait, indicateurs d'usage et de qualité |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes, marquage des contenus générés) |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des salariés (identité, coordonnées bancaires, plannings, pointages, éléments de paie), des clients et des occupants des sites sont protégées ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement (instructions, sécurité, recours à d'autres prestataires, aide en cas de violation, sort des données en fin de contrat) ; un transfert hors de l'Union européenne n'est possible qu'avec les garanties prévues par le règlement ; des passages comptés sans identifier les personnes ne sont pas des données personnelles |

### Travail à faire

Le groupe CLAIRVESSE s'est donné un plan et une mission, mais son système d'information ne mesure pas ses engagements, ses directions lancent chacune leur technologie, son informatique avance à plusieurs vitesses, le nettoyage à la demande bouscule les métiers, le contrat de paie le protège mal, le projet d'application des agents a été écrit sans eux et personne ne tient à jour les fiches des sites. La présidente vous demande d'orienter, d'organiser et de faire évoluer le système d'information du groupe. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La stratégie du système d'information d'une société à mission (3,5 points)**

Après avoir défini l'alignement stratégique du système d'information et montré comment il s'étend, dans une société à mission, aux dimensions environnementale, sociale et de gouvernance (ESG) et à l'intelligence artificielle, appréciez, à partir de l'annexe 1.2, chacune des trois technologies proposées au regard des objectifs du plan « CLAIRVESSE 2032 » et des engagements de la mission, en précisant pour chacune son apport, une condition de réussite et un risque. Formulez ensuite trois orientations de la stratégie du système d'information, puis indiquez dans quel ordre vous proposez d'engager les trois technologies. Aucune analyse stratégique générale du secteur, aucun calcul de rentabilité et aucune obligation liée à la qualité de société à mission ne sont attendus.

**1.2 – L'organisation de la fonction système d'information (3 points)**

Caractérisez, à partir de l'annexe 1.3, l'organisation actuelle de la fonction système d'information du groupe et deux de ses limites. Comparez les trois options proposées par le consultant selon trois critères de votre choix et recommandez-en une. Précisez enfin le rattachement du directeur des systèmes d'information et le rôle des correspondants informatiques régionaux. La gestion des compétences et le droit du travail ne sont pas à traiter.

**1.3 – Les impacts du nettoyage à la demande sur les métiers (2 points)**

Analysez, à partir de l'annexe 1.4, les impacts organisationnels, juridiques et comptables du nettoyage à la demande sur les agents, les chefs d'équipe, les planificateurs et la facturation. Les impacts juridiques et comptables sont attendus en principe, sans analyse juridique, sans écriture et sans règle comptable ; aucun droit du travail n'est à exposer.

**1.4 – Le contrat de planification et de paie (1,5 point)**

Distinguez, à partir de l'annexe 1.5, l'engagement de niveau de service de l'éditeur (SLA) et les engagements internes qui doivent permettre de le faire jouer dans la chaîne de la paie (l'engagement du service des systèmes d'information envers le service de la paie, et l'accord entre les équipes de ce service, ou OLA), en montrant ce qui a manqué à chacun en mars 2029. Relevez ensuite trois insuffisances du contrat, relatives respectivement à la réversibilité et à la portabilité des données, au traitement des données des salariés par l'éditeur pour le compte du groupe et à la localisation des données, et formulez pour chacune le principe de la clause à obtenir. Aucune analyse juridique au-delà du principe ni aucune négociation ne sont attendues ; aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le cahier des charges de l'application des agents (2 points)**

Présentez la structure d'un cahier des charges fonctionnel et technique. Relevez, à partir de l'annexe 1.6, trois insuffisances du projet rédigé par le service des systèmes d'information, reformulez deux des besoins exprimés comme des solutions techniques en besoins fonctionnels assortis chacun d'un critère d'acceptation, puis précisez le rôle des agents et des chefs d'équipe dans l'expression et la validation des besoins. Aucun chiffrage du projet et aucun choix de méthode de projet ne sont attendus.

**1.6 – La gouvernance des fiches sites (2 points)**

Relevez, à partir de l'annexe 1.7, trois défaillances de la gouvernance des fiches sites. Proposez ensuite une gouvernance de ces fiches : les rôles et les responsabilités, les événements qui déclenchent une mise à jour, et deux indicateurs de pilotage, l'un d'usage et l'autre de qualité, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun choix d'outil n'est attendu et aucune règle d'hygiène ni de sécurité des produits n'est à exposer.
