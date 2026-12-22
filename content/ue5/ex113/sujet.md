# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 113

**DOSSIER 2 – ORGANISER, ANALYSER ET VALORISER LES DONNÉES ET PILOTER LES COÛTS DU SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 38, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. TALMARÈNE Habitat est l'office public de l'habitat de la communauté d'agglomération de Talmarène, une ville moyenne du centre-est de la France : c'est un établissement public local à caractère industriel et commercial, dont l'origine remonte à 1929. Il est administré par un conseil d'administration où siègent des élus de l'agglomération, des personnalités qualifiées et des représentants des locataires. Bailleur social, il loue 11 000 logements répartis dans 380 résidences, où vivent environ 24 000 habitants, et il les gère depuis son siège et quatre agences de proximité. En 2027, il a quittancé 58 M€ de loyers, relogé 1 100 ménages et achevé la rénovation énergétique de 350 logements. Il emploie 260 collaborateurs, dont 70 gardiens d'immeubles. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « Talmarène Habitat 2032 », adopté par le conseil d'administration en décembre 2027, fixe quatre objectifs. Le premier est de rénover le patrimoine et de réduire les charges énergétiques des locataires. Le deuxième est d'améliorer le service rendu et la proximité, sans laisser de côté les locataires éloignés du numérique. Le troisième est de maîtriser les coûts de gestion et de sécuriser les données et les systèmes. Le quatrième est de conduire un numérique responsable. Le système d'information comprend un progiciel de gestion locative en mode SaaS (contrats de location, quittancement, encaissements, réclamations), un logiciel de gestion des interventions techniques, un outil de gestion du patrimoine, une gestion électronique des documents, un extranet et une application mobile pour les locataires, des tablettes pour les gardiens, un progiciel de gestion intégré pour la comptabilité et les achats, une messagerie et une bureautique en nuage. Les chaufferies collectives et les ascenseurs sont suivis à distance par les plateformes de leurs exploitants. La direction des systèmes d'information compte neuf personnes ; les serveurs, le réseau, les postes de travail et l'assistance aux utilisateurs sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 3,3 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la directrice générale, Mme Laurence BRISSANDRE ; le président du conseil d'administration est M. Alain HAUTBRIAND, vice-président de l'agglomération chargé de l'habitat. La directrice générale vous confie trois travaux : orienter, gouverner et faire évoluer le système d'information (dossier 1) ; organiser, analyser et valoriser les données et piloter les coûts du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de TALMARÈNE Habitat et chiffres clés

TALMARÈNE Habitat est l'office public de l'habitat de la communauté d'agglomération de Talmarène, ville moyenne du centre-est de la France où se trouve son siège. C'est un établissement public local à caractère industriel et commercial, dont l'origine remonte à 1929. Il est administré par un conseil d'administration où siègent des élus de l'agglomération, des personnalités qualifiées et des représentants des locataires ; ce conseil est présidé par M. Alain HAUTBRIAND, vice-président de l'agglomération chargé de l'habitat. L'office est dirigé par Mme Laurence BRISSANDRE, directrice générale, entourée d'un comité de direction ; le directeur (la directrice) des systèmes d'information, en fonction depuis janvier 2028, en est membre et lui est rattaché(e). L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**TALMARÈNE Habitat en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Patrimoine | 11 000 logements dans 380 résidences (immeubles collectifs et quelques maisons individuelles) ; environ 24 000 habitants |
| Implantations | le siège, à Talmarène, et quatre agences de proximité : l'agence des Coteaux, l'agence du Plateau, l'agence des Rives et l'agence des Forges |
| Loyers quittancés | 58 M€ |
| Ménages relogés (nouvelles locations) | 1 100 |
| Logements dont la rénovation énergétique a été achevée | 350 |
| Collaborateurs au 31 décembre 2027 | 260, dont 70 gardiens d'immeubles |
| Direction des systèmes d'information (DSI) | 9 personnes, au siège |
| Dépenses du système d'information | environ 3,3 M€ |

**Le système d'information en quelques lignes**

- **Les applications** : un progiciel de gestion locative en mode SaaS, édité par BAILORNE (contrats de location, quittancement, encaissements, réclamations) ; un logiciel de gestion des interventions techniques, du même éditeur, dont un module mobile équipe les tablettes des gardiens ; un outil de gestion du patrimoine ; une gestion électronique des documents ; un extranet et une application mobile pour les locataires ; un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ; une messagerie et une bureautique en nuage.
- **Les systèmes techniques des bâtiments** : les chaufferies collectives et les ascenseurs sont suivis à distance par les plateformes de leurs exploitants.
- **L'exploitation** : les serveurs, le réseau, les postes de travail et l'assistance aux utilisateurs sont confiés à l'entreprise de services du numérique (ESN) TRÉVANSYS.

**Le plan « Talmarène Habitat 2032 » (décembre 2027)**

1. Rénover le patrimoine et réduire les charges énergétiques des locataires.
2. Améliorer le service rendu et la proximité, sans laisser de côté les locataires éloignés du numérique.
3. Maîtriser les coûts de gestion et sécuriser les données et les systèmes.
4. Conduire un numérique responsable.

### ANNEXE 2.1 – Combien de logements avons-nous ? (note de Mme Mélanie TORVESSAC, contrôleuse de gestion, et comparaison des sources, février 2028)

**A. La note de la contrôleuse de gestion**

En préparant le rapport d'activité de 2027, j'ai demandé à chaque direction le nombre de logements de l'office. J'ai obtenu quatre réponses différentes, selon l'application consultée.

- **Des logements sortis du patrimoine encore actifs** : une résidence de 120 logements a été démolie en 2026 et 30 logements ont été vendus à leurs occupants en 2026 et 2027. Ces 150 logements ont été clôturés dans l'outil de gestion du patrimoine, mais ils sont restés actifs dans le progiciel de gestion locative et dans le logiciel des interventions. Le rapport d'activité de 2026, tiré du progiciel, annonçait 11 150 logements.
- **Des identifiants différents d'une application à l'autre** : l'outil de gestion du patrimoine identifie un logement par un code de douze caractères (résidence, bâtiment, escalier, logement) ; le progiciel de gestion locative par un numéro de lot à six chiffres ; le logiciel des interventions par l'adresse et l'étage ; les tableurs de la maîtrise d'ouvrage par le nom de la résidence et le numéro de la porte. Aucune table ne fait le lien. Dans le logiciel des interventions, environ 150 logements rénovés ont été recréés sous une nouvelle adresse après leurs travaux : ils y figurent deux fois.
- **Des surfaces ressaisies après les rénovations** : après une rénovation, la maîtrise d'ouvrage fait remesurer les logements et note la nouvelle surface habitable dans ses tableurs ; l'agence la reporte parfois dans le progiciel, jamais dans l'outil de gestion du patrimoine. Pour environ 600 logements rénovés depuis 2025, dont les 350 achevés en 2027, la surface diffère entre l'outil de gestion du patrimoine et le progiciel.
- **Des étiquettes énergétiques incomplètes ou périmées** : les 350 logements rénovés en 2027 portent encore, dans l'outil de gestion du patrimoine, l'étiquette énergétique d'avant les travaux ; leur nouvelle étiquette ne figure que dans les tableurs de la maîtrise d'ouvrage.
- **Des équipements comptés deux fois** : le logiciel des interventions compte 300 chaudières individuelles et 20 ascenseurs de plus que l'outil de gestion du patrimoine ; les techniciens créent un nouvel équipement à chaque remplacement, sans clôturer l'ancien.
- **Personne n'en répond** : chaque direction corrige « ses » données dans « son » application quand elle en a besoin ; aucune n'est chargée de dire quelle valeur fait foi, et aucune règle n'est écrite.
- **Des projets qui en dépendent** : la maîtrise d'ouvrage envisage d'étendre les maquettes numériques à toutes les résidences, et la direction du patrimoine d'installer des capteurs dans les logements. Chaque maquette, chaque équipement et chaque mesure devront être rattachés sans ambiguïté à une résidence et à un logement.

Ma conclusion : « Selon l'application, le coût de gestion par logement, le taux de vacance ou la part des logements rénovés changent. Je ne sais plus quel chiffre présenter au conseil d'administration. »

**B. La comparaison des sources (au 31 décembre 2027)**

| Donnée | Outil de gestion du patrimoine | Progiciel de gestion locative (BAILORNE) | Logiciel des interventions (BAILORNE) | Tableurs de la maîtrise d'ouvrage |
|---|---|---|---|---|
| Logements actifs | 11 000 | 11 150 | 11 300 | logements rénovés depuis 2020 et logements à rénover d'ici 2032 seulement |
| Résidences | 380 | 381 (résidence démolie encore active) | 384 (trois résidences rénovées recréées sous une nouvelle adresse) | — |
| Identifiant du logement | code de douze caractères | numéro de lot à six chiffres | adresse et étage | nom de la résidence et numéro de la porte |
| Surface habitable | surface d'origine, jamais mise à jour | surface reportée par l'agence, parfois | non suivie | surface remesurée après rénovation |
| Étiquette énergétique | renseignée pour 9 000 logements, d'avant travaux pour les logements rénovés en 2027 | renseignée pour 7 000 logements | non suivie | étiquette après travaux des logements rénovés |
| Chaudières individuelles | 2 400 | — | 2 700 | — |
| Ascenseurs | 210 | — | 230 | — |
| Qui saisit ? | direction du patrimoine | agences | techniciens, centre d'appels | maîtrise d'ouvrage |

Aucun calcul n'est attendu, et aucun modèle de données n'est à construire.

### ANNEXE 2.2 – Vacance et délais de relocation (tableau de 2027 par agence et note de Mme Sylvie ORDANCHE, directrice de la clientèle, février 2028)

**A. La vacance et la relocation par agence**

| Agence | Logements | Logements vacants au 31/12/2027 | Taux de vacance 2025 | Taux de vacance 2027 | Délai moyen de relocation 2025 (jours) | Délai moyen de relocation 2027 (jours) | Part des logements vacants en travaux de remise en état | Durée moyenne des travaux de remise en état (jours) | Part des propositions de logement refusées par les candidats | Logements reloués en 2027 |
|---|---|---|---|---|---|---|---|---|---|---|
| Coteaux | 3 200 | 64 | 2 % | 2 % | 35 | 30 | 50 % | 20 | 15 % | 320 |
| Plateau | 2 600 | 78 | 3 % | 3 % | 40 | 35 | 45 % | 25 | 20 % | 260 |
| Rives | 2 800 | 196 | 4 % | 7 % | 45 | 70 | 20 % | 15 | 45 % | 280 |
| Forges | 2 400 | 96 | 4 % | 4 % | 40 | 45 | 50 % | 25 | 20 % | 240 |
| **Office** | **11 000** | **434** | **3 %** | **environ 4 %** | **40** | **45** | **environ 35 %** | — | **environ 25 %** | **1 100** |

Le taux de vacance rapporte les logements vacants au 31 décembre aux logements de l'agence ; le délai moyen de relocation est une moyenne des logements reloués dans l'année ; les parts et les moyennes de l'office sont déjà calculées.

**B. Comment ces chiffres sont produits**

- Chaque mois, chaque agence extrait à la main les départs et les nouvelles locations du progiciel de gestion locative, et les travaux de remise en état du logiciel des interventions ; elle les copie dans son propre tableur et l'envoie à la direction de la clientèle vers le 15 du mois suivant. Une assistante met deux jours à réunir les quatre fichiers.
- Les quatre tableurs ne comptent pas le délai de relocation de la même façon : les agences des Coteaux et du Plateau le comptent à partir de la fin des travaux de remise en état, les agences des Rives et des Forges à partir du départ du locataire.
- Les motifs de refus des propositions sont notés en texte libre, quand ils le sont. Selon l'agence des Rives, les candidats invoquent surtout le montant des charges de chauffage et l'image de certaines résidences ; les trois quarts de ses logements vacants se trouvent dans quatre résidences des années 1960 non encore rénovées, classées E ou F dans l'outil de gestion du patrimoine.

**C. Les positions**

- **Mme Sylvie ORDANCHE, directrice de la clientèle** : « La vacance vient des travaux trop longs. Il faut presser les entreprises de remise en état. »
- **Mme Nadia ROUQUEVILLE, responsable de l'agence des Forges** : « Je voudrais voir chaque matin mes logements vacants, depuis quand et pourquoi, sans attendre le fichier du siège. »
- **Le responsable de l'agence des Rives** : « Donnez-nous un outil où chacun construit ses propres tableaux, comme les grands bailleurs. »
- **Mme Mélanie TORVESSAC, contrôleuse de gestion** : « Si chaque agence fait ses tableaux, nous aurons quatre taux de vacance au lieu d'un. »

Aucun calcul statistique et aucune requête ne sont attendus ; aucun produit logiciel n'est à choisir.

### ANNEXE 2.3 – Les maquettes et les données du patrimoine (note de M. Fabien LACHAUVIER, directeur de la maîtrise d'ouvrage, et extraits de contrats, février 2028)

**A. La note du directeur de la maîtrise d'ouvrage**

- **Les maquettes numériques** : depuis 2020, les architectes et les bureaux d'études de chaque opération remettent une maquette numérique de la résidence rénovée (bâti, réseaux, équipements, locaux techniques). L'office en possède 40. Elles sont hébergées sur la plateforme en ligne d'un éditeur, à laquelle la maîtrise d'ouvrage s'est abonnée en 2022, dans un format propre à cet éditeur ; la plateforme ne permet d'en exporter que des images et des documents PDF. L'abonnement arrive à échéance en décembre 2028. Aucune maquette n'a été mise à jour après les interventions réalisées depuis la livraison des travaux.
- **Ce que les maquettes ont apporté** : lors des études de rénovation de 2027, l'équipe a retrouvé dans les maquettes le tracé des réseaux et l'emplacement des équipements, et elle a évité de nombreux relevés sur place. Le programme de rénovation prévoit environ 2 000 logements à rénover d'ici 2032.
- **L'historique des interventions** : le logiciel des interventions conserve vingt ans d'historique (2008 à 2027), soit environ 700 000 interventions (date, logement, équipement, nature, entreprise, délai, coût). Les interventions de 2008 à 2014 ont été reprises en 2015, lors du changement de logiciel, sans l'équipement concerné. Aucune analyse n'en a jamais été tirée.
- **Les données de consommation de chauffage** : l'exploitant des 120 chaufferies collectives relève heure par heure, sur sa plateforme, la consommation et les températures de chaque chaufferie. L'office ne reçoit qu'un bilan annuel en PDF. L'exploitant utilise ces données pour régler les installations et préparer ses propres offres.
- **Une proposition** : THERMAVIGE, énergéticien, propose d'étudier gratuitement l'ordre de rénovation des résidences, à partir des maquettes, de l'historique des interventions et des données de consommation. En échange, il demande le droit de réutiliser ces données, sans limite de durée, pour enrichir sa base de références et vendre ses services à d'autres bailleurs.
- **Des plans consultables sans restriction** : les plans des locaux techniques (chaufferies, locaux des compteurs, accès aux toitures) contenus dans les maquettes sont consultables par toute personne disposant du lien de partage ; 25 entreprises (architectes, bureaux d'études, entreprises de travaux) y ont encore accès, y compris pour des chantiers terminés depuis plusieurs années.
- **Mon inquiétude** : « Nous avons payé ces maquettes et ces données, mais je ne sais dire ni à qui elles appartiennent, ni comment les récupérer, ni ce qu'elles valent. »

**B. Extraits de contrats**

| Contrat | Clause reproduite | Ce que le contrat ne prévoit pas |
|---|---|---|
| Abonnement à la plateforme de maquettes (2022-2028) | « Le client dispose d'un droit d'accès à la plateforme pendant la durée de l'abonnement. Les fichiers déposés sont conservés au format natif de la plateforme. » | la propriété des maquettes, leur restitution en fin d'abonnement, leur format |
| Contrats des architectes et des bureaux d'études (opérations de 2020 à 2027) | « Le titulaire remet une maquette numérique de l'ouvrage à la réception des travaux. » | le format de la maquette, sa mise à jour, son usage par l'office et par des tiers |
| Contrat d'exploitation des chaufferies (2021-2029) | « L'exploitant assure le suivi à distance des installations et remet chaque année au client un bilan des consommations. » | l'accès de l'office aux données détaillées, leur usage par l'exploitant, leur restitution en fin de contrat |

Aucune analyse juridique des contrats et aucune valorisation chiffrée des données ne sont attendues.

### ANNEXE 2.4 – Le coût du système d'information (tableau et constats de Mme Isabelle VALPRÉAU, directrice administrative et financière, février 2028)

**A. Les dépenses du système d'information (en milliers d'euros, sommes rondes)**

| Nature | 2025 | 2026 | 2027 |
|---|---|---|---|
| Abonnements SaaS (progiciel de gestion locative, logiciel des interventions, plateforme des maquettes, messagerie et bureautique en nuage) | 700 | 780 | 860 |
| Entreprise de services du numérique TRÉVANSYS (serveurs, réseau, postes de travail, assistance aux utilisateurs) | 900 | 920 | 940 |
| Licences (outil de gestion du patrimoine, PGI, gestion électronique des documents, autres logiciels) | 400 | 420 | 450 |
| Impressions et envois des avis d'échéance | 230 | 240 | 250 |
| Téléphonie fixe et mobile | 150 | 160 | 170 |
| Personnel de la DSI (9 personnes) | 600 | 620 | 630 |
| **Total** | **2 980** | **3 140** | **3 300** |
| Coût du système d'information rapporté au logement géré (11 000 logements), déjà calculé | 271 € | 285 € | 300 € |

Repère (valeur pédagogique fictive) : 280 € par logement géré pour des bailleurs sociaux de taille comparable.

**B. Les constats de la directrice administrative et financière**

- **Des comptes payés pour rien** : le progiciel de gestion locative est facturé par utilisateur nommé, environ 1 k€ par compte et par an ; 240 comptes sont payés pour 190 utilisateurs actifs. Les comptes des salariés partis, des stagiaires et des intérimaires ne sont jamais fermés. On compte aussi 290 comptes de messagerie et de bureautique pour 260 collaborateurs.
- **Des avis d'échéance toujours imprimés** : chaque mois, l'avis d'échéance est imprimé et envoyé à tous les ménages, sauf à ceux qui l'ont expressément refusé. Ainsi, 40 % des ménages locataires reçoivent un avis papier alors qu'ils ont un compte sur l'extranet ou l'application, où le même avis est disponible.
- **Une téléphonie mobile éclatée** : 330 lignes mobiles (pour 260 collaborateurs et 70 tablettes) sont réparties entre trois contrats, signés à des dates différentes par trois directions avec trois opérateurs ; une quarantaine de lignes n'ont servi ni à appeler ni à transmettre des données depuis six mois.
- **Des dépenses engagées hors de la DSI** : l'abonnement à la plateforme des maquettes a été souscrit par la maîtrise d'ouvrage, et deux des trois contrats de téléphonie mobile par des directions ; la DSI ne voit pas ces factures.
- **Aucun tableau de bord des coûts** : la direction administrative et financière suit les factures dans le PGI, fournisseur par fournisseur ; personne ne suit les dépenses par nature ni l'usage des comptes et des lignes.
- **Sa demande** : « Le plan nous demande de maîtriser les coûts de gestion. Je ne veux pas couper au hasard : dites-moi où agir et comment suivre les résultats. »

Additions simples seulement : aucune analyse d'écarts, aucun coût complet, aucune règle comptable et aucun calcul actualisé ne sont attendus.

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et statut | Ce qu'il faut en retenir |
|---|---|---|
| Qualité des données | ISO/IEC 25012 (2008), modèle de qualité des données | norme qui décrit les caractéristiques de la qualité des données, dont l'exactitude, la complétude, la cohérence, l'actualité et l'accessibilité |
| Gestion des données | DAMA-DMBOK (*Data Management Body of Knowledge*), DAMA International, 2e édition (2017), révision lancée en 2024 | référentiel de bonnes pratiques, ni norme ni logiciel : il organise la gestion des données en onze domaines (dont la qualité des données, les métadonnées, les données de référence et les données maîtres) autour de la gouvernance des données ; il décrit notamment les rôles de propriétaire et d'intendant des données |
| Accès aux données et changement de fournisseur | règlement (UE) 2023/2854 (Data Act), applicable depuis le 12 septembre 2025 | il organise l'accès aux données produites par les objets connectés et facilite le changement de fournisseur de services en nuage (portabilité) ; aucune analyse juridique n'est attendue |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des locataires, des candidats à un logement et des salariés sont protégées : elles sont collectées pour une finalité déterminée, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et sécurisées ; aucune analyse juridique n'est attendue |

### Travail à faire

TALMARÈNE Habitat ne sait pas dire combien de logements il gère : ses applications se contredisent et personne ne répond de leurs données. La vacance progresse dans une agence sans que l'on sache pourquoi, les chiffres sont réunis à la main dans quatre tableurs, et les agences réclament un outil en libre-service. Les maquettes et les données du patrimoine sont détenues par des tiers et convoitées par un énergéticien, et les dépenses du système d'information augmentent sans être pilotées. Mme BRISSANDRE vous demande d'organiser, d'analyser et de valoriser les données et de piloter les coûts du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les données de référence du patrimoine (4 points)**

Relevez, à partir de l'annexe 2.1, trois défauts de l'organisation des données du patrimoine, en rattachant chacun à une dimension de la qualité des données. Proposez ensuite une organisation des données de référence du patrimoine (identifiant unique, application maîtresse, circulation vers les autres applications, responsables), un dictionnaire de données de quatre entrées pour l'objet « logement », chacune précisée par sa définition, son format, sa règle de contrôle, sa source et son propriétaire, et le cycle de vie de l'objet « logement ». Aucun modèle de données n'est demandé.

**2.2 – La vacance et l'outil décisionnel en libre-service (4 points)**

Formulez, à partir de l'annexe 2.2, trois constats sur la vacance et les délais de relocation, puis appréciez l'affirmation de la directrice de la clientèle. Proposez ensuite aux agences un outil décisionnel en libre-service : ses apports, deux conditions de sa réussite et deux limites. Aucun calcul statistique, aucune requête et aucun choix de produit ne sont demandés.

**2.3 – Le patrimoine immatériel des données du patrimoine (2,5 points)**

Montrez, à partir de l'annexe 2.3, en quoi les maquettes numériques, l'historique des interventions et les données de consommation de chauffage constituent un patrimoine immatériel de l'office. Appréciez leur valeur et trois risques qui pèsent sur elles, puis proposez trois mesures pour les protéger et les valoriser, en vous prononçant sur la proposition de THERMAVIGE. Aucune analyse juridique et aucune valorisation chiffrée ne sont demandées.

**2.4 – Le pilotage des coûts du système d'information (2,5 points)**

Analysez, à partir de l'annexe 2.4, les coûts du système d'information de TALMARÈNE Habitat en formulant trois constats. Proposez trois leviers d'optimisation, chacun avec son responsable, puis deux indicateurs pour suivre les coûts et leur optimisation, précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune analyse d'écarts et aucun coût complet ne sont demandés.
