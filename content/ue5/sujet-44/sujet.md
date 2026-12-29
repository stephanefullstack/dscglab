# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 44

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, GOUVERNER ET RESTITUER LES DONNÉES ET LE PILOTAGE DU SI | 13 points | 59 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET SES DONNÉES DE DURABILITÉ | 13 points | 58 min |

Le sujet comporte 19 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation du groupe CLAIRVESSE et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | La mission, le plan et trois technologies (extraits des statuts et du rapport du comité de mission, note de Mme Nathalie FERVALOUX, avril 2029) |
|  | Annexe 1.3 | Une informatique à plusieurs vitesses (organigramme commenté et propositions de M. Grégoire DAVRANCHE, consultant, avril 2029) |
|  | Annexe 1.4 | Le nettoyage à la demande (bilan du pilote par Mme Karine POLVENIÈRE, directrice des opérations, avril 2029) |
|  | Annexe 1.5 | Le contrat de planification et de paie (extraits du contrat signé en 2025 avec HORVELIA et note de M. Hervé LANDROSIER, responsable de la paie, avril 2029) |
|  | Annexe 1.6 | Le projet de cahier des charges de l'application des agents (extrait du projet du service des systèmes d'information, mars 2029, et témoignages) |
|  | Annexe 1.7 | Les fiches sites (tableau des rôles de 2026 et constats de Mme Amandine CHAULVERT, responsable de la qualité, avril 2029) |
|  | Annexe 1.8 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | « Où sont les données des sites ? » (note de M. Olivier QUERVANIL, directeur des systèmes d'information, et trois propositions, avril 2029) |
|  | Annexe 2.2 | Le comité qualité du premier trimestre 2029 (extraits de la présentation de Mme Amandine CHAULVERT, responsable de la qualité, et du compte rendu du comité, avril 2029) |
|  | Annexe 2.3 | Le projet de charte de la donnée (projet rédigé par la direction générale en mars 2029 et situations relevées en avril 2029) |
|  | Annexe 2.4 | Le reporting mensuel de la DSI (extrait du reporting de mars 2029 présenté au comité exécutif et remarques de ses membres, avril 2029) |
|  | Annexe 2.5 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Du pointage à la paie (notes de travail de Mme Laure ESCALVIN, auditrice interne du groupe, avril 2029) |
|  | Annexe 3.2 | « Un registre partagé des bons d'intervention ? » (proposition de la jeune entreprise NODALISSE et note du directeur commercial, avril 2029) |
|  | Annexe 3.3 | Ce qui remonte du terrain (notes des directions régionales et de l'ingénieur du service des systèmes d'information chargé de la sécurité, avril 2029) |
|  | Annexe 3.4 | L'architecture actuelle et la doctrine Zero Trust (description par le service des systèmes d'information et extrait résumé de la doctrine, avril 2029) |
|  | Annexe 3.5 | L'état de durabilité et ses données (note de M. Julien PRAVELOT, responsable de la RSE, avril 2029) |
|  | Annexe 3.6 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ORIENTER, ORGANISER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)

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

---

## DOSSIER 2 – ORGANISER, GOUVERNER ET RESTITUER LES DONNÉES ET LE PILOTAGE DU SI (13 points)

### ANNEXE 2.1 – « Où sont les données des sites ? » (note de M. Olivier QUERVANIL, directeur des systèmes d'information, et trois propositions, avril 2029)

**A. Un site, quatre descriptions**

Aucune application ne fait foi pour décrire un site : chacune le décrit à sa façon et le numérote selon ses propres règles.

| Application | Ce qu'elle connaît du site | Qui la met à jour | Constat |
|---|---|---|---|
| Progiciel de gestion intégré (PGI) | le client, le contrat, les prestations prévues et leur prix | l'administration des ventes, à la signature du contrat | l'adresse enregistrée est souvent celle du siège du client, et non celle du site |
| Logiciel de planification des interventions et de paie | l'adresse d'intervention, les surfaces à nettoyer, les horaires | les planificateurs des agences | 6 300 fiches de sites, dont environ 500 sites fermés ou en double ; les deux outils de planification régionaux tiennent leur propre liste |
| Portail des clients | les consignes du site (accès, zones, produits autorisés), les réclamations, les contrôles de qualité | les chefs d'équipe et les clients | une fiche par site, créée à l'ouverture du site |
| Plateforme des capteurs de fréquentation, tenue par la jeune entreprise qui conduit le pilote | les passages comptés par zone (sanitaires, salles de réunion) | les capteurs, automatiquement | 260 sites des quarante clients pilotes ; les zones y portent des noms différents de ceux des consignes |

Un contrôle de mars 2029 a comparé 200 sites tirés au hasard : pour 60 d'entre eux (30 %), l'adresse diffère entre le PGI et le logiciel de planification ; pour 40 (20 %), la surface à nettoyer diffère de plus de 10 % entre le contrat et le planning. Le contrôleur de gestion rapproche chaque mois à la main, dans un tableur, les contrats, les heures planifiées, les réclamations et les contrôles : il y consacre cinq jours.

**B. Les données des capteurs**

Les 2 800 capteurs des sites pilotes transmettent un comptage toutes les deux minutes, soit environ deux millions de mesures par jour. Selon la direction commerciale, les 300 grands clients visés par le plan « CLAIRVESSE 2032 » représentent environ 2 600 sites : s'ils étaient tous équipés, les capteurs produiraient environ vingt millions de mesures par jour. Les capteurs comptent des passages ; ils n'identifient personne.

**C. Les trois besoins exprimés au comité exécutif**

1. Un **tableau de bord mensuel des contrats et de la qualité**, par site, par agence, par direction régionale et par client : heures facturées, réclamations, résultats des contrôles.
2. Des **prévisions de passages** par zone et par jour, pour ajuster les plannings des sites en nettoyage à la demande.
3. Une **vue unique du site pour chaque client**, dans le portail : son contrat, les consignes, les passages, les contrôles et les réclamations.

**D. Les trois propositions reçues**

| Proposition | Portée par | Contenu |
|---|---|---|
| **1. Un entrepôt de données** | le directeur financier | alimenter chaque nuit, à partir du PGI, du logiciel de planification et du portail, une base historisée organisée pour l'analyse, qui produira le tableau de bord mensuel |
| **2. Un lac de données** | le directeur commercial | verser dans un même espace toutes les données brutes, sans les retraiter : mesures des capteurs, contrats, plannings, réclamations, photos des contrôles ; « les analystes y trouveront de quoi prévoir les passages » |
| **3. Un référentiel de données maîtres des sites et des clients** | Mme Amandine CHAULVERT, responsable de la qualité | attribuer à chaque site et à chaque client un identifiant unique dans le groupe, tenir une description de référence (adresse, surfaces, zones, client) validée par un responsable, et la diffuser aux quatre applications |

**E. La conclusion du directeur des systèmes d'information**

« Chacun défend sa proposition. Le budget des projets de 2029 et 2030 ne permet d'en lancer que deux, l'une après l'autre. Je dois savoir lesquelles, et dans quel ordre. »

Aucun nom de produit, aucun modèle de données, aucune requête, aucun détail technique des échanges et aucun chiffrage du projet ne sont attendus.

### ANNEXE 2.2 – Le comité qualité du premier trimestre 2029 (extraits de la présentation de Mme Amandine CHAULVERT, responsable de la qualité, et du compte rendu du comité, avril 2029)

**A. Les trois graphiques présentés**

- **Graphique 1 – « Réclamations par direction régionale, premier trimestre 2029 »** : un camembert en trois dimensions, incliné, dont la part de la direction Sud-Ouest, en rouge vif, est placée au premier plan. Parts affichées : Sud-Ouest 35 %, Sud-Est 25 %, Ouest 20 %, Nord-Est 20 %. Aucun nombre de réclamations, aucune donnée d'activité ni aucune comparaison avec les trimestres précédents n'y figure.
- **Graphique 2 – « Direction Sud-Est : taux de conformité des contrôles de qualité »** : deux barres verticales, « 2e trimestre 2027 : 94 % » et « 1er trimestre 2029 : 91 % » ; l'axe vertical est gradué de 90 % à 95 %, si bien que la barre de 2027 paraît quatre fois plus haute que celle de 2029.
- **Graphique 3 – « Les réclamations explosent alors que l'activité stagne »** : deux courbes mensuelles de janvier 2028 à mars 2029 sur un même cadre. Les réclamations se lisent sur l'axe de gauche, gradué de 320 à 410 ; les heures facturées se lisent sur l'axe de droite, gradué de 0 à 1,5 million d'heures. La courbe des réclamations part du bas du cadre et finit en haut ; celle des heures paraît presque plate.

**B. Les données jointes à la présentation**

| Indicateur du groupe | 1er trimestre 2028 | 1er trimestre 2029 |
|---|---|---|
| Heures facturées | 3,45 millions | 3,55 millions (+ 3 %) |
| Réclamations enregistrées dans le portail | 1 000 | 1 200 (+ 20 %) |
| dont signalements des occupants par un code affiché dans les sanitaires (dispositif ouvert en octobre 2028 sur tous les sites) | 0 | 200 |
| Réclamations pour 10 000 heures facturées | environ 2,9 | environ 3,4 |
| Taux de conformité des contrôles de qualité réguliers (environ 6 000 contrôles par trimestre faits par les chefs d'équipe, chaque site au moins une fois) | 92 % | 92 % |

| Direction régionale | Sites | Heures facturées au 1er trimestre 2029 | Réclamations au 1er trimestre 2029 | Réclamations pour 10 000 heures facturées |
|---|---|---|---|---|
| Sud-Ouest | 2 000 | 1,40 million | 420 | 3 |
| Sud-Est | 1 200 | 0,75 million | 300 | 4 |
| Ouest | 1 400 | 0,80 million | 240 | 3 |
| Nord-Est | 1 200 | 0,60 million | 240 | 4 |
| **Groupe** | **5 800** | **3,55 millions** | **1 200** | **environ 3,4** |

Taux de conformité des contrôles réguliers de la direction Sud-Est, par trimestre :

| 2027 T1 | 2027 T2 | 2027 T3 | 2027 T4 | 2028 T1 | 2028 T2 | 2028 T3 | 2028 T4 | 2029 T1 |
|---|---|---|---|---|---|---|---|---|
| 91 % | 94 % | 91 % | 92 % | 91 % | 92 % | 91 % | 92 % | 91 % |

Au deuxième trimestre 2027, la direction Sud-Est préparait le renouvellement de son plus gros contrat : les contrôles de ce trimestre avaient été annoncés aux équipes une semaine à l'avance.

**C. Les nouveaux contrôles inopinés**

Depuis janvier 2029, l'équipe qualité du siège fait des contrôles inopinés. Au premier trimestre 2029, elle en a fait 150, sur des sites choisis parmi les 600 sites qui avaient reçu au moins trois réclamations en 2028. Taux de conformité constaté : 80 %.

**D. Extraits du compte rendu du comité qualité (avril 2029)**

- « La direction Sud-Est s'effondre : son taux de conformité est passé de 94 % à 91 %. Nous lui demandons un plan de redressement d'ici juin. » (Mme Karine POLVENIÈRE, directrice des opérations)
- « Les nouveaux contrôles confirment ce que nous pensions : avec 80 % de conformité, la qualité se dégrade partout. Il faut doubler les contrôles. » (le directeur régional Sud-Ouest)
- « Les réclamations explosent, et c'est la direction Sud-Ouest qui en a le plus. » (un membre du comité)

Aucun calcul statistique et aucune requête ne sont attendus.

### ANNEXE 2.3 – Le projet de charte de la donnée (projet rédigé par la direction générale en mars 2029 et situations relevées en avril 2029)

**A. Le projet de charte (texte intégral)**

> **Charte de la donnée du groupe CLAIRVESSE**
>
> 1. Les données du groupe appartiennent à la DSI, qui en assure la gestion.
> 2. Chaque salarié peut utiliser les données dont il a besoin pour son travail.
> 3. Les données sont conservées sans limite de durée, car elles peuvent toujours servir.
> 4. La DSI protège les données par des moyens techniques.
> 5. Toute demande extérieure de données est soumise à la présidente.

**B. Situations relevées en avril 2029**

- **Personne ne répond des données dans les métiers** : quand l'adresse ou la surface d'un site diffère d'une application à l'autre (annexe 2.1), aucun responsable ne tranche ; chaque service corrige sa propre application.
- **Rien sur la qualité** : aucune règle ne dit quand une donnée est juste, complète ou à jour, ni qui la vérifie.
- **Les pointages géolocalisés** : l'application de pointage enregistre la position du téléphone de l'agent à son arrivée et à son départ du site. Ces positions sont conservées depuis 2025, sans durée fixée. En mars 2029, un chef d'équipe a demandé à la DSI les positions d'une agente sur trois mois « pour vérifier ses trajets ».
- **Les données des capteurs convoitées** : trois clients pilotes (un gestionnaire d'immeubles de bureaux, une chaîne de magasins et un établissement d'enseignement supérieur) proposent d'acheter des tableaux de bord de l'occupation de leurs locaux, tirés des capteurs. Le gestionnaire d'immeubles voudrait aussi comparer ses immeubles « à ceux des autres clients équipés ». Dans quelques petits bureaux, un capteur ne compte les passages que d'une ou deux personnes.
- **Des tableurs régionaux** : les quatre directions régionales tiennent environ 140 tableurs (plannings de remplacement, listes de sites, contacts des clients) sur les postes de leurs planificateurs, sans sauvegarde. En février 2029, la panne d'un poste de la direction Ouest a fait perdre le planning des remplacements, reconstitué en deux semaines.

Aucune base légale à déterminer, aucune qualification des parties, aucune analyse juridique et aucune évaluation financière des données ne sont attendues.

### ANNEXE 2.4 – Le reporting mensuel de la DSI (extrait du reporting de mars 2029 présenté au comité exécutif et remarques de ses membres, avril 2029)

**A. Extrait du reporting de mars 2029 (6 des 25 indicateurs)**

| Indicateur | Février 2029 | Mars 2029 |
|---|---|---|
| Tickets ouverts à l'assistance | 1 380 | 1 450 |
| Tickets clos | 1 390 | 1 400 |
| Disponibilité des serveurs du siège | 99,9 % | 99,8 % |
| Volume de stockage utilisé | 41 To | 42 To |
| Postes de travail installés au siège | 305 | 310 |
| Pages imprimées au siège | 175 000 | 180 000 |

**B. Ce que l'on sait du reporting**

- Les 25 indicateurs ont été choisis en 2022 par le service des systèmes d'information et n'ont jamais changé ; ils sont tous tirés des outils techniques de ce service (assistance, serveurs, stockage, impression).
- Aucun indicateur n'a de cible, ni de commentaire, ni de responsable ; le document aligne douze pages de tableaux de chiffres, sans graphique d'évolution.
- Le reporting est envoyé par courriel aux neuf membres du comité exécutif le 15 du mois suivant ; il n'est inscrit à l'ordre du jour d'aucune réunion. Interrogés en avril 2029, deux membres sur neuf déclarent le lire.
- Le 27 mars 2029, le service en ligne de planification et de paie a été interrompu pendant dix heures, et la paie de mars a été versée avec deux jours de retard ; le reporting de mars n'en dit rien, car ce service n'est pas hébergé sur les serveurs du siège.
- Aucun indicateur ne porte sur l'avancement des projets du plan « CLAIRVESSE 2032 », sur la satisfaction des utilisateurs (agences, chefs d'équipe, agents, clients du portail), sur la qualité des données ou sur l'impact environnemental du SI.

**C. Remarques des membres du comité exécutif**

- « En mars, la paie a été versée avec deux jours de retard, et le reporting affiche 99,8 % de disponibilité. Je veux savoir si le système d'information sert le plan, pas combien de pages nous imprimons. » (Mme Nathalie FERVALOUX, présidente-directrice générale)
- « Douze pages de chiffres sans cible : je ne sais jamais si c'est bien ou mal. » (le directeur financier)
- « Rien sur ce que vivent les agences, les chefs d'équipe et les agents. » (Mme Karine POLVENIÈRE, directrice des opérations)
- « Ces indicateurs sortent directement de nos outils ; personne ne nous a jamais dit ce que le comité attendait. » (M. Olivier QUERVANIL, directeur des systèmes d'information)

Aucune analyse d'écarts et aucun calcul de coût ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des agents (identité, plannings, pointages géolocalisés), des clients et des occupants des sites (contacts, réclamations) sont collectées pour des finalités déterminées, explicites et légitimes ; elles sont limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; des passages comptés sans identifier les personnes ne sont pas des données personnelles |
| Données des produits connectés | règlement (UE) 2023/2854 du 13 décembre 2023 (Data Act), applicable depuis le 12 septembre 2025 | l'utilisateur d'un produit connecté peut accéder aux données générées par son utilisation et en demander la transmission à un tiers de son choix |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité, la sécurité, les métadonnées, les données de référence et les données maîtres, les entrepôts de données et l'informatique décisionnelle) autour de la gouvernance des données ; on y associe les rôles de propriétaire et d'intendant des données |
| Amélioration continue | roue de Deming (planifier, faire, vérifier, agir), notion de cours | un dispositif de pilotage se revoit en boucle : on fixe les objectifs et les indicateurs, on les met en œuvre, on mesure leur utilité et leurs résultats, puis on ajuste les indicateurs, les cibles et les actions |

Aucune analyse juridique n'est attendue.

### Travail à faire

Le groupe CLAIRVESSE décrit chacun de ses 5 800 sites dans quatre applications qui ne concordent pas, alors que les capteurs de fréquentation annoncent un flux de données sans précédent ; son comité qualité tire de graphiques trompeurs des conclusions hâtives ; son projet de charte de la donnée confie tout à la DSI et ne dit rien de la qualité ni de la durée de vie des données ; le reporting de la DSI n'est plus lu. La présidente vous demande d'organiser, de gouverner et de restituer les données et le pilotage du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – L'architecture des données des sites (4,5 points)**

Présentez l'entrepôt de données, le lac de données, l'architecture hybride (*lakehouse*) et le référentiel de données maîtres. Comparez ensuite, à partir de l'annexe 2.1, les trois propositions reçues selon quatre critères : les besoins servis, la nature des données, la qualité des données des sites et l'évolutivité. Recommandez enfin les deux projets à lancer en 2029 et 2030 et leur ordre, en précisant deux conditions de réussite. Aucun nom de produit, aucun modèle de données, aucune requête et aucun chiffrage du projet ne sont attendus.

**2.2 – Les graphiques et les conclusions du comité qualité (4 points)**

Critiquez, à partir de l'annexe 2.2, chacune des trois représentations présentées au comité qualité et proposez pour chacune une représentation adaptée. Relevez ensuite les deux biais qui fragilisent les deux premières conclusions du comité, puis formulez un diagnostic argumenté de la qualité des prestations au premier trimestre 2029. Aucun calcul statistique n'est attendu.

**2.3 – La gouvernance stratégique de la donnée (2 points)**

Proposez, à partir des annexes 2.3 et 2.5, une gouvernance stratégique de la donnée pour le groupe : les instances et les rôles, dont les propriétaires et les intendants des données, puis un principe de la future charte, appliqué au cas, pour chacun des cinq enjeux suivants : la qualité, la conformité, la sécurité, la valorisation et le cycle de vie des données. Aucune analyse juridique et aucune évaluation financière des données ne sont attendues.

**2.4 – La revue du reporting de la DSI (2,5 points)**

Relevez, à partir de l'annexe 2.4, trois faiblesses du reporting mensuel de la DSI au comité exécutif. Proposez ensuite une démarche d'amélioration continue de ce reporting fondée sur la roue de Deming (une action par étape), en précisant comment ses cibles seront revues, et un indicateur défini par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts n'est attendue.

---

## DOSSIER 3 – AUDITER, SÉCURISER ET FIABILISER LE SYSTÈME D'INFORMATION ET SES DONNÉES DE DURABILITÉ (13 points)

### ANNEXE 3.1 – Du pointage à la paie (notes de travail de Mme Laure ESCALVIN, auditrice interne du groupe, avril 2029)

**A. La chaîne du pointage à la paie**

| Étape | Qui | Outil |
|---|---|---|
| Pointage de l'arrivée et du départ sur le site | l'agent | application de pointage installée sur son téléphone personnel, qui enregistre la position du téléphone |
| Correction des heures pointées (oubli, absence de réseau, pointage erroné) | le chef d'équipe | logiciel de planification et de paie d'HORVELIA |
| Reprise des heures des deux directions régionales dotées de leur propre outil de planification | les planificateurs de ces deux directions | chaque semaine, export d'un tableur depuis l'outil régional, retouché à la main, puis importé dans le logiciel d'HORVELIA |
| Calcul de la paie | le service de la paie | logiciel d'HORVELIA, chaque fin de mois |
| Régularisation des erreurs constatées après la paie | le service de la paie | bulletin corrigé le mois suivant |

**B. Mes constats, sur un échantillon de 2 000 journées pointées en 2028, tirées dans les seize agences, et sur les droits du logiciel**

- **Un point fort** : chaque heure payée provient d'un pointage ou d'une correction enregistrés dans le logiciel d'HORVELIA ; les agents apprécient de pointer avec leur téléphone plutôt que sur une feuille.
- **Constat 1 – Des pointages acceptés loin du site** : l'application accepte un pointage à moins de deux kilomètres du site. Dans l'échantillon, dans environ 200 journées (10 %), un pointage a été fait à plus de 500 mètres du site ; dans 40 cas, un même téléphone a servi à pointer pour deux agents différents le même jour.
- **Constat 2 – Des heures corrigées sans trace ni motif** : environ 400 journées de l'échantillon (20 %) ont été corrigées par un chef d'équipe ; trois corrections sur quatre ajoutent des heures. Le logiciel ne conserve que la dernière valeur : ni l'heure pointée d'origine, ni l'auteur, ni la date, ni le motif de la correction.
- **Constat 3 – Un transfert manuel du planning vers la paie** : dans les deux directions régionales dotées de leur propre outil, les heures sont transférées chaque semaine par export et import d'un tableur retouché à la main ; en 2028, environ 1 500 lignes ont été rejetées à l'import, puis ressaisies à la main. Personne ne rapproche le total des heures exportées et celui des heures importées.
- **Constat 4 – Des bulletins corrigés après coup** : sur environ 132 000 bulletins de paie établis en 2028, environ 4 000 (3 %) ont été corrigés le mois suivant, deux sur trois à la suite d'une erreur d'heures ; les agents concernés ont dû réclamer auprès de leur agence.
- **Constat 5 – Les droits d'anciens chefs d'équipe toujours actifs** : sur 600 comptes du logiciel autorisés à corriger les heures, 90 (15 %) appartiennent à des chefs d'équipe qui ont quitté le groupe ou changé de fonction ; deux de ces comptes ont servi après le départ de leur titulaire. Les agences ne signalent pas les départs au service des systèmes d'information.
- **Constat 6 – Aucune revue des corrections** : ni les directeurs d'agence ni le service de la paie ne revoient les corrections d'heures ; le logiciel n'en produit aucun état.

**C. La demande de la présidente**

« Je ne lirai pas un rapport de quarante pages. Je veux une note de synthèse de deux pages au plus, que je pourrai présenter au comité exécutif de juin 2029. »

Aucun calcul de paie, aucun droit du travail, aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

### ANNEXE 3.2 – « Un registre partagé des bons d'intervention ? » (proposition de la jeune entreprise NODALISSE et note du directeur commercial, avril 2029)

**A. La note du directeur commercial**

- À la fin de chaque intervention, un bon d'intervention est enregistré dans le portail des clients : site, date et heure, tâches réalisées, nom de l'agent et du chef d'équipe, « signature » du représentant du client. Le portail horodate déjà chaque bon et conserve tous les bons depuis 2026. Le groupe enregistre environ 20 000 bons par jour.
- Trois grands clients (un exploitant de centres commerciaux, une université et un groupe industriel), soit environ 450 sites et 3 000 bons par jour, veulent pouvoir vérifier eux-mêmes les prestations facturées.
- En 2028, ces trois clients ont contesté deux factures, chacune pour environ 10 k€ ; les deux litiges ont été réglés en un mois environ, en leur envoyant les bons du portail.
- « Un registre infalsifiable serait un argument commercial auprès des grands clients. »

**B. La proposition de NODALISSE**

- **Le principe** : chaque bon d'intervention des trois clients serait inscrit sur un registre distribué partagé entre CLAIRVESSE et ces trois clients ; chaque inscription serait horodatée, chaînée aux précédentes et ne pourrait plus être modifiée ensuite ; elle serait validée par les nœuds des quatre participants, tous identifiés, sans calcul intensif.
- **L'exploitation** : NODALISSE exploiterait elle-même les quatre nœuds, sur ses serveurs, pour le compte des participants.
- **Le contenu inscrit** : le bon complet, y compris les noms de l'agent et du chef d'équipe et l'image de la signature.
- **Les coûts pour CLAIRVESSE** : un abonnement de 90 k€ par an ; le service des systèmes d'information estime à environ 40 k€ le raccordement du portail au registre. Le raccordement au progiciel de gestion intégré, qui émet les factures, n'est pas prévu.

**C. L'autre voie, selon le service des systèmes d'information**

Ouvrir aux trois clients un accès en consultation aux bons de leurs sites dans le portail, avec un journal de toutes les modifications d'un bon (qui, quand, quoi) et un export mensuel des bons rapprochés des factures : environ 30 k€ de projet, puis 5 k€ par an.

Aucun développement de chaîne de blocs, aucune écriture et aucun jeton ne sont attendus.

### ANNEXE 3.3 – Ce qui remonte du terrain (notes des directions régionales et de l'ingénieur du service des systèmes d'information chargé de la sécurité, avril 2029)

**A. Les téléphones des agents**

- Les 9 900 agents pointent avec l'application installée sur leur téléphone personnel. Environ 30 % de ces téléphones, soit environ 3 000, ont plus de six ans, et leur système ne reçoit plus de mises à jour de sécurité.
- Dans plusieurs familles, le téléphone est partagé, notamment avec les enfants ; l'application reste connectée et affiche le planning de l'agent, l'adresse et les horaires des sites.

**B. Les groupes de messagerie des chefs d'équipe**

- Les chefs d'équipe ont créé environ 400 groupes sur une messagerie grand public pour échanger avec leurs agents : plannings, remplacements, photographies des clés des sites, codes d'alarme des clients. Environ un groupe sur trois compte encore d'anciens salariés.
- En janvier 2029, le téléphone d'un chef d'équipe a été volé : ses groupes donnaient accès aux codes d'alarme de 25 sites, que les clients ont dû changer.

**C. Les capteurs de fréquentation**

- Chez les quarante clients pilotes, les capteurs sont reliés au réseau sans fil du client ; chez quinze d'entre eux, il s'agit du réseau interne du client, et non d'un réseau réservé aux visiteurs. Ils n'ont reçu aucune mise à jour depuis leur installation.
- En mars 2029, un client pilote a demandé la preuve que les capteurs ne peuvent pas servir de porte d'entrée dans son réseau ; la jeune entreprise qui conduit le pilote n'a pas répondu. Selon l'ingénieur chargé de la sécurité, des capteurs connectés ont déjà servi de porte d'entrée chez d'autres entreprises de services aux bâtiments ; cela n'est jamais arrivé chez CLAIRVESSE.

**D. Un seul service pour la planification et la paie**

La planification, les pointages et la paie des 11 000 salariés reposent sur le service en ligne d'HORVELIA. Le mardi 27 mars 2029, ce service a été interrompu pendant dix heures ; la paie de mars a été versée avec deux jours de retard. CLAIRVESSE ne conserve aucune copie des plannings ni des heures pointées, et aucune procédure ne prévoit comment travailler sans le service.

**E. L'appel du samedi 17 mars 2029**

Vers 18 heures, le chef d'équipe d'astreinte d'une agence reçoit un appel : il reconnaît la voix du responsable des services généraux d'un client industriel, qui lui demande de faire ouvrir le site le dimanche 18 mars pour une livraison urgente et de communiquer le code d'alarme au livreur. Le chef d'équipe s'exécute. Le lundi, le client constate la disparition d'ordinateurs portables, pour environ 60 k€ ; son responsable n'avait jamais appelé. Selon l'ingénieur chargé de la sécurité, la voix a sans doute été imitée par un outil d'intelligence artificielle à partir d'enregistrements publics. Le client, qui représente environ 1,2 M€ de chiffre d'affaires par an, envisage de mettre fin au contrat.

**F. L'outil d'IA proposé pour repérer les pointages anormaux**

- HORVELIA propose un module d'apprentissage automatique qui repère les pointages anormaux : pointage loin du site, horaires inhabituels, même téléphone pour plusieurs agents, corrections répétées par un même chef d'équipe.
- **L'essai de janvier à mars 2029 dans une agence** : environ 900 alertes, dont environ 150 confirmées après vérification par le directeur de l'agence ; les autres s'expliquaient par des parkings en sous-sol sans réseau, des sites très étendus comme les gares ou des remplacements de dernière minute. L'outil a révélé douze cas d'heures payées sans travail effectué, que personne n'avait vus. Il ne voit pas les heures reprises des deux outils régionaux.
- HORVELIA propose d'afficher pour chaque agent un « score de fiabilité » transmis au directeur de l'agence, sans explication du calcul.

**G. L'échelle de cotation des risques du groupe**

| Niveau | Probabilité | Impact |
|---|---|---|
| 1 | rare : jamais observé dans la profession | faible : gêne interne, sans effet pour les clients ni pour les salariés |
| 2 | possible : déjà observé dans la profession, jamais dans le groupe | modéré : un client ou quelques salariés touchés, perte inférieure à 50 k€ |
| 3 | probable : déjà arrivé dans le groupe | grave : plusieurs clients ou de nombreux salariés touchés, perte de 50 k€ à 500 k€, atteinte à des données personnelles ou à la sûreté d'un site |
| 4 | quasi certain : l'événement redouté se produit déjà, de façon continue ou plusieurs fois par an | critique : perte d'un grand client, perte supérieure à 500 k€, paie ou activité de nombreux sites interrompue |

Sur la cartographie, un risque se place en **zone rouge** si sa probabilité et son impact sont tous deux au moins égaux à 3 (à traiter sans délai), en **zone orange** si l'un des deux seulement l'est (à traiter dans l'année), en **zone verte** sinon (à surveiller).

Aucune analyse juridique, aucun droit du travail et aucun développement d'apprentissage automatique ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – L'architecture actuelle et la doctrine Zero Trust (description par le service des systèmes d'information et extrait résumé de la doctrine, avril 2029)

**A. L'architecture actuelle**

| Situation | Description |
|---|---|
| Agents | application de pointage sur le téléphone personnel ; identification par le matricule et un code à quatre chiffres choisi à l'installation, jamais changé ; aucune adresse de messagerie professionnelle : les plannings et les consignes arrivent par SMS ou par les groupes de messagerie des chefs d'équipe |
| Chefs d'équipe | environ 500 chefs d'équipe ; environ 600 tablettes ouvertes par un compte unique par agence, dont le mot de passe, connu de tous, n'a pas changé depuis 2026 ; depuis la tablette, la session du logiciel de planification et de paie reste ouverte toute la journée ; les tablettes donnent aussi accès au portail des clients et à la messagerie de l'agence |
| Portail des clients | environ 5 000 comptes pour les 2 300 clients ; identifiant et simple mot de passe ; un même compte est souvent partagé par plusieurs salariés du client ; en février 2029, on a découvert qu'un ancien salarié d'un client consultait depuis trois mois les bons et les contrôles de qualité des sites de son ancien employeur |
| Capteurs | reliés aux réseaux sans fil des clients, ils transmettent leurs comptages à la plateforme de la jeune entreprise qui conduit le pilote ; une partie d'entre eux les transmettent en clair |
| Réseau des agences | un réseau unique dans chaque agence : postes des planificateurs, tablettes, imprimantes et accès sans fil des visiteurs (candidats, stagiaires) ; depuis n'importe quel équipement d'une agence, on peut joindre le progiciel de gestion intégré et les serveurs du siège |
| Bons d'intervention | « signés » par le représentant du client d'un trait de doigt sur l'écran de la tablette ou du téléphone ; le trait est enregistré comme une image jointe au bon, avec un nom saisi librement ; rien ne relie la signature au signataire ni ne permet de détecter une modification ultérieure du bon ; en 2028, une quarantaine de bons ont été contestés par des clients (« personne de chez nous n'a signé ») |

**B. La doctrine Zero Trust (résumé, par le service des systèmes d'information, de l'avis de l'ANSSI de 2021)**

- Aucune confiance n'est accordée par défaut à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau.
- Chaque demande d'accès est vérifiée selon l'identité de l'utilisateur, l'état de son équipement et le contexte, puis autorisée pour le seul besoin, et elle reste contrôlée.
- Le système est découpé en zones dont les échanges sont limités et surveillés.
- Le modèle est un cadre d'architecture qui se construit progressivement, et non un produit ; il complète la défense en profondeur sans la remplacer.

**C. La demande de M. Olivier QUERVANIL**

« Aujourd'hui, un code à quatre chiffres, une tablette d'agence ou un capteur branché chez un client suffisent pour entrer. Je veux une architecture où chaque accès se mérite, sans bloquer des agents qui pointent avec des téléphones anciens. »

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

### ANNEXE 3.5 – L'état de durabilité et ses données (note de M. Julien PRAVELOT, responsable de la RSE, avril 2029)

**A. Comment sont obtenus les chiffres publiés pour 2028**

L'état de durabilité de l'exercice 2028 a été publié en avril 2029. Ses chiffres sont collectés dans seize tableurs, un par agence, envoyés par courriel et recopiés à la main dans un tableur central ; deux personnes de la RSE y consacrent huit semaines par an.

| Donnée publiée | Source | Méthode |
|---|---|---|
| Eau consommée par les prestations | achats de produits d'entretien des agences, dans le progiciel de gestion intégré | volume de produits acheté multiplié par une dose d'eau par litre de produit, fixée en 2026 ; l'eau des sites, payée par les clients, n'est pas mesurée |
| Produits chimiques consommés | factures d'achats des agences | total des achats de l'année ; stocks des agences non pris en compte |
| Carburant des 900 véhicules de service | relevés des cartes de carburant, reçus chaque mois par courriel dans chaque agence | ressaisis dans le tableur de l'agence ; deux agences ont oublié trois mois, remplacés par une estimation |
| Nombre d'accidents du travail | extraction du logiciel de paie | 410 selon une extraction de janvier 2029, 440 selon une extraction de mars 2029 ; 410 a été publié, sans explication de l'écart |
| Heures de formation | extraction du logiciel de paie et tableurs des agences | trois agences comptent les heures prévues, et non les heures suivies |
| Part des agents à temps partiel | extraction du logiciel de paie | 72 % publiés ; calculée au 31 décembre dans dix agences et en moyenne sur l'année dans les six autres |

**B. Ce que j'observe**

- Dans cinq des seize tableurs, des formules ont été modifiées à la main ou remplacées par des valeurs.
- Aucun chiffre publié ne peut être rapproché de ses sources : on ne sait plus quel tableur, quelle version ni quelle extraction ont servi.
- Les consommations d'eau et de produits ne sont connues que par agence : aucune donnée n'est rattachée à un site.
- Le service des systèmes d'information n'a jamais été associé à la collecte ; les tableurs sont sur mon poste.

**C. La demande d'un grand client**

Un gestionnaire d'immeubles de bureaux, client de CLAIRVESSE sur 120 sites, prépare son propre état de durabilité. Il demande, pour chacun de ses sites, l'eau et les produits consommés par nos prestations en 2028, puis chaque trimestre à partir de 2029, ainsi que la méthode de calcul.

Aucun code d'exigence ni aucun point de données des ESRS, aucun calcul d'émissions et aucun assujettissement ne sont à déterminer ; aucune donnée de santé n'est à traiter.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des agents (identité, pointages géolocalisés, plannings, éléments de paie), des clients et des occupants des sites sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; un prestataire qui traite des données pour le compte d'un organisme est lié à lui par un contrat qui encadre ce traitement ; des passages comptés sans identifier les personnes ne sont pas des données personnelles |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Chaînes de blocs | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué…) ; ce n'est pas une norme d'exigences |
| Services de confiance | règlement (UE) n° 910/2014 (eIDAS), révisé par le règlement (UE) 2024/1183 du 11 avril 2024 (eIDAS 2), en vigueur | cadre européen de l'identification électronique et des services de confiance (signature électronique, cachet électronique, horodatage électronique) ; trois niveaux de signature électronique : simple ; avancée, liée au signataire de manière univoque, qui permet de l'identifier et de détecter toute modification ultérieure du document ; qualifiée, signature avancée créée par un dispositif qualifié de création de signature et reposant sur un certificat qualifié délivré par un prestataire de services de confiance qualifié, équivalente à une signature manuscrite |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, appréciation et traitement des risques, mesure de l'efficacité, amélioration continue ; ses mesures couvrent notamment le contrôle des accès, l'authentification, la cryptographie, la sécurité des réseaux et les relations avec les fournisseurs |
| Architecture de confiance | « Le modèle Zero Trust », avis de l'ANSSI (2021) | cadre d'architecture, et non produit : voir le résumé de l'annexe 3.4 B |
| Information en matière de durabilité | directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027 | les ESRS fixent le contenu d'un état de durabilité : des normes transversales et des normes thématiques (environnement : climat, pollution, eau, biodiversité, ressources et économie circulaire ; social : notamment le personnel de l'entreprise ; gouvernance) ; l'état repose sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvre, dans la mesure nécessaire, la chaîne de valeur ; les informations doivent être pertinentes et fidèles (complètes, neutres, précises), comparables, vérifiables et compréhensibles ; les indicateurs sont définis et calculés de façon cohérente dans le temps ; une estimation est admise si ses principales hypothèses et ses limites sont expliquées |

### Travail à faire

La chaîne qui va du pointage à la paie laisse passer des heures corrigées sans trace, une jeune entreprise propose d'inscrire les bons d'intervention sur un registre distribué, le terrain fait remonter des risques nouveaux, l'architecture accorde sa confiance à quiconque détient un code ou une tablette, et personne ne sait d'où viennent les chiffres de l'état de durabilité. La présidente vous demande d'auditer, de sécuriser et de fiabiliser le système d'information et ses données de durabilité. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – L'audit de la chaîne du pointage à la paie (2 points)**

Rédigez, à partir de l'annexe 3.1, le diagnostic de trois constats de l'audit de la chaîne du pointage à la paie, en précisant pour chacun le constat, le risque, la recommandation, la priorité et l'échéance. Présentez ensuite le plan et les règles de rédaction de la note de synthèse de deux pages au plus destinée à la présidente.

Aucun calcul de paie, aucun droit du travail, aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

**3.2 – Un registre distribué des bons d'intervention ? (1 point)**

Appréciez, à partir des annexes 3.2 et 3.6, la valeur ajoutée, les coûts et deux limites du registre proposé par NODALISSE, en le comparant à la solution centralisée du service des systèmes d'information, puis donnez votre recommandation.

Aucun développement de chaîne de blocs et aucune écriture ne sont attendus.

**3.3 – Les risques qui remontent du terrain (3,5 points)**

Après avoir présenté les quatre types de risques liés au système d'information (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier), classez selon ces types cinq risques tirés de l'annexe 3.3, en couvrant les quatre types. Positionnez chacun sur la cartographie de l'annexe 3.3 en justifiant sa probabilité et son impact, et proposez pour chacun une mesure de traitement. Appréciez enfin l'apport et une limite de l'outil d'IA proposé par HORVELIA.

Aucune analyse juridique et aucun droit du travail ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – Une architecture de confiance (3,5 points)**

Présentez les principes de l'architecture Zero Trust. Proposez ensuite, à partir des annexes 3.4 et 3.6, une architecture de confiance pour quatre situations (les agents, les chefs d'équipe, le portail des clients, les capteurs) en mobilisant l'authentification forte, l'accès conditionnel, la segmentation et le chiffrement, ainsi que la signature électronique des bons d'intervention. Indiquez enfin l'ordre de mise en œuvre et un indicateur d'efficacité de cette architecture, défini par sa formule, sa source, sa fréquence, sa cible et son axe.

Aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – Des données de durabilité fiables et traçables (3 points)**

Présentez, à partir des annexes 3.5 et 3.6, les exigences de collecte, de traçabilité et de fiabilité des données d'un état de durabilité conforme aux ESRS. Appliquez-les aux données environnementales et sociales du groupe, puis à la demande du grand client. Proposez enfin trois mesures relevant du système d'information et précisez le rôle de la DSI.

Aucun code d'exigence ni aucun point de données des ESRS, aucun calcul d'émissions et aucun assujettissement ne sont à déterminer.
