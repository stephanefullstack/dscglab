# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 86

**DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES OUVRAGES ET DES AFFAIRES (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 29, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mai 2028. ARCAVÈNE Ingénierie est une société coopérative de production (SCOP) constituée en société anonyme, créée en 1979 par douze ingénieurs à Brécéval, une métropole du Sud-Est. Ses salariés associés détiennent la majorité du capital et élisent le conseil d'administration. Bureau d'études spécialisé dans les structures et les ouvrages d'art, elle conçoit des ponts, des passerelles, des murs de soutènement et des structures de bâtiments, et elle inspecte et diagnostique des ouvrages existants pour des collectivités, des gestionnaires de réseaux et des promoteurs. En 2027, ARCAVÈNE a réalisé un chiffre d'affaires de 58 M€ sur 2 400 affaires et employé 480 salariés, dont 310 associés, au siège et dans neuf agences. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « ARCAVÈNE 2032 », adopté par l'assemblée générale des associés en décembre 2027, fixe quatre objectifs. Le premier est de transmettre les savoirs des soixante ingénieurs seniors qui partiront à la retraite d'ici 2032. Le deuxième est de ramener de 30 % à 15 % la part des affaires dont les heures dépassent le budget. Le troisième est d'offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages, maquettes et rapports d'inspection compris. Le quatrième est de sécuriser le système d'information et d'en réduire l'empreinte environnementale. Le système d'information s'est construit agence par agence : un progiciel de gestion des affaires commun, des logiciels de calcul et de maquette numérique, une application d'inspection sur tablette, des serveurs de fichiers dans chaque agence et de nombreux tableurs.

Vous êtes directeur (directrice) des systèmes d'information d'ARCAVÈNE depuis janvier 2028, chargé(e) de créer une direction des systèmes d'information commune au siège et aux agences. Vous rendez compte à la présidente-directrice générale, Mme Clémence ORTALIVE. Elle vous demande trois travaux : planifier le SI, l'organiser et préserver les savoirs de l'entreprise (dossier 1) ; organiser, analyser et gouverner les données des ouvrages et des affaires (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ARCAVÈNE Ingénierie et chiffres clés

ARCAVÈNE Ingénierie est une société coopérative de production (SCOP) constituée en société anonyme, créée en 1979 par douze ingénieurs à Brécéval, une métropole du Sud-Est. Les salariés associés détiennent la majorité du capital ; chaque associé dispose d'une voix à l'assemblée générale des associés, quel que soit le capital qu'il détient. Le siège est à Brécéval ; les neuf agences, désignées « agence n° 1 » à « agence n° 9 », sont implantées dans le quart sud-est du pays. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Les instances**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale des associés | les 310 salariés associés, selon le principe « une personne, une voix » ; elle a adopté le plan « ARCAVÈNE 2032 » en décembre 2027 |
| Conseil d'administration | 12 membres élus par les associés |
| Présidente-directrice générale | Mme Clémence ORTALIVE, ingénieure, élue en 2024 |
| Comité de direction | la présidente-directrice générale ; Mme Hélène CASTRAVEL, directrice technique ; M. Raphaël DORSANGE, directeur des agences ; Mme Sylvie MONTRABEL, directrice administrative et financière ; M. Patrice LORVEZAN, directeur des ressources humaines ; le directeur (la directrice) des systèmes d'information, depuis janvier 2028 |

**Les métiers et les clients**

- **Conception d'ouvrages neufs** : ponts, passerelles et murs de soutènement (études, calculs, plans, maquettes numériques, suivi des travaux).
- **Inspection et diagnostic d'ouvrages existants** : visites, relevés des désordres, rapports d'inspection, diagnostics, projets de réparation.
- **Structures de bâtiments** : calcul et plans des structures de bâtiments.
- **Clients** : des collectivités, des gestionnaires de réseaux (routes, voies ferrées, voies d'eau), des promoteurs et des entreprises.

**L'activité en 2027**

| Donnée | Valeur |
|---|---|
| Chiffre d'affaires | 58 M€ |
| Répartition du chiffre d'affaires par activité | conception d'ouvrages neufs 55 % ; inspection et diagnostic d'ouvrages existants 30 % ; structures de bâtiments 15 % |
| Répartition du chiffre d'affaires par client | collectivités 50 % ; gestionnaires de réseaux 30 % ; promoteurs et entreprises 20 % |
| Affaires en cours ou terminées dans l'année | 2 400 |
| Ouvrages inspectés | 1 800 |
| Heures produites | 620 000 |
| Part des affaires dont les heures ont dépassé le budget | 30 % |

**L'effectif au 31/12/2027**

| Donnée | Valeur |
|---|---|
| Salariés | 480, dont 310 associés |
| Ingénieurs et techniciens (projeteurs compris) | 400 |
| Fonctions administratives et de support | 80, dont 12 informaticiens |
| Ingénieurs seniors qui partiront à la retraite d'ici 2032 | 60 |

**L'informatique**

- **Douze informaticiens** : huit au siège ; quatre dans les agences n° 1, n° 3, n° 5 et n° 8, rattachés aux directeurs de ces agences.
- **Un référent informatique volontaire** dans chacune des neuf agences : un ingénieur ou un technicien qui aide ses collègues en plus de son travail.
- **Dépenses du système d'information en 2027** : environ 3 M€, dont près de la moitié en licences de logiciels de calcul et de maquette numérique.

**Le système d'information en quelques lignes**

- **Gestion des affaires** : le progiciel GESTARC, commun depuis 2016 (temps passés, budgets d'heures, facturation, liaison avec la comptabilité).
- **Conception** : des logiciels de calcul de structures et de maquette numérique, sous licences, installés sur des stations graphiques ; deux serveurs de calcul au siège.
- **Inspection** : l'application OUVRASCOPE, sur tablette, développée en 2015 par un prestataire, qui produit les rapports d'inspection.
- **Documents** : un serveur de fichiers au siège et dans chaque agence (plans, notes de calcul, rapports, photos), sans gestion électronique des documents.
- **Bureautique** : messagerie et bureautique en nuage ; de nombreux tableurs d'agence.
- **Infrastructures** : une salle informatique au siège.
- Les agences ont acheté seules une partie de leurs outils.

**Le plan « ARCAVÈNE 2032 » (décembre 2027)**

1. Transmettre les savoirs des 60 ingénieurs seniors qui partiront à la retraite d'ici 2032.
2. Ramener de 30 % à 15 % la part des affaires dont les heures dépassent le budget.
3. Offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages, maquettes et rapports d'inspection compris.
4. Sécuriser le système d'information et en réduire l'empreinte environnementale.

### ANNEXE 2.1 – Les inspections d'ouvrages (note de M. Thibault SALANÇON, responsable de l'activité d'inspection et de diagnostic, avril 2028)

**A. Ce dont l'activité d'inspection a besoin**

- En 2027, nos inspecteurs ont inspecté 1 800 ouvrages : des ponts, des passerelles et des murs de soutènement appartenant à des collectivités, à des gestionnaires de réseaux et à des entreprises. Chaque inspection est saisie sur tablette dans l'application OUVRASCOPE, qui produit le rapport d'inspection.
- OUVRASCOPE tient une fiche par ouvrage, mais chaque agence crée ses propres fiches : un même pont, inspecté successivement par deux agences, peut avoir deux fiches sous deux noms différents.
- La note globale de l'ouvrage (de 1, bon état, à 4, état critique) est remplacée dans la fiche à chaque inspection : la note précédente ne se retrouve que dans les anciens rapports.
- Les désordres (fissures, corrosion des armatures, affouillement des fondations, éclatement du béton, infiltrations…) sont décrits en texte libre dans le rapport. Pour savoir si une fissure relevée en 2021 s'est aggravée en 2027, il faut relire tous les rapports de l'ouvrage.
- Une inspection n'est reliée à aucune affaire de GESTARC : on ne sait pas, à partir d'OUVRASCOPE, sur quelle affaire elle a été réalisée.
- Je demande deux choses : **suivre, pour chaque ouvrage, l'évolution de la gravité de chaque désordre d'une inspection à l'autre**, et **fournir à chaque maître d'ouvrage la liste de ses ouvrages, avec la dernière note globale et les désordres les plus graves**, comme le prévoit le troisième objectif d'« ARCAVÈNE 2032 ». Je souhaite que le modèle des données soit établi et validé par les inspecteurs avant toute nouvelle version de l'application.

**B. Les règles de gestion**

- **RG1** – Un maître d'ouvrage est identifié par un code ; on connaît son nom, son type (collectivité, gestionnaire de réseau, promoteur ou entreprise) et sa ville. Un maître d'ouvrage enregistré possède au moins un ouvrage.
- **RG2** – Un ouvrage est identifié par un code unique pour toute l'entreprise ; on connaît son nom, son type (pont, passerelle, mur de soutènement), son matériau principal, son année de construction et sa commune. Il appartient à un seul maître d'ouvrage. Un ouvrage peut être inspecté de nombreuses fois ; un ouvrage conçu par ARCAVÈNE peut n'avoir encore jamais été inspecté.
- **RG3** – Une affaire est identifiée par le numéro que lui attribue GESTARC ; on connaît son intitulé, l'agence qui la conduit et sa date d'ouverture. Une affaire d'inspection peut comprendre de nombreuses inspections, par exemple celles de tous les ponts d'une collectivité ; une affaire de conception n'en comprend aucune.
- **RG4** – Un ingénieur est identifié par son matricule ; on connaît son nom, son prénom, son agence et son niveau de qualification en inspection.
- **RG5** – Une inspection est identifiée par un numéro ; on connaît sa date, son type (visite annuelle, inspection détaillée), la note globale attribuée à l'ouvrage à l'issue de l'inspection et la date de remise du rapport. Elle porte sur un seul ouvrage et elle est rattachée à une seule affaire. Chaque inspection donne lieu à un seul rapport, qui n'existe pas sans elle.
- **RG6** – Une inspection est conduite par un ou plusieurs ingénieurs ; l'un d'eux en est le responsable et signe le rapport. Un ingénieur peut participer à de nombreuses inspections, ou à aucune s'il travaille seulement en conception ; il peut n'avoir jamais été responsable d'une inspection.
- **RG7** – Un désordre est identifié par un numéro ; on connaît la partie de l'ouvrage où il se trouve (pile, culée, tablier, voûte, parement…) et sa description. Il affecte un seul ouvrage, qui peut n'en présenter aucun. Il relève d'une seule catégorie (fissuration, corrosion des armatures, affouillement, éclatement du béton, infiltration…), identifiée par un code et décrite par un libellé ; la liste des catégories est commune à toutes les agences depuis 2027, et une catégorie peut n'être encore associée à aucun désordre.
- **RG8** – Un désordre est enregistré à la première inspection qui le constate, puis il est revu à chaque inspection suivante de l'ouvrage : à chaque inspection, l'inspecteur lui attribue une note de gravité, selon l'échelle commune adoptée en 2027 (de 1, sans gravité, à 4, intervention urgente), et peut ajouter une observation. Une inspection peut ne constater aucun désordre.

Les types de maîtres d'ouvrage, d'ouvrages et d'inspections, les matériaux, les agences et les niveaux de qualification ne sont pas à modéliser en entités.

### ANNEXE 2.2 – Les dépassements d'heures en 2027 (note de Mme Gaëlle VERNOUSSE, contrôleuse de gestion, avril 2028)

**A. Définitions et source**

- Les salariés saisissent leurs temps chaque semaine dans GESTARC, affaire par affaire. Une affaire est **en dépassement** quand les heures saisies dépassent son budget d'heures. GESTARC compare les heures au **dernier budget enregistré** : le budget initial, ou le budget revu quand la mission a été modifiée et que la modification a été acceptée par le client.
- Une mission est **modifiée** quand le client demande en cours d'affaire une variante, un calcul, une visite ou une réunion supplémentaires. Les modifications ont été relevées à partir des comptes rendus de réunion d'affaire : ce relevé peut être incomplet.
- En 2027, les heures de dépassement atteignent environ 47 000, soit près de 8 % des 620 000 heures produites.
- Les tableaux portent sur les 2 400 affaires de 2027. Les parts et les heures sont arrondies et données ; aucun calcul n'est nécessaire.

**B. Les dépassements selon l'activité**

| Activité | Affaires | Part des heures produites | Part des affaires en dépassement | Dépassement moyen d'une affaire en dépassement | Part des heures de dépassement de l'entreprise |
|---|---|---|---|---|---|
| Conception d'ouvrages neufs | 600 | 55 % | 40 % | 135 h | 70 % |
| Inspection et diagnostic | 1 400 | 30 % | 30 % | 30 h | 25 % |
| Structures de bâtiments | 400 | 15 % | 15 % | 40 h | 5 % |
| **Ensemble** | **2 400** | **100 %** | **30 %** | **65 h** | **100 %** |

**C. Les dépassements selon la taille de l'affaire (budget d'heures initial)**

| Taille | Affaires | Part des affaires en dépassement | Dépassement moyen d'une affaire en dépassement | Dépassement moyen, en part du budget | Part des heures de dépassement de l'entreprise |
|---|---|---|---|---|---|
| Moins de 100 h | 1 000, dont 750 affaires d'inspection | 36 % | 15 h | 30 % | 10 % |
| De 100 à 500 h | 1 000 | 28 % | 50 h | 20 % | 30 % |
| Plus de 500 h | 400 | 20 % | 350 h | 25 % | 60 % |

**D. Les dépassements selon l'évolution de la mission en cours d'affaire**

| Mission | Affaires | Part des affaires en dépassement | Dépassement moyen d'une affaire en dépassement | Part des heures de dépassement de l'entreprise |
|---|---|---|---|---|
| Mission inchangée | 1 500 | 20 % | 45 h | 30 % |
| Mission modifiée, budget d'heures revu | 400 | 15 % | 40 h | 5 % |
| Mission modifiée, budget d'heures non revu | 500 | 72 % | 85 h | 65 % |

**E. La part des affaires en dépassement selon l'agence**

| Agence | n° 1 | n° 2 | n° 3 | n° 4 | n° 5 | n° 6 | n° 7 | n° 8 | n° 9 |
|---|---|---|---|---|---|---|---|---|---|
| Affaires | 400 | 250 | 300 | 250 | 250 | 200 | 250 | 300 | 200 |
| Selon GESTARC | 25 % | 24 % | 30 % | 40 % | 30 % | 40 % | 36 % | 25 % | 25 % |
| Selon le tableau de bord de l'agence | 22 % | 24 % | non calculée | 25 % | 30 % | 30 % | 20 % | 25 % | non calculée |

Les tableaux de bord des agences n'appliquent pas tous la même définition : l'agence n° 1 exclut les affaires ouvertes dans l'année ; l'agence n° 4 compare les heures au budget qu'elle a revu elle-même, sans accord du client ; l'agence n° 6 ne compte que les affaires terminées ; l'agence n° 7 ne compte que les dépassements de plus de 10 % du budget ; les agences n° 3 et n° 9 suivent des heures, et non des affaires.

**F. L'évolution depuis 2024**

| Année | 2024 | 2025 | 2026 | 2027 |
|---|---|---|---|---|
| Affaires | 2 200 | 2 250 | 2 300 | 2 400 |
| Part des affaires en dépassement | 22 % | 24 % | 27 % | 30 % |
| Heures de dépassement | 30 000 | 35 000 | 41 000 | 47 000 |
| Part des affaires dont la mission a été modifiée sans que le budget d'heures soit revu | 12 % | 14 % | 17 % | 21 % |

**G. Le suivi actuel des heures dans les agences**

- Chaque agence suit ses affaires dans son propre tableur : au début de chaque mois, elle extrait les heures du mois précédent de GESTARC, les colle dans son tableur, que des macros mettent en forme, puis elle l'envoie au siège.
- Il circule plusieurs versions de chaque tableur : des chefs de projet en gardent une copie qu'ils complètent à la main. Les neuf tableurs n'ont ni les mêmes colonnes ni les mêmes définitions (tableau E).
- Je consolide les neuf tableurs en quatre jours environ. Les chiffres d'un mois sont connus vers le 20 du mois suivant : quand un dépassement apparaît, les heures sont déjà consommées.
- En mars 2028, une macro a compté deux fois les heures de l'agence n° 2 : l'erreur n'a été vue qu'au comité de direction.

**H. Les positions**

- **M. Raphaël DORSANGE, directeur des agences** : « Ce sont les petites affaires d'inspection qui dérapent. Il faut serrer la vis sur les inspections. »
- **Mme Agnès BERVANCHE, directrice de l'agence n° 7** : « Mon tableau de bord affiche 20 % d'affaires en dépassement ; je ne comprends pas les 36 % du siège. »
- **Mme Clémence ORTALIVE, présidente-directrice générale** : « Je veux voir chaque semaine, agence par agence et affaire par affaire, les heures consommées par rapport au budget, et que tout le monde regarde les mêmes chiffres. »

### ANNEXE 2.3 – Les données des ouvrages (note de Mme Hélène CASTRAVEL, directrice technique, et deux courriels reçus, mars et avril 2028)

**A. Note de la directrice technique**

- **Ce que nous recevons** : pour inspecter ou réparer un ouvrage, les maîtres d'ouvrage nous confient leurs plans d'origine (souvent anciens, numérisés en image), les rapports d'inspection établis par d'autres bureaux d'études et leurs données de surveillance. Ces documents arrivent par la messagerie ou sur clé USB et sont rangés sur le serveur de fichiers de l'agence qui conduit l'affaire.
- **Ce que nous produisons** : des fiches d'ouvrages, des rapports d'inspection, des relevés de désordres, environ 350 000 photos d'inspection par an, des notes de calcul et des maquettes numériques. Les fiches et les rapports sont dans OUVRASCOPE, les photos sur les serveurs des agences, où elles sont copiées depuis les tablettes ; les maquettes sont sur les stations de leurs auteurs.
- **Des doublons** : OUVRASCOPE contient 9 600 fiches d'ouvrages, pour environ 7 000 ouvrages distincts selon nos inspecteurs. Un viaduc ferroviaire a trois fiches, ouvertes par trois agences, avec trois notes globales différentes.
- **Une qualité inégale** : l'année de construction manque sur 40 % des fiches ; jusqu'en 2027, chaque agence avait sa liste de catégories de désordres (de 8 à 15 catégories) et trois agences notaient la gravité de 1 à 3, les autres de 1 à 4. Les relevés antérieurs à 2027 ne sont donc pas comparables d'une agence à l'autre.
- **Personne n'en répond** : chaque agence crée et corrige ses fiches à sa façon ; la DSI administre OUVRASCOPE sans connaître le sens des notes ; aucun salarié n'est chargé de la qualité des données des ouvrages.
- **Les accès** : tout salarié d'une agence accède à tous les dossiers du serveur de son agence, quelle que soit l'affaire ; les plans d'ouvrages ferroviaires, que le gestionnaire du réseau demande de protéger, circulent par la messagerie.
- **Les personnes** : les rapports portent le nom et la signature des inspecteurs ; des photos montrent des passants et des véhicules dont la plaque est lisible ; les agences tiennent leurs propres fichiers de contacts chez les maîtres d'ouvrage.
- **La conservation** : la direction technique a fixé en 2027 les durées suivantes, compatibles avec nos contrats ; elles sont à appliquer telles quelles :

| Données | Durée de conservation | Sort final |
|---|---|---|
| Fiches d'ouvrages, rapports d'inspection, relevés de désordres | tant que l'ouvrage est suivi par ARCAVÈNE, puis 30 ans | archivage, puis destruction |
| Photos d'inspection non retenues dans un rapport | 5 ans après la remise du rapport | destruction |
| Documents confiés par un maître d'ouvrage | jusqu'à la fin de l'affaire | restitution ou destruction, sauf accord écrit du maître d'ouvrage |
| Versions intermédiaires des maquettes | 2 ans après la fin de l'affaire | destruction |

  Ces durées ne sont pas appliquées : rien n'est jamais supprimé, et les serveurs des agences sont presque pleins.
- **Ce que ces données pourraient apporter** : quarante ans d'inspections pourraient nous apprendre comment vieillissent les ponts en maçonnerie et en béton, et fonder le suivi numérique promis aux maîtres d'ouvrage par « ARCAVÈNE 2032 », à condition que les relevés soient comparables. « Ces données sont notre premier actif, et personne n'en est responsable. »

**B. Courriel du directeur des services techniques de CORVALIÈRE Agglomération (mars 2028)**

« Le contrat qui vous confie l'inspection de nos 140 ponts prend fin en décembre 2028. Il prévoit que les données d'inspection nous sont remises. Nous voulons donc récupérer toutes les données de nos ponts : fiches, rapports, photos, relevés des désordres et notes, dans un format que notre logiciel de gestion du patrimoine pourra lire, et non plus seulement des rapports en PDF. Nous souhaitons aussi savoir ce que vous conserverez de nos données après la fin du contrat. »

**C. Courriel de la responsable des ouvrages d'art de SORNAVIA, gestionnaire de voies navigables (avril 2028)**

« Nous avons découvert, dans une plaquette commerciale de votre agence n° 7 distribuée lors d'un salon professionnel, trois photos de l'un de nos ponts-canaux prises lors de votre inspection de 2026, ainsi qu'un extrait de son plan. Notre contrat vous interdit de communiquer les plans et les données de nos ouvrages à un tiers sans notre accord. Nous vous demandons de retirer cette plaquette et de nous indiquer les règles que vous appliquez à nos données. »

La directrice de l'agence n° 7 explique qu'elle a choisi « de belles photos » sur le serveur de l'agence, sans savoir à quel client elles se rapportaient.

Les noms de CORVALIÈRE Agglomération et de SORNAVIA sont fictifs.

### ANNEXE 2.4 – Le pilotage du système d'information (note de Mme Sylvie MONTRABEL, directrice administrative et financière, avril 2028)

- **La demande** : lors de sa séance de mars 2028, le conseil d'administration a demandé à « voir en une page ce que rapporte, ce que coûte et ce que risque l'informatique ». Il souhaite un tableau de bord présenté à chaque séance trimestrielle. Aujourd'hui, aucun tableau de bord du système d'information n'existe.
- **Les coûts** : les dépenses du système d'information atteignent environ 3 M€ en 2027, dont environ 1,4 M€ pour quelque 350 licences de logiciels de calcul et de maquette numérique. Personne ne sait combien de ces licences sont réellement utilisées : un relevé fait par l'un des éditeurs en mars 2028 montre que 30 % de ses licences n'ont pas été ouvertes depuis trois mois. Les agences achètent des licences supplémentaires quand une affaire l'exige et ne les rendent pas ensuite.
- **Les incidents** : les demandes d'assistance arrivent par téléphone ou par la messagerie aux informaticiens du siège, environ 300 par mois selon leur estimation ; aucune n'est enregistrée, et les dépannages des référents informatiques des agences ne laissent aucune trace. Le délai de résolution n'est pas connu.
- **Les serveurs de calcul** : les deux serveurs de calcul du siège tournent jour et nuit, car les ingénieurs y lancent leurs calculs longs le soir. Ils ont été interrompus quatre fois en 2027, dont deux jours entiers en novembre : des calculs ont dû être relancés et la remise d'une offre a été décalée d'une semaine. Leur disponibilité n'est pas mesurée.
- **Les projets** : sept projets du système d'information sont en cours en 2028 (nouvelle version de l'application d'inspection, suivi partagé des heures, reprise des fiches d'ouvrages…). Selon leurs chefs de projet, trois sont en retard sur leur calendrier ; aucun suivi commun ne permet de le vérifier ni d'en mesurer les conséquences.
- **Ce que rapporte l'informatique** : aucun indicateur ne relie le système d'information aux objectifs d'« ARCAVÈNE 2032 ». Par exemple, aucun maître d'ouvrage n'accède encore en ligne aux données de ses ouvrages, alors que c'est le troisième objectif du plan. Une enquête faite par les référents en 2027 indique que 52 % des salariés se déclarent satisfaits de l'informatique.
- **Un administrateur élu** : « On nous présente des factures et des pannes. Nous voulons savoir si l'informatique nous aide à atteindre nos objectifs, si elle est sûre et si elle coûte ce qu'elle doit coûter. »

### ANNEXE 2.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Modèle conceptuel et modèle logique des données | notions de cours | le modèle conceptuel représente les entités, leurs attributs et leurs associations, avec des cardinalités qui traduisent les règles de gestion ; le modèle logique en est la traduction en tables, par des règles de passage |
| Informatique décisionnelle | notions de cours | démarche qui collecte les données des applications, les prépare (nettoyage, définitions communes), les stocke pour l'analyse et les restitue dans des tableaux de bord ; elle suppose des données fiables et des règles partagées et ne se réduit pas à un outil |
| Gouvernance des données | notions de cours ; DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | ensemble des règles, des rôles et des instances qui assurent la qualité, la conformité, la sécurité, la valorisation et la maîtrise du cycle de vie des données ; le DAMA-DMBOK est un référentiel de bonnes pratiques qui organise la gestion des données en onze domaines autour de la gouvernance et décrit les rôles qu'elle mobilise |
| Cycle de vie des données | notions de cours | création, stockage, usage, archivage, suppression ; pour chaque donnée, une durée de conservation et un sort final |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les informations relatives à une personne identifiée ou identifiable (nom d'un salarié ou d'un contact, visage, plaque d'immatriculation lisible) sont des données personnelles ; elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; aucune analyse juridique n'est attendue |

### Travail à faire

Le plan « ARCAVÈNE 2032 » veut ramener de 30 % à 15 % la part des affaires en dépassement d'heures et offrir aux maîtres d'ouvrage un suivi numérique de leurs ouvrages. Or l'application d'inspection ne permet pas de suivre l'évolution des désordres, les dépassements d'heures sont suivis dans des tableurs d'agence qui ne donnent pas les mêmes chiffres, les données des ouvrages sont dispersées et sans responsable alors que des maîtres d'ouvrage s'en inquiètent, et le conseil d'administration ne dispose d'aucun tableau de bord du système d'information. Mme ORTALIVE vous demande de modéliser les données des inspections, d'analyser les dépassements d'heures et de proposer l'outil de leur suivi, de proposer la gouvernance des données des ouvrages, puis de construire le tableau de bord du système d'information. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.5 ainsi que vos connaissances professionnelles.

**2.1 – Les inspections d'ouvrages (3,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des inspections d'ouvrages, puis traduisez-le en modèle logique (modèle relationnel), en énonçant les règles de passage que vous appliquez.

b) Montrez comment ce modèle répond aux deux besoins exprimés par M. SALANÇON, puis indiquez une condition pour que les informations fournies aux maîtres d'ouvrage soient fiables. Aucune requête n'est attendue.

**2.2 – Les dépassements d'heures (4 points)**

a) Formulez, à partir des tableaux de l'annexe 2.2, trois constats sur les dépassements d'heures, chacun tiré du rapprochement d'au moins deux informations, puis appréciez l'affirmation de M. DORSANGE et indiquez ce que ces constats changent pour les décisions à prendre afin d'atteindre l'objectif d'« ARCAVÈNE 2032 ». Aucun calcul statistique n'est attendu.

b) Appréciez le suivi actuel des heures par les tableurs d'agence, puis recommandez l'outil décisionnel qui répond à la demande de Mme ORTALIVE (sources et préparation des données, contenu, fréquence, destinataires et droits) et indiquez deux limites de cet outil. Aucune marque d'outil n'est attendue ; aucune analyse d'écarts et aucun calcul de coût ne sont demandés.

**2.3 – La gouvernance des données des ouvrages (2,5 points)**

a) Proposez, à partir de l'annexe 2.3, les principes d'une gouvernance stratégique des données des ouvrages qui traite de leur qualité, de leur conformité, de leur sécurité, de leur valorisation et de leur cycle de vie, puis indiquez la suite à donner à chacun des deux courriels reçus. Aucune analyse juridique n'est attendue : les contrats et les durées de conservation sont des faits donnés par l'annexe, et la propriété des plans, des photos et des maquettes n'est pas à analyser.

b) Précisez, en vous référant au DAMA-DMBOK, la répartition des rôles et des responsabilités de cette gouvernance : propriétaires des données, intendants des données et comité de gouvernance des données (composition, fréquence, décisions), en désignant les fonctions concernées chez ARCAVÈNE.

**2.4 – Le tableau de bord du système d'information (2 points)**

Proposez, à partir de l'annexe 2.4, le tableau de bord du système d'information destiné au conseil d'administration : quatre indicateurs qui équilibrent la performance, les risques et les coûts, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul de coût complet ni aucune analyse d'écarts ne sont attendus.
