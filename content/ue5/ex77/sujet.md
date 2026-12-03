# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 77

**DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES PATIENTS, ET PILOTER LA TÉLÉSURVEILLANCE (13 points)**

Durée conseillée : 58 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 26, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2028. Le Centre hospitalier de Bramonde est un établissement public de santé né le 1er janvier 2025 de la fusion de trois hôpitaux d'un département rural du Sud-Ouest. Il dessert un bassin de 260 000 habitants sur trois sites : Bramonde (urgences, chirurgie, maternité, imagerie, laboratoire), Lisseval (médecine et soins de suite) et Châtelvigne (médecine gériatrique et consultations). Il compte 620 lits et places et emploie 2 000 agents, dont 260 médecins. En 2026, il a enregistré 48 000 passages aux urgences, 41 000 séjours et 210 000 consultations externes, pour 185 M€ de produits. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le projet d'établissement « Parcours 2032 », adopté en novembre 2027, fixe quatre objectifs. Le premier est le virage ambulatoire : opérer 60 % des patients de chirurgie sans nuit d'hospitalisation, contre 45 % en 2026, et suivre à domicile, par télésurveillance, 1 500 patients atteints de maladies chroniques, contre 400 dans le projet pilote lancé en 2026. Le deuxième est de réduire d'un tiers la durée moyenne de passage aux urgences. Le troisième est de doter les trois sites d'un système d'information unique et sûr. Le quatrième est de réduire l'empreinte environnementale de l'hôpital, y compris celle de son numérique. Le système d'information porte encore la trace de la fusion : deux dossiers patients informatisés, trois logiciels de rendez-vous et d'admission, de nombreux tableurs et des équipements biomédicaux reliés au réseau sans inventaire complet.

Vous êtes directeur (directrice) adjoint(e) chargé(e) du numérique et des parcours des patients du Centre hospitalier de Bramonde depuis septembre 2027, membre de l'équipe de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte au directeur de l'établissement, M. Laurent MARQUENOT. Il vous demande trois travaux : aligner le système d'information sur « Parcours 2032 » et conduire ses premiers projets (dossier 1) ; organiser, analyser et gouverner les données des patients, et piloter la télésurveillance (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information de l'hôpital (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation du Centre hospitalier de Bramonde et chiffres clés

Le Centre hospitalier de Bramonde est un établissement public de santé né le 1er janvier 2025 de la fusion du centre hospitalier de Bramonde, de l'hôpital de Lisseval et de l'hôpital de Châtelvigne, trois villes d'un département rural du Sud-Ouest, distantes de 30 à 45 minutes de route. Il dessert un bassin de 260 000 habitants. L'exercice coïncide avec l'année civile : l'exercice 2026 est le dernier exercice clos.

**Les trois sites**

| Site | Activités | Lits et places |
|---|---|---|
| Bramonde (site principal) | urgences, chirurgie (dont une unité de chirurgie ambulatoire), maternité, imagerie, laboratoire, pharmacie centrale ; direction de l'établissement et direction des systèmes d'information | 330 |
| Lisseval | médecine, soins de suite et de réadaptation | 170 |
| Châtelvigne | médecine gériatrique, consultations | 120 |
| **Total** | | **620** |

**Le statut et la gouvernance**

| Instance | Composition et rôle |
|---|---|
| Directeur de l'établissement | M. Laurent MARQUENOT ; il dirige l'établissement et préside le directoire |
| Directoire | le directeur, qui le préside, le président de la commission médicale d'établissement, qui en est le vice-président, des membres de l'équipe de direction et des médecins ; il a préparé « Parcours 2032 » |
| Commission médicale d'établissement (CME) | elle représente les 260 médecins de l'établissement ; son président est le Dr Bertrand LOUSTRÉAC, médecin anesthésiste à Bramonde |
| Équipe de direction | le directeur et six directeurs (directrices) adjoint(e)s, chargé(e)s des finances, des ressources humaines, des soins (coordination des soins infirmiers), des achats et de la logistique, des travaux et de l'ingénierie biomédicale, et du numérique et des parcours des patients |

**L'activité en 2026**

| Donnée | Valeur |
|---|---|
| Lits et places | 620 |
| Passages aux urgences (site de Bramonde seulement) | 48 000 |
| Séjours (hospitalisation complète et ambulatoire) | 41 000 |
| Consultations externes | 210 000 |
| Naissances | 1 400 |
| Patients de chirurgie opérés en ambulatoire (sans nuit d'hospitalisation) | 45 % |
| Patients suivis à domicile par télésurveillance | 400 patients atteints d'insuffisance cardiaque, dans le projet pilote lancé en 2026 |

**Les ressources en 2026**

| Donnée | Valeur |
|---|---|
| Produits | 185 M€, dont environ 80 % versés par l'assurance maladie |
| Dépenses du système d'information | 3,7 M€, soit environ 2 % des produits |

**L'effectif au 31/12/2026 (2 000 agents)**

| Catégorie | Effectif |
|---|---|
| Médecins | 260 |
| Soignants (infirmiers, aides-soignants, sages-femmes) | environ 1 100 |
| Fonctions médico-techniques, administratives, techniques et logistiques | environ 640, dont la direction des systèmes d'information (DSI) : 24 agents, installés à Bramonde, avec un correspondant à Lisseval et un à Châtelvigne |

**Le système d'information en quelques lignes**

- **Dossiers patients** : deux dossiers patients informatisés d'éditeurs différents, l'un à Bramonde, l'autre partagé par Lisseval et Châtelvigne.
- **Accueil des patients** : trois logiciels de rendez-vous et d'admission, un par site ; un portail des patients limité à la prise de rendez-vous à Bramonde.
- **Plateaux techniques** : logiciels du laboratoire, de l'imagerie (archivage et diffusion des images), de la pharmacie et du bloc opératoire, communs depuis 2025 ou propres à Bramonde.
- **Télésurveillance** : une plateforme de la jeune entreprise DOMIVEILLE, utilisée dans le projet pilote.
- **Équipements biomédicaux** : environ 4 800, dont 900 reliés au réseau (pompes à perfusion, moniteurs, appareils d'imagerie), sans inventaire complet.
- **Gestion** : gestion financière, paie et gestion du temps communes depuis 2026 ; messagerie et bureautique ; de nombreux tableurs.
- **Parc et infrastructures** : 2 300 postes de travail et terminaux ; deux salles informatiques, à Bramonde et à Lisseval.
- **Projet en cours** : un logiciel unique de rendez-vous et d'admission pour les trois sites, PASSAVIA, de l'éditeur ORLÉVANCE Informatique, en recette au début de 2028.

**Le projet d'établissement « Parcours 2032 » (novembre 2027)**

1. Le virage ambulatoire : 60 % des patients de chirurgie opérés en ambulatoire d'ici 2032, contre 45 % en 2026 ; 1 500 patients atteints de maladies chroniques suivis à domicile par télésurveillance, contre 400.
2. La durée moyenne de passage aux urgences réduite d'un tiers.
3. Un système d'information unique et sûr pour les trois sites.
4. L'empreinte environnementale de l'hôpital et de son numérique réduite.

**Organigramme simplifié (février 2028)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | direction de l'établissement | M. Laurent MARQUENOT, directeur |
| Directeur | direction des finances | Mme Isabelle FONTAREUIL |
| Directeur | direction des ressources humaines | M. Didier LAMBERTÈS |
| Directeur | direction des soins (coordination des soins infirmiers) | Mme Nathalie GARDEBOSC, directrice des soins ; sous son autorité fonctionnelle, les cadres de santé des trois sites |
| Directeur | direction des achats et de la logistique | M. Thierry BALZANÈS |
| Directeur | direction des travaux et de l'ingénierie biomédicale | M. Olivier PRADELIS |
| Directeur | direction du numérique et des parcours des patients | vous, depuis septembre 2027 ; sous votre autorité, la DSI (24 agents), dirigée par Mme Corinne VAURAGNE, responsable de la DSI |
| — | commission médicale d'établissement | Dr Bertrand LOUSTRÉAC, président, vice-président du directoire |

### ANNEXE 2.1 – Les séjours et les mouvements des patients (note de Mme Agnès PEYROLADE, cadre supérieure de santé chargée de la gestion des lits, janvier 2028)

**A. Ce dont la gestion des lits a besoin**

- Les 620 lits et places de l'établissement sont répartis entre 38 unités de soins : 20 à Bramonde, 10 à Lisseval et 8 à Châtelvigne. En 2026, les 41 000 séjours ont donné lieu à environ 70 000 mouvements : un patient entre dans une unité, puis peut changer d'unité (par exemple de la chirurgie vers une unité de médecine) avant de sortir.
- Aujourd'hui, chaque site tient son tableur des lits. Les cadres de santé m'indiquent par téléphone, à 9 h et à 15 h, leurs lits libres ; entre deux appels, personne ne sait où se trouve un lit libre, et les urgences appellent les unités une à une pour placer un patient.
- Je demande deux choses : **connaître en temps réel les lits disponibles par unité et par site**, et **suivre les durées de séjour par service**. Chaque information doit être enregistrée une seule fois, au moment où elle se produit : entrée du patient, changement d'unité, sortie. Je souhaite que le modèle des données soit établi et validé par les cadres de santé avant le choix de toute application.

**B. Les règles de gestion**

- **RG1** – Un patient est identifié par un numéro de patient, unique dans l'établissement ; on connaît son nom de naissance, son prénom, sa date de naissance, son sexe et sa commune de résidence. Un patient peut avoir plusieurs séjours ; un patient venu seulement en consultation n'en a aucun.
- **RG2** – Un site est identifié par un code ; on connaît son nom et sa ville. Un service (par exemple cardiologie, chirurgie, médecine gériatrique) est identifié par un code ; on connaît son libellé. Un service peut avoir des unités sur plusieurs sites.
- **RG3** – Une unité de soins est identifiée par un code ; on connaît son libellé et son type (hospitalisation complète, ambulatoire, soins de suite). Elle appartient à un seul service et se trouve sur un seul site ; un service et un site comptent chacun au moins une unité.
- **RG4** – Un lit est identifié par un code ; on connaît le numéro de sa chambre, son type (lit ou place d'ambulatoire) et son état (ouvert ou fermé). Un lit appartient à une seule unité ; une unité compte au moins un lit.
- **RG5** – Un médecin est identifié par un matricule ; on connaît son nom, son prénom et sa spécialité. Il est rattaché à un seul service ; un service compte au moins un médecin.
- **RG6** – Un séjour est identifié par un numéro ; on connaît la date et l'heure d'entrée, le mode d'entrée (urgences, programmé, transfert depuis un autre site ou un autre établissement), la date et l'heure de sortie et le mode de sortie (domicile, transfert, autre). Un séjour concerne un seul patient, se déroule sur un seul site, qui accueille de nombreux séjours, et a un seul médecin responsable ; un médecin peut n'être responsable d'aucun séjour (un anesthésiste, un radiologue). Un patient transféré d'un site à un autre fait l'objet d'un nouveau séjour.
- **RG7** – Un mouvement est identifié par un numéro ; on connaît la date et l'heure du début et de la fin de la présence du patient dans une unité (la fin reste vide tant que le patient y est). Un séjour comprend un ou plusieurs mouvements ; un mouvement appartient à un seul séjour et se déroule dans une seule unité ; une unité nouvellement ouverte peut n'avoir encore aucun mouvement. Un mouvement occupe au plus un lit : un patient installé en fauteuil ou en surnombre n'en occupe aucun ; un lit peut avoir été occupé par de nombreux mouvements, ou par aucun s'il vient d'être installé.
- **RG8** – Une inscription en télésurveillance est identifiée par un numéro ; on connaît le programme (insuffisance cardiaque aujourd'hui, d'autres maladies chroniques demain), la date d'inclusion, la date et le motif de fin. Elle est décidée au cours d'un seul séjour ; un séjour donne lieu à une inscription au plus, et le plus souvent à aucune.

Les modes d'entrée et de sortie, les spécialités, les programmes et les types d'unités et de lits ne sont pas à modéliser en entités.

### ANNEXE 2.2 – Les identités des patients (constats de Mme Corinne VAURAGNE, responsable de la DSI, et de M. Ludovic BOUZAGUET, responsable du bureau des admissions de Bramonde, décembre 2027)

**A. Constats de la DSI**

- Chaque site crée ses patients dans son propre logiciel de rendez-vous et d'admission, avec sa propre numérotation. Les trois logiciels contiennent 510 000 identités (300 000 à Bramonde, 120 000 à Lisseval, 90 000 à Châtelvigne) pour un bassin de 260 000 habitants ; personne ne sait combien de personnes distinctes elles représentent.
- Sur un échantillon de 1 000 identités de Lisseval, 300 existaient aussi à Bramonde, sous un autre numéro. Des patients âgés suivis dans les trois sites ont trois numéros.
- Dans le seul logiciel de Bramonde, environ 4 % des identités sont des doublons : homonymes non distingués, ou patients recréés parce que l'agent n'a pas retrouvé la fiche existante.
- Chaque logiciel d'admission envoie l'identité au dossier patient de son site. Les logiciels du laboratoire et de l'imagerie, communs aux trois sites, reçoivent les identités de Bramonde et recréent à la main celles des autres sites ; le logiciel du bloc opératoire et la plateforme de télésurveillance DOMIVEILLE sont alimentés par ressaisie.
- Quand un doublon est découvert, le bureau des admissions fusionne les deux fiches dans son logiciel ; la fusion n'est reportée ni dans le dossier patient, ni au laboratoire, ni à l'imagerie.
- Les identités des trois logiciels doivent être reprises en 2028 dans le logiciel unique de rendez-vous et d'admission ; aucune règle n'a été fixée pour les rapprocher auparavant.

**B. Constats du bureau des admissions**

- Il n'existe aucune règle commune de création : Bramonde enregistre le nom d'usage (par exemple le nom d'épouse), Lisseval et Châtelvigne le nom de naissance ; les accents, les tirets et les prénoms composés sont saisis de façon variable ; une pièce d'identité n'est demandée qu'à Bramonde.
- Des dates de naissance sont saisies avec le jour et le mois inversés. Aux urgences, un patient inconscient ou sans papiers est créé sous une identité provisoire (« inconnu » et une date de naissance fictive) : environ 2 000 identités provisoires créées en 2026 n'ont jamais été rapprochées de la vraie fiche du patient.
- Le bureau des admissions de Bramonde fusionne à la main environ 150 fiches par mois, quand un agent remarque un doublon ; les autres sites n'en fusionnent aucune.
- En 2027, 40 résultats de laboratoire ont été rattachés au dossier d'un autre patient (un homonyme, ou une fiche recréée) ; deux examens ont dû être refaits.
- M. BOUZAGUET : « Chaque agent fait au mieux, mais personne ne nous a jamais dit ce qu'est une identité correcte ni qui décide de fusionner deux fiches. »

**C. Le projet de la DSI**

Mme VAURAGNE propose de créer un référentiel unique des identités des patients, commun aux trois sites, qui alimenterait toutes les applications. Elle ne sait pas encore qui en serait responsable, ni comment traiter les doublons existants.

### ANNEXE 2.3 – Le passage aux urgences en 2026 (note du Dr Vincent ESCARDOLLE, chef du service des urgences, et tableaux extraits du logiciel des urgences et des tableurs des lits, décembre 2027)

**A. Note du chef du service des urgences**

- Les urgences du site de Bramonde ont enregistré 48 000 passages en 2026. Un passage va de l'enregistrement du patient à son départ des urgences, vers son domicile ou vers une unité d'hospitalisation de l'un des trois sites.
- Quand un patient doit être hospitalisé, il faut lui trouver un lit d'aval, c'est-à-dire un lit libre dans une unité d'hospitalisation. Les unités déclarent leurs lits libres par téléphone, à 9 h et à 15 h. Environ 60 % des sorties des unités de médecine ont lieu après 15 h, et peu de sorties sont organisées le samedi et le dimanche. Un quart des patients hospitalisés depuis les urgences part en ambulance à Lisseval ou à Châtelvigne.
- En 2026, environ 3 000 patients ont passé la nuit sur un brancard aux urgences en attendant un lit. Les patients arrivés la nuit et hospitalisés attendent en général les sorties de la journée suivante.
- Limites des données : les durées viennent du logiciel des urgences, où l'heure de départ est souvent saisie en fin de garde, par lots, et non au départ réel du patient ; les attentes d'un lit viennent des tableurs des lits des trois sites, qui ne sont pas reliés au logiciel des urgences ; la gravité de l'état des patients n'est pas enregistrée de façon homogène et ne figure pas dans les tableaux.

**B. La durée des passages selon l'heure d'arrivée, le jour, l'âge et l'orientation (2026, chiffres arrondis)**

La durée médiane partage les passages en deux moitiés : la moitié des passages dure moins, l'autre moitié dure plus. Les parts et les durées sont données ; aucun calcul n'est nécessaire.

| Regroupement | Part des passages | Durée moyenne | Durée médiane | Part des passages de plus de 4 h | Délai moyen avant le premier examen médical |
|---|---|---|---|---|---|
| **Ensemble** | **100 %** | **6 h** | **3 h** | **42 %** | **70 min** |
| Arrivée de 8 h à 14 h | 35 % | 5 h | 3 h | 35 % | 60 min |
| Arrivée de 14 h à 20 h | 40 % | 7 h | 4 h | 50 % | 80 min |
| Arrivée de 20 h à 8 h (nuit) | 25 % | 6 h | 3 h | 40 % | 60 min |
| Du lundi au vendredi | 70 % | 5 h | 3 h | 41 % | non mesuré |
| Samedi et dimanche | 30 % | 8 h | 4 h | 44 % | non mesuré |
| Patients de moins de 75 ans | 80 % | 5 h | 3 h | 35 % | non mesuré |
| Patients de 75 ans et plus | 20 % | 10 h | 7 h | 70 % | non mesuré |
| Retour à domicile | 78 % | 4 h | 3 h | 30 % | 70 min |
| Hospitalisation | 22 % | 13 h | 9 h | 85 % | 60 min |

La moitié des patients de 75 ans et plus sont hospitalisés, contre 15 % des patients de moins de 75 ans.

**C. Où passe le temps : la durée moyenne de passage décomposée selon l'orientation (2026, chiffres arrondis)**

| Orientation | Part des passages | Part des heures passées aux urgences | Attente avant le premier examen médical | Examens, soins et avis des spécialistes | Attente d'un lit d'aval | Durée moyenne |
|---|---|---|---|---|---|---|
| Retour à domicile | 78 % | 52 % | 1 h 10 | 2 h 50 | — | 4 h |
| Hospitalisation | 22 % | 48 % | 1 h | 5 h | 7 h (4 h du lundi au vendredi, 15 h le samedi et le dimanche) | 13 h |

**D. La position du directeur (directoire du 14 décembre 2027)**

M. Laurent MARQUENOT : « Nos urgences sont engorgées la nuit. Il faut un médecin de plus la nuit : c'est ainsi que nous réduirons d'un tiers la durée de passage. » Avant d'arrêter sa décision, il vous demande d'établir pourquoi les passages aux urgences sont si longs.

### ANNEXE 2.4 – Les données des patients (note de Mme Corinne VAURAGNE, responsable de la DSI, janvier 2028, et deux demandes reçues en décembre 2027)

**A. Note de la responsable de la DSI**

- **Où sont les données** : les données de santé des patients sont réparties entre les deux dossiers patients, les logiciels du laboratoire, de l'imagerie et de la pharmacie, la plateforme de télésurveillance DOMIVEILLE et environ 300 tableurs déposés dans les dossiers partagés du réseau (suivis de patients par service, listes de rendez-vous, tableurs des lits). Personne n'en tient l'inventaire.
- **Qui en répond** : aucun responsable n'est désigné par domaine de données (identités, séjours, résultats d'examens, mesures de la télésurveillance). Une même notion est définie différemment selon les sites : « patient suivi », « réhospitalisation », « durée de séjour ». La DSI corrige, à la demande de chacun, des données dont elle ne connaît pas le sens.
- **Les accès** : la DSI attribue les droits à la demande des cadres de santé, sans règle écrite. Dans le dossier patient de Bramonde, tout soignant peut consulter le dossier de tout patient hospitalisé sur le site, quel que soit son service ; personne ne revoit ces droits. Certains tableurs sont ouverts à tous les agents d'un site.
- **La conservation** : aucune durée de conservation n'est fixée pour les tableurs ni pour les mesures de la télésurveillance ; DOMIVEILLE conserve toutes les mesures depuis 2026, y compris celles des 250 patients sortis du programme. Chaque mois, le service de cardiologie copie les mesures de tous les patients dans un tableur, pour une étude interne dont l'objet n'est écrit nulle part.
- **Le délégué à la protection des données (DPO)** : désigné en 2025, à mi-temps, il n'est consulté que sur les nouveaux projets ; le registre des traitements ne mentionne ni les tableurs ni la copie mensuelle de la cardiologie.
- **Un projet d'entrepôt de données** a été évoqué au directoire de novembre 2027 pour « réunir toutes les données des patients et les mettre à la disposition des médecins et des chercheurs » ; personne n'a été chargé de le conduire, et rien n'est dit des données qui y entreraient ni des personnes qui y accéderaient.

**B. Deux demandes de réutilisation des données de la télésurveillance**

- Les **Laboratoires MERVOLAN**, laboratoire pharmaceutique, demandent à recevoir chaque trimestre les mesures quotidiennes, l'âge, le sexe, la commune de résidence et les hospitalisations des patients suivis depuis 2026, pour étudier l'usage de l'un de leurs traitements de l'insuffisance cardiaque. Ils proposent en échange une participation de 60 k€ par an au fonctionnement du programme.
- Une **équipe de recherche en santé publique** d'une université de la région propose d'étudier avec les cardiologues de l'hôpital si la télésurveillance réduit les réhospitalisations. Elle souhaite disposer des mesures et des séjours des patients suivis et de patients comparables non suivis, puis publier ses résultats.

**C. Les positions**

- **Dr Claire SALVEDÈNE, cardiologue référente du programme de télésurveillance** : « Nos patients ont accepté d'être surveillés pour être mieux soignés, pas pour qu'un laboratoire étudie l'usage de ses produits. L'étude universitaire, en revanche, nous dirait enfin si le programme est utile. »
- **Mme Isabelle FONTAREUIL, directrice des finances** : « 60 k€ par an, c'est plus de la moitié du temps de nos deux infirmières de coordination. »
- **Dr Bertrand LOUSTRÉAC, président de la CME** : « Avant de répondre à quiconque, il faut savoir qui décide de l'usage des données de nos patients. »

### ANNEXE 2.5 – Le pilotage du programme de télésurveillance (note de Mme Laure MONTAGRIEU, contrôleuse de gestion, janvier 2028)

**A. Le reporting actuel**

Chaque trimestre, je présente au directoire le tableau ci-dessous, tiré d'une extraction de la plateforme DOMIVEILLE. Un patient inclus est un patient inscrit sur la plateforme à la fin du trimestre, qu'il envoie ou non ses mesures.

| Trimestre | T1 2026 | T2 2026 | T3 2026 | T4 2026 | T1 2027 | T2 2027 | T3 2027 | T4 2027 |
|---|---|---|---|---|---|---|---|---|
| Nombre de patients inclus | 120 | 250 | 340 | 400 | 420 | 410 | 400 | 400 |

Commentaire du quatrième trimestre de 2027 : « Programme stable. Objectif de "Parcours 2032" : 1 500 patients. » Ce tableau n'a jamais donné lieu à une décision du directoire.

**B. Les coûts annuels du programme (2027, en milliers d'euros, sommes rondes)**

| Poste | Contenu | Montant annuel |
|---|---|---|
| Abonnement à la plateforme | 300 € par patient inscrit et par an, versés à DOMIVEILLE | 120 k€ |
| Objets connectés | balances, tensiomètres et boîtiers, achetés ou remplacés | 40 k€ |
| Infirmières de coordination | temps des deux infirmières de coordination | 100 k€ |
| Support de la DSI | inscriptions, incidents, extractions | 20 k€ |
| **Total** | | **280 k€** |

Ces coûts ne figurent dans aucun reporting ; le temps des cardiologues n'est pas compté.

**C. Ce que personne ne mesure**

- **Les alertes** : environ 1 200 alertes par mois, dont environ deux sur trois se révèlent non pertinentes (balance mal posée, mesure oubliée, boîtier débranché). Elles sont traitées du lundi au vendredi, de 8 h à 18 h ; environ un quart d'entre elles, émises du vendredi soir au lundi matin, attendent le lundi. Le délai de traitement des alertes n'est pas mesuré.
- **Les patients silencieux** : fin 2027, 60 patients inscrits n'avaient envoyé aucune mesure depuis plus de quinze jours ; ils restent comptés parmi les patients inclus.
- **Les sorties du programme** : depuis 2026, 650 patients ont été inclus et 250 sont sortis (fin de la période de suivi, renoncement, déménagement) ; les motifs de sortie ne sont pas analysés.
- **Les hospitalisations évitées** : les cardiologues sont convaincus que le programme évite des réhospitalisations, mais elles ne sont comptées ni pour les patients suivis ni pour des patients comparables non suivis, car la plateforme n'est reliée à aucun dossier patient.
- **Les risques** : la plateforme a été interrompue deux fois en 2027, une demi-journée chaque fois ; la DSI l'a appris par les appels des patients. Aucun indicateur ne suit les alertes en attente, les patients silencieux ni la dépendance du programme à DOMIVEILLE.

**D. Les positions**

- **Mme Isabelle FONTAREUIL, directrice des finances** : « 280 k€ par an pour 400 patients : je ne sais pas si c'est cher, puisque je ne sais pas ce que le programme apporte aux patients. »
- **Dr Claire SALVEDÈNE** : « Je voudrais savoir chaque semaine quels patients décrochent et quelles alertes attendent. »
- **M. Laurent MARQUENOT** : « Avant de passer à 1 500 patients, je veux un tableau de bord qui me dise si le programme fonctionne, ce qu'il coûte et ce qu'il fait courir comme risques. »

### ANNEXE 2.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Données de référence | notions de cours | données stables partagées par de nombreuses applications (identités des personnes, structures, nomenclatures) ; elles sont gérées une seule fois, dans un référentiel unique qui les diffuse aux applications qui les utilisent |
| Gouvernance des données | notions de cours ; DAMA-DMBOK (Data Management Body of Knowledge), 2e édition (2017), révision lancée en 2024, DAMA International | ensemble des règles, des rôles et des instances qui assurent la qualité, la conformité, la sécurité, la valorisation et la maîtrise du cycle de vie des données ; le DAMA-DMBOK organise la gestion des données en onze domaines autour de la gouvernance et décrit les rôles qu'elle mobilise |
| Cycle de vie des données | notions de cours | création, stockage, usage, archivage, suppression ; pour chaque donnée, une durée de conservation et un sort final |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données de santé bénéficient d'une protection renforcée ; les données à caractère personnel sont collectées pour des finalités déterminées, explicites et légitimes et ne sont pas traitées ensuite d'une manière incompatible avec ces finalités ; elles sont limitées à ce qui est nécessaire (minimisation), exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; le responsable du traitement tient un registre de ses traitements ; des données pseudonymisées (le nom remplacé par un code) restent des données personnelles ; aucune analyse juridique n'est attendue et les règles propres à la recherche en santé ne sont pas à mobiliser |

### Travail à faire

« Parcours 2032 » veut réduire d'un tiers la durée de passage aux urgences et suivre 1 500 patients à domicile par télésurveillance. Or personne ne sait en temps réel où se trouve un lit libre, un même patient porte plusieurs numéros selon les sites, la longueur des passages aux urgences est attribuée sans analyse au manque de médecins la nuit, les données des patients sont dispersées sans responsable alors qu'un laboratoire et des chercheurs souhaitent les utiliser, et le programme de télésurveillance n'est suivi que par le nombre de patients inclus. M. MARQUENOT vous demande de modéliser les séjours et les mouvements des patients, d'organiser leurs identités, d'analyser les passages aux urgences, de proposer la gouvernance des données des patients, puis de construire le pilotage de la télésurveillance. Vous mobiliserez pour cela les annexes 1.1 et 2.1 à 2.6 ainsi que vos connaissances professionnelles.

**2.1 – Les séjours et les mouvements des patients (2,5 points)**

a) À partir des règles de gestion de l'annexe 2.1 B, établissez le modèle conceptuel des données des séjours, des unités, des lits et des mouvements, puis traduisez-le en modèle logique, en énonçant les règles de passage que vous appliquez.

b) Montrez comment ce modèle permet de répondre aux deux besoins de Mme PEYROLADE, puis indiquez une condition pour que les lits disponibles affichés soient fiables. Aucune requête n'est attendue.

**2.2 – Les identités des patients (1,5 point)**

Analysez, à partir de l'annexe 2.2, trois défauts de l'organisation des données d'identité des patients et leurs conséquences, puis proposez l'organisation cible : le référentiel unique des identités, les règles de création et de rapprochement des identités, et la circulation des identités vers les applications. Aucun identifiant national et aucune réglementation de l'identité des patients ne sont à mobiliser.

**2.3 – Le passage aux urgences (4 points)**

a) Après avoir distingué les analyses descriptive, exploratoire et prédictive, indiquez celle qui convient pour répondre à la question posée par M. MARQUENOT dans l'annexe 2.3 D, en justifiant votre choix par les données dont dispose l'hôpital.

b) Formulez, à partir des tableaux de l'annexe 2.3, trois constats sur la durée des passages, chacun tiré du rapprochement d'au moins deux informations, puis appréciez l'affirmation de M. MARQUENOT en tenant compte des limites des données. Aucun calcul statistique et aucune expertise médicale ne sont attendus.

c) Indiquez la représentation visuelle la plus adaptée pour montrer au directoire où se perd le temps des passages, et formulez en cinq lignes au plus le diagnostic que vous lui présenteriez.

**2.4 – La gouvernance des données des patients (2,5 points)**

a) Proposez, à partir de l'annexe 2.4, les principes d'une gouvernance stratégique des données des patients du Centre hospitalier de Bramonde, qui traite de leur qualité, de leur conformité aux principes du RGPD rappelés dans l'annexe 2.6, de leur sécurité, de leur valorisation pour la recherche et de leur cycle de vie. Indiquez à ce titre la réponse à donner à chacune des deux demandes reçues, avec ses conditions. Aucune analyse juridique n'est attendue.

b) Précisez, en vous appuyant sur un référentiel de gouvernance des données, les rôles et les responsabilités de cette gouvernance : propriétaires des données, gestionnaires des données et comité de gouvernance des données (composition, fréquence, décisions), en désignant pour chaque rôle les fonctions concernées au Centre hospitalier de Bramonde.

**2.5 – Le pilotage du programme de télésurveillance (2,5 points)**

a) Construisez, à partir de l'annexe 2.5, le tableau de bord du programme de télésurveillance destiné au directoire : quatre indicateurs qui équilibrent la performance, les risques et les coûts, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe.

b) Appréciez le reporting actuel en relevant trois faiblesses, puis proposez la démarche de revue et d'amélioration continue de ce dispositif de pilotage. Aucune analyse d'écarts et aucun coût complet ne sont attendus ; aucune règle de financement de la télésurveillance n'est à mobiliser.
