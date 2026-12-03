# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 78

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DE L'HÔPITAL (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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

### ANNEXE 3.1 – Le circuit informatisé du médicament (demande de M. Laurent MARQUENOT et constats du Dr Agathe MORVEZAC, pharmacienne cheffe, janvier 2028)

**A. La demande du directeur (directoire du mardi 11 janvier 2028)**

« En 2027, 180 erreurs médicamenteuses ont été déclarées dans nos trois sites. Aucune n'a eu de conséquence grave, mais je ne veux pas attendre qu'il y en ait une. Je veux savoir si le système d'information qui porte le circuit du médicament, de la prescription à l'administration au patient, est fiable dans les trois sites, si nos propres règles y sont appliquées et où sont les failles. Je confie cette mission à l'auditrice interne, avec l'appui d'un consultant ; j'attends son rapport au directoire de mai 2028. »

**B. Le circuit et les constats préalables du Dr MORVEZAC**

- **Le circuit** : le médecin prescrit ; un pharmacien relit la prescription ; la pharmacie centrale, à Bramonde, prépare les médicaments et les livre aux unités de soins, par une navette quotidienne vers Lisseval et Châtelvigne ; l'infirmier administre le médicament au patient et enregistre l'administration dans le dossier patient. L'établissement compte 38 unités de soins : 20 à Bramonde, 10 à Lisseval et 8 à Châtelvigne.
- **Les applications** : le logiciel de la pharmacie, commun aux trois sites depuis 2025, gère les stocks, la relecture des prescriptions et la préparation des livraisons. Il reçoit les prescriptions des deux dossiers patients par deux interfaces différentes, l'une avec le dossier patient de Bramonde, l'autre avec celui de Lisseval et de Châtelvigne.
- **La prescription** : à Bramonde, toutes les prescriptions sont saisies par les médecins dans le dossier patient. À Lisseval et à Châtelvigne, environ 40 % des prescriptions sont encore rédigées sur papier, surtout la nuit, le week-end et par les médecins remplaçants, puis recopiées par un infirmier dans le dossier patient ; ces prescriptions sur papier ne parviennent pas à la pharmacie, qui ne les relit pas.
- **L'interface** : en octobre 2027, l'interface entre le dossier patient de Lisseval et de Châtelvigne et le logiciel de la pharmacie s'est arrêtée pendant deux jours sans qu'aucune alerte se déclenche ; une cadre de santé de Lisseval l'a signalé en constatant des livraisons incomplètes. La pharmacie a ressaisi à la main environ 300 prescriptions.
- **L'administration** : les infirmiers enregistrent les administrations sur l'ordinateur portable du chariot de soins. Sur une semaine de relevés dans quatre unités, une administration sur trois a été enregistrée en fin de poste, en une seule fois, pour plusieurs patients.
- **Les comptes** : dans 9 des 38 unités, toutes à Lisseval ou à Châtelvigne, les infirmiers utilisent sur le chariot un compte commun à l'unité, « pour gagner du temps » ; on ne peut pas savoir qui a enregistré une administration.
- **Les droits d'accès** : aucune revue des droits n'a eu lieu depuis la fusion. Environ 120 comptes d'agents partis en 2026 et 2027 sont encore actifs dans le dossier patient de Lisseval et de Châtelvigne ; les internes reçoivent le droit de prescrire sans date de fin.
- **Les erreurs déclarées en 2027** :

| Étape | Erreurs déclarées | Précision |
|---|---|---|
| Prescription | 60 | dont 40 sur des prescriptions rédigées sur papier ou recopiées |
| Préparation et livraison par la pharmacie | 20 | — |
| Administration | 100 | médicament oublié, donné deux fois ou à une mauvaise heure |
| **Total** | **180** | Lisseval et Châtelvigne, qui réunissent 290 des 620 lits et places, en déclarent 110 |

**C. La mission**

- **L'équipe** : Mme Florence CAZALBÈRE, auditrice interne, rattachée au directeur depuis 2026, venue du contrôle de gestion, travaille seule ; elle n'a jamais audité le système d'information. Elle est assistée de M. Thibault ROMÉGUIÈRE, auditeur des systèmes d'information au cabinet CORVALDE Conseil (cabinet fictif), pour quinze jours de travail. En 2025, ce cabinet a accompagné le paramétrage de l'interface entre le dossier patient de Lisseval et de Châtelvigne et le logiciel de la pharmacie.
- **Le calendrier** : trois mois, de février à fin avril 2028, pour un rapport présenté au directoire en mai 2028.
- **Les audités** : la pharmacie et les unités de soins n'ont jamais été auditées. Le Dr MORVEZAC : « Je soutiens la mission, mais mes équipes craignent qu'on cherche des coupables. » Un cadre de santé de Châtelvigne : « Les infirmiers de nuit ne verront jamais les auditeurs. »
- **Les données** : M. ROMÉGUIÈRE demande une extraction complète des prescriptions et des administrations de 2027, avec le nom des patients, pour l'analyser dans les locaux de son cabinet.

### ANNEXE 3.2 – Les équipements biomédicaux connectés (note de M. Romain BESSARGUE, ingénieur biomédical, et de Mme Inès MARZOLAC, responsable de la sécurité des systèmes d'information, décembre 2027)

**A. Le parc**

| Équipements reliés au réseau | Nombre | Observations |
|---|---|---|
| Pompes à perfusion | 500 | achetées entre 2016 et 2024, deux fabricants ; la bibliothèque des médicaments (doses et débits autorisés) est chargée par le réseau |
| Moniteurs de surveillance des patients | 320 | 120 ont plus de dix ans et fonctionnent avec un système d'exploitation qui ne reçoit plus de mises à jour de sécurité ; ils conservent les mesures des patients des derniers jours |
| Appareils d'imagerie et automates du laboratoire | 80 | 30 fonctionnent avec un système d'exploitation qui ne reçoit plus de mises à jour de sécurité |
| **Total** | **900** | environ 150 équipements, soit un sur six, sans mises à jour de sécurité |

- **L'inventaire** : l'ingénierie biomédicale tient l'inventaire des 4 800 équipements biomédicaux pour leur maintenance, sans indiquer lesquels sont reliés au réseau ni leurs versions de logiciel ; la DSI ne tient aucune liste de ces équipements. Le chiffre de 900 est une estimation.
- **Le réseau** : les équipements sont reliés au même réseau que les postes de travail des agents.
- **La maintenance à distance** : les fabricants des pompes, des moniteurs, des appareils d'imagerie et des automates se connectent à distance pour la maintenance, chacun par son propre accès, ouvert en permanence. La DSI ne sait ni quand ils se connectent ni ce qu'ils font.
- **Le renouvellement** : les équipements sont remplacés à la fin de leur durée d'usage ; aucun critère de sécurité n'intervient dans leur choix. En 2027, 40 moniteurs remplacés ont été repris par leur fabricant sans que les mesures des patients qu'ils contenaient aient été effacées.

**B. Les incidents et les alertes de 2027**

- **Le scanner** : le vendredi 12 mars 2027, une mise à jour lancée à distance par le fabricant du scanner de Bramonde, sans prévenir l'hôpital, l'a rendu inutilisable pendant 36 heures ; 25 patients des urgences ont dû être transportés vers un autre hôpital pour leur examen.
- **Les pompes à perfusion** : le lundi 14 juin 2027, une coupure du réseau de quatre heures à Lisseval a effacé la bibliothèque des médicaments de 60 pompes ; les infirmiers les ont reprogrammées à la main pendant deux jours, sans procédure écrite, en vérifiant chaque réglage à deux. Aucune erreur n'a été déclarée.
- **L'alerte** : en septembre 2027, la RSSI a reçu une alerte signalant un logiciel malveillant qui vise les moniteurs dont le système d'exploitation ne reçoit plus de mises à jour ; dans un hôpital d'une autre région, il est entré par l'accès à distance d'un fabricant, et un service a dû surveiller ses patients sans moniteurs reliés au poste de soins pendant trois jours.

**C. Le projet d'outil d'IA de détection (note de Mme MARZOLAC)**

- **Le principe** : un outil d'un prestataire de sécurité (fictif), fondé sur l'apprentissage automatique, observe pendant un mois les échanges de chaque équipement relié au réseau, en déduit son comportement habituel, puis signale les écarts : connexion vers une adresse inhabituelle, volume de données anormal, connexion à une heure inhabituelle. Il dresse aussi la liste des équipements qu'il voit sur le réseau.
- **L'essai** : pendant quatre semaines, en novembre et décembre 2027, à Bramonde, l'outil a émis 1 200 alertes ; après vérification, la RSSI en a jugé une trentaine utiles, dont deux connexions d'un fabricant un dimanche à 3 h et un moniteur qui envoyait des données vers une adresse à l'étranger.
- **Les options proposées par le prestataire** : bloquer automatiquement tout équipement au comportement anormal ; analyser aussi l'activité de chaque agent (heures de connexion, dossiers patients consultés) pour repérer des « comportements à risque ».
- **Les moyens** : Mme MARZOLAC, RSSI depuis mai 2027, travaille seule, aux heures de bureau ; personne ne traiterait les alertes la nuit ni le week-end.

**D. L'échelle d'évaluation des risques proposée par la RSSI**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | faible : jamais survenu dans l'établissement ni dans un autre hôpital connu | limitée : gêne pour les équipes, sans retard de soins ni atteinte à des données |
| 2 | moyenne : survenu dans un autre hôpital, ou dans l'établissement il y a plus de deux ans, ou dont une partie des causes seulement est présente dans l'établissement | sérieuse : soins ou examens retardés dans un service, données de quelques patients exposées |
| 3 | forte : survenu dans l'établissement depuis moins de deux ans, ou dont toutes les causes sont présentes dans l'établissement | grave : soins interrompus ou erreur de traitement possible dans plusieurs unités, données de nombreux patients divulguées |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.3 – Quand le réseau s'arrête (récit de l'exercice de crise des 23 et 24 novembre 2027 et note de Mme Inès MARZOLAC, RSSI, décembre 2027)

**A. Le scénario**

Dans la nuit du mardi 23 au mercredi 24 novembre 2027, de 22 h à 6 h, la direction a simulé l'arrêt des deux dossiers patients dans les trois sites. Les équipes de nuit étaient prévenues qu'il s'agissait d'un exercice ; des observateurs ont suivi six unités, deux par site. C'est le premier exercice de ce type depuis la fusion.

**B. Ce qui a été observé**

- **Les procédures sur papier** : à Bramonde, chaque unité dispose d'un classeur de procédures dégradées, écrit en 2019, avec des formulaires de prescription, d'administration et de demande d'examens ; sur 40 soignants de nuit interrogés, 12 savaient où il se trouvait et 3 l'avaient déjà utilisé. À Lisseval, la procédure de l'ancien hôpital, de 2016, renvoie à un logiciel qui n'existe plus. À Châtelvigne, aucun formulaire n'a été trouvé : les infirmiers ont noté les soins sur des feuilles volantes.
- **La décision** : personne ne savait qui décide de passer en fonctionnement dégradé, ni de revenir au fonctionnement normal. L'administrateur de garde n'a été prévenu qu'à 23 h 30.
- **L'astreinte de la DSI** : à Lisseval et à Châtelvigne, le numéro d'astreinte affiché était celui d'un technicien parti en 2026. À Bramonde, l'agent d'astreinte a été joint à 23 h 40, une heure quarante après le début de l'exercice ; il ne connaissait pas le dossier patient de Lisseval et de Châtelvigne, administré par un seul agent de la DSI.
- **Les cadres de santé** : les cadres de santé de nuit ne savaient pas s'ils devaient rappeler du personnel, ni qui prévenait les médecins de garde.
- **La pharmacie** : la pharmacienne de garde n'avait aucun moyen de connaître les traitements en cours des patients de Lisseval et de Châtelvigne ; le rôle de la pharmacie en fonctionnement dégradé n'est écrit nulle part.
- **Les équipements biomédicaux** : personne n'a su dire si les moniteurs continuaient d'envoyer leurs alarmes au poste de soins sans les dossiers patients ; l'ingénieur biomédical n'a pas d'astreinte.
- **Les prestataires** : les éditeurs des deux dossiers patients n'ont pas été appelés ; leurs contrats ne prévoient aucune intervention la nuit.
- **Le retour à la normale** : le lendemain, les soignants ont ressaisi huit heures de soins dans les dossiers patients ; à Châtelvigne, des feuilles ont été perdues.

**C. La note de la RSSI**

- **Les règles** : aucune politique de sécurité du système d'information n'a été écrite depuis la fusion. Bramonde dispose d'une charte informatique de 2018 ; Lisseval et Châtelvigne n'ont aucune règle écrite.
- **Les systèmes critiques** : personne n'a dressé la liste des systèmes dont l'arrêt arrête les soins ou met des patients en danger. Je cite au moins les deux dossiers patients, le logiciel de la pharmacie, ceux du laboratoire et de l'imagerie, les équipements biomédicaux reliés au réseau, le réseau et la téléphonie.
- **Les responsabilités** : je suis rattachée à la responsable de la DSI, Mme Corinne VAURAGNE, et je n'ai jamais présenté la sécurité au directoire. Les équipements biomédicaux relèvent de la direction des travaux et de l'ingénierie biomédicale, les droits d'accès de chaque service de son chef de service et de son cadre de santé, et les contrats des éditeurs de la direction des achats et de la logistique. Le délégué à la protection des données, juriste à mi-temps, n'a pas été associé à l'exercice.
- **Ma demande** : « Je ne peux pas porter seule la sécurité de trois sites : il faut des règles approuvées par la direction, des responsables désignés pour chaque système critique et des exercices réguliers. »

### ANNEXE 3.4 – Un numérique plus responsable (note de M. Olivier PRADELIS, directeur des travaux et de l'ingénierie biomédicale, et demande de la commission de développement durable, janvier 2028)

**A. La note de M. PRADELIS**

- **Les postes et terminaux** : 2 300 postes fixes, ordinateurs portables, chariots de soins, tablettes et téléphones professionnels sont renouvelés tous les quatre ans, par lots entiers, quel que soit leur état, soit environ 575 achats par an. Environ 900 anciens postes et écrans attendent dans un local de Lisseval, sans décision ; aucun n'est réparé ni réemployé. Les équipements numériques sont choisis sur leur prix et leurs caractéristiques techniques, sans critère de durée de vie, de réparabilité ni de reprise.
- **Les écrans la nuit** : un relevé de décembre 2027 montre que, dans les bureaux et les salles de consultation, 70 % des postes restent allumés la nuit et le week-end. Dans les unités de soins, ouvertes jour et nuit, les postes doivent rester disponibles.
- **Les imprimantes** : 1 100 imprimantes, une pour deux postes, dont neuf sur dix sont individuelles ; environ 20 millions de pages imprimées par an, dont des dossiers imprimés pour être transmis d'un site à l'autre.
- **Le portail des patients** : la page de prise de rendez-vous pèse environ 8 Mo et charge plus de 150 éléments (images, vidéo de présentation, carte) ; elle s'affiche mal, ou pas du tout, sur les téléphones de plus de cinq ans. Seuls 10 % des rendez-vous de Bramonde sont pris en ligne. « Parcours 2032 » prévoit d'étendre le portail aux trois sites.
- **Les salles informatiques** : les deux salles, à Bramonde (2008) et à Lisseval (2012), consomment environ 900 MWh par an, dont près de la moitié pour la climatisation et l'alimentation électrique ; leur indicateur d'efficacité énergétique (PUE) est estimé à 2,0. Leur climatisation est à remplacer d'ici 2030. Elles stockent environ 600 To de données, dont 70 % d'images d'imagerie ; ce volume double tous les cinq ans. Aucune durée de conservation n'est appliquée aux fichiers bureautiques et aux copies : 40 % des fichiers des serveurs de fichiers n'ont pas été ouverts depuis plus de trois ans.
- **L'offre d'hébergement externe** : NIVÉLIA Data (hébergeur fictif) propose d'accueillir les serveurs et les données de l'hôpital dans son centre de données, mis en service en 2024 à 120 km de Bramonde ; il annonce un PUE de 1,3, une électricité d'origine renouvelable et la récupération de la chaleur pour chauffer des serres voisines. Il ne publie ni la consommation réelle ni les émissions de chaque client. Les deux salles seraient fermées en 2030. Tous les échanges des trois sites passeraient alors par des liaisons réseau vers ce centre de données ; en 2027, les liaisons de Lisseval et de Châtelvigne ont été coupées six fois. L'autre option est de moderniser les deux salles d'ici 2030.
- **Les objets connectés de la télésurveillance** : chaque patient suivi reçoit de DOMIVEILLE une balance, un tensiomètre et un boîtier neufs. À la fin du suivi, les familles jettent le plus souvent ces objets : en 2027, environ 150 patients sont sortis du programme, une vingtaine de lots ont été rapportés à l'hôpital, puis jetés. « Parcours 2032 » prévoit de suivre 1 500 patients.

**B. La demande de la commission de développement durable de l'établissement (séance du mardi 18 janvier 2028)**

« Le quatrième objectif de "Parcours 2032" vise aussi l'empreinte du numérique, mais l'hôpital n'a aucune stratégie du numérique responsable. Nous demandons qu'une stratégie nous soit présentée avant l'été 2028, avec ses engagements jusqu'en 2032. Nous refusons qu'elle se réduise à éteindre les écrans. Des soignants craignent aussi que la sobriété leur retire des postes dans les unités de soins. »

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité. | En vigueur |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données de santé bénéficient d'une protection renforcée. Les données personnelles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est consignée dans un registre et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | Approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel. | Application générale depuis le 02/08/2026 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

« Parcours 2032 » veut doter les trois sites d'un système d'information unique et sûr et réduire l'empreinte environnementale de l'hôpital, y compris celle de son numérique. Or le circuit informatisé du médicament n'est pas maîtrisé à Lisseval et à Châtelvigne, 900 équipements biomédicaux sont reliés au réseau sans inventaire ni règles, l'exercice de crise de novembre 2027 a montré que personne ne sait fonctionner sans les dossiers patients, et l'hôpital n'a aucune stratégie du numérique responsable. M. MARQUENOT vous demande de préparer l'audit du circuit informatisé du médicament, d'évaluer les risques des équipements biomédicaux connectés, de proposer la politique de sécurité de l'établissement et la gouvernance de ses systèmes critiques, puis sa stratégie du système d'information responsable. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – L'audit du circuit informatisé du médicament (3 points)**

a) Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, la démarche de la mission d'audit du circuit informatisé du médicament : ses étapes et ses livrables dans le délai fixé, la cartographie du processus, de la prescription à l'enregistrement de l'administration (acteurs, applications, risques), l'évaluation des risques qui oriente les travaux, puis trois contrôles internes à tester, en précisant pour chacun sa nature et la façon de le tester. Aucune réglementation du médicament ni de la pharmacie, aucune expertise médicale, aucune écriture, aucune règle comptable ni aucun audit légal ne sont attendus.

b) Indiquez trois facteurs de succès et trois points de vigilance propres à cette mission.

**3.2 – Les risques des équipements biomédicaux connectés et l'outil d'IA de détection (3 points)**

a) Identifiez, à partir de l'annexe 3.2, quatre risques des équipements biomédicaux connectés, formulés chacun comme un événement redouté et rattachés chacun à une catégorie différente de la typologie des risques du système d'information (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier). Évaluez-les avec l'échelle de l'annexe 3.2 D et proposez un traitement pour chacun. Aucune réglementation des dispositifs médicaux et aucun paramétrage d'équipement ne sont attendus.

b) Appréciez l'apport et les limites de l'outil d'IA de détection proposé par la RSSI, y compris sur le plan éthique, puis indiquez à quelles conditions vous le retiendriez. L'AI Act n'est à citer qu'en principe, sans classement du système au regard de ce règlement.

**3.3 – La politique de sécurité et la gouvernance des systèmes critiques (3,5 points)**

a) Après avoir défini la politique de sécurité du système d'information et la résilience organisationnelle, proposez, à partir de l'annexe 3.3, quatre axes de la politique de sécurité du système d'information de l'établissement, dont au moins un sur les procédures dégradées, un sur les exercices et un sur la gouvernance des systèmes critiques, chacun justifié par un constat de l'annexe. Aucun plan de continuité détaillé ni aucune durée maximale d'interruption n'est à chiffrer ; aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme, aucun droit de la fonction publique ne sont attendus.

b) Précisez, dans un tableau, les rôles et les responsabilités de six acteurs dans la gouvernance des systèmes critiques de l'établissement, puis indiquez et justifiez le rattachement que vous proposez pour la RSSI.

**3.4 – La stratégie du système d'information responsable (3,5 points)**

a) Après avoir distingué le Green IT, l'IT for green et la sobriété numérique, proposez, à partir de l'annexe 3.4, la stratégie du système d'information responsable du Centre hospitalier de Bramonde jusqu'en 2032 : son ambition, ses principes et ses étapes, en répondant à la crainte des soignants.

b) Retenez quatre bonnes pratiques Green IT, l'une sur l'écoconception du portail des patients, une sur la durée de vie des équipements, une sur la mutualisation et une sur les objets connectés de la télésurveillance, chacune appuyée sur un fait de l'annexe 3.4.

c) Appréciez l'option d'un hébergement externe des données de l'hôpital chez NIVÉLIA Data au regard de la réduction de l'empreinte environnementale, en la comparant à la modernisation des deux salles informatiques, puis formulez votre recommandation. Aucun calcul d'empreinte ni aucun chiffrage n'est attendu, et aucune règle propre à l'hébergement des données de santé n'est à citer.
