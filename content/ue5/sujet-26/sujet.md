# DSCG UE 5 — Management des systèmes d'information — Sujet d'entraînement complet n° 26

Durée de l'épreuve : 3 heures – Coefficient : 1

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026.

**Document et matériel autorisés** : Aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Le sujet se présente sous la forme de 3 dossiers indépendants :

| Dossier | Intitulé | Points | Durée conseillée |
|---|---|---:|---|
| DOSSIER 1 | ALIGNER LE SYSTÈME D'INFORMATION SUR « PARCOURS 2032 » ET CONDUIRE SES PREMIERS PROJETS | 14 points | 1 h 03 |
| DOSSIER 2 | ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES PATIENTS, ET PILOTER LA TÉLÉSURVEILLANCE | 13 points | 58 min |
| DOSSIER 3 | AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DE L'HÔPITAL | 13 points | 59 min |

Le sujet comporte 18 annexes, dont 1 communes aux dossiers.

| Dossier | Annexe | Intitulé |
|---|---|---|
| Tous les dossiers | Annexe 1.1 | Présentation du Centre hospitalier de Bramonde et chiffres clés |
| DOSSIER 1 | Annexe 1.2 | « Parcours 2032 » et le système d'information (extraits du projet d'établissement, matrice ébauchée par la DSI et demandes des services, décembre 2027) |
|  | Annexe 1.3 | La gouvernance du système d'information après la fusion (note de Mme Corinne VAURAGNE, responsable de la DSI, et témoignages, janvier 2028) |
|  | Annexe 1.4 | La télésurveillance et la cartographie des trois sites (présentation du Dr Claire SALVEDÈNE, cardiologue référente du projet pilote, et cartographie établie par la DSI, janvier 2028) |
|  | Annexe 1.5 | Le projet de logiciel unique de rendez-vous et d'admission PASSAVIA (fiche du projet, extraits du cahier des charges, registre des risques, plan qualité et constats de la recette, janvier 2028) |
|  | Annexe 1.6 | Ce que savent les soignants (constats de Mme Nathalie GARDEBOSC, directrice des soins, et témoignages, janvier 2028) |
|  | Annexe 1.7 | Repères (au 31/12/2026) |
| DOSSIER 2 | Annexe 2.1 | Les séjours et les mouvements des patients (note de Mme Agnès PEYROLADE, cadre supérieure de santé chargée de la gestion des lits, janvier 2028) |
|  | Annexe 2.2 | Les identités des patients (constats de Mme Corinne VAURAGNE, responsable de la DSI, et de M. Ludovic BOUZAGUET, responsable du bureau des admissions de Bramonde, décembre 2027) |
|  | Annexe 2.3 | Le passage aux urgences en 2026 (note du Dr Vincent ESCARDOLLE, chef du service des urgences, et tableaux extraits du logiciel des urgences et des tableurs des lits, décembre 2027) |
|  | Annexe 2.4 | Les données des patients (note de Mme Corinne VAURAGNE, responsable de la DSI, janvier 2028, et deux demandes reçues en décembre 2027) |
|  | Annexe 2.5 | Le pilotage du programme de télésurveillance (note de Mme Laure MONTAGRIEU, contrôleuse de gestion, janvier 2028) |
|  | Annexe 2.6 | Repères (au 31/12/2026) |
| DOSSIER 3 | Annexe 3.1 | Le circuit informatisé du médicament (demande de M. Laurent MARQUENOT et constats du Dr Agathe MORVEZAC, pharmacienne cheffe, janvier 2028) |
|  | Annexe 3.2 | Les équipements biomédicaux connectés (note de M. Romain BESSARGUE, ingénieur biomédical, et de Mme Inès MARZOLAC, responsable de la sécurité des systèmes d'information, décembre 2027) |
|  | Annexe 3.3 | Quand le réseau s'arrête (récit de l'exercice de crise des 23 et 24 novembre 2027 et note de Mme Inès MARZOLAC, RSSI, décembre 2027) |
|  | Annexe 3.4 | Un numérique plus responsable (note de M. Olivier PRADELIS, directeur des travaux et de l'ingénierie biomédicale, et demande de la commission de développement durable, janvier 2028) |
|  | Annexe 3.5 | Repères (au 31/12/2026) |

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

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « PARCOURS 2032 » ET CONDUIRE SES PREMIERS PROJETS (14 points)

### ANNEXE 1.2 – « Parcours 2032 » et le système d'information (extraits du projet d'établissement, matrice ébauchée par la DSI et demandes des services, décembre 2027)

**A. Les objectifs déclinés en processus (extraits du projet d'établissement)**

| Objectif | Ce que le projet d'établissement en attend |
|---|---|
| 1. Virage ambulatoire | des patients de chirurgie programmés plus tôt et mieux préparés : rendez-vous et préadmission avant l'opération, appel la veille, sortie le soir même, appel le lendemain ; le suivi à domicile par télésurveillance étendu de l'insuffisance cardiaque à d'autres maladies chroniques et aux patients de Lisseval et de Châtelvigne |
| 2. Urgences | une durée moyenne de passage réduite d'un tiers : des patients accueillis, pris en charge puis orientés (retour à domicile ou hospitalisation) plus vite |
| 3. Système d'information unique et sûr | un seul logiciel de rendez-vous et d'admission, puis, à terme, un seul dossier patient pour les trois sites ; des informations qui suivent le patient d'un site à l'autre |
| 4. Empreinte environnementale | moins de déplacements des patients et des agents entre les sites, des bâtiments et un numérique plus sobres |

**B. La matrice ébauchée par la DSI**

Mme Corinne VAURAGNE a rempli seule cette matrice en décembre 2027, à partir de la liste des applications. Une croix indique que, selon la DSI, le processus contribue à l'objectif.

| Processus | Applications actuelles | Objectif 1 Ambulatoire et domicile | Objectif 2 Urgences | Objectif 3 SI unique et sûr | Objectif 4 Empreinte |
|---|---|---|---|---|---|
| Programmation du bloc opératoire | logiciel du bloc (Bramonde) ; tableur de l'unité de chirurgie ambulatoire, où le programme est saisi une seconde fois | X | | | |
| Rendez-vous et admission | trois logiciels de rendez-vous et d'admission, un par site ; portail des patients (Bramonde, rendez-vous seulement) | | | X | |
| Sortie et suivi à domicile | plateforme de télésurveillance DOMIVEILLE ; courrier de sortie rédigé dans chacun des deux dossiers patients ; appels de la veille et du lendemain notés sur papier | X | | | |
| Accueil aux urgences | module urgences du dossier patient de Bramonde | | X | | |
| Gestion des lits | un tableur par site, mis à jour par téléphone par les cadres de santé | | | | |
| — | aucune application | | | | aucune donnée |

Note de la DSI : « La colonne de l'objectif 4 reste vide : nous ne savons pas ce que consomme notre numérique. La gestion des lits n'est reliée à aucun objectif : ce n'est qu'un tableur. »

**C. Les demandes des services reçues par la DSI en 2027 (liste sans ordre de priorité)**

| N° | Demandeur | Demande |
|---|---|---|
| D1 | unité de chirurgie ambulatoire | envoyer automatiquement aux patients un message de rappel la veille de l'opération et un questionnaire le lendemain |
| D2 | service des urgences | un écran qui montre en temps réel les patients en attente d'un lit et les lits disponibles dans les trois sites |
| D3 | cardiologie | relier la plateforme de télésurveillance aux deux dossiers patients |
| D4 | direction des finances | remplacer les tableurs de suivi des contrats de maintenance |
| D5 | maternité | une application de préparation à la naissance pour les futures mères |
| D6 | imagerie | permettre aux patients de prendre en ligne leurs rendez-vous d'examen, quel que soit le site |
| D7 | direction des travaux | des compteurs connectés pour suivre la consommation d'énergie des bâtiments |
| D8 | direction des ressources humaines | une application de gestion des remplacements des soignants |

### ANNEXE 1.3 – La gouvernance du système d'information après la fusion (note de Mme Corinne VAURAGNE, responsable de la DSI, et témoignages, janvier 2028)

**A. Note de la responsable de la DSI**

- **Les instances** : depuis la fusion, aucune instance commune ne traite du système d'information. L'ancien comité informatique de l'hôpital de Bramonde ne se réunit plus depuis 2024 ; Lisseval et Châtelvigne n'en avaient pas. La DSI n'est jamais invitée au directoire.
- **Les demandes** : en 2027, la DSI a reçu 140 demandes de nouvelles applications ou d'évolutions : 55 par les chefs de service, par courriel ou en réunion, 35 par la direction des finances, souvent à l'échéance d'un contrat, et 50 par appel direct d'un médecin ou d'un cadre de santé à un technicien. Aucune n'est enregistrée ni classée ; « le premier qui appelle est servi ».
- **La charge** : la DSI consacre environ 60 % de son temps à l'exploitation et au dépannage ; vingt projets sont menés en même temps, dont la moitié est en retard. Les correspondants de Lisseval et de Châtelvigne travaillent seuls.
- **Les achats hors DSI** : en 2027, deux services ont acheté seuls une application en ligne, par abonnement : le service de soins de suite et de réadaptation de Lisseval, pour suivre sur tablette les exercices des patients, et la maternité, pour échanger des messages avec les futures mères. La DSI l'a appris lors d'une panne.
- **Le pilotage** : aucun indicateur n'est suivi, ni délai de traitement des demandes, ni satisfaction des utilisateurs ; les choix d'applications et d'équipements ne tiennent compte d'aucun critère environnemental ni social.

**B. Témoignages**

- **Dr Bertrand LOUSTRÉAC, président de la CME** : « Les médecins ne sont jamais consultés. On nous impose des logiciels pensés pour l'administration, et nous découvrons les écrans le jour de la formation. Le logiciel unique de rendez-vous, je l'ai découvert à la recette. »
- **Mme Martine TRESCALÈNE, cadre de santé à Lisseval** : « Tout se décide à Bramonde. Nos demandes attendent des mois sans réponse ; alors le service de réadaptation a acheté son application. »
- **M. Éric TAURIGNAC, cadre de santé à Châtelvigne** : « Notre correspondant informatique est seul pour tout le site. Quand il est en congé, nous appelons Bramonde, qui nous dit de patienter. »
- **Mme Isabelle FONTAREUIL, directrice des finances** : « Je finance ce qui arrive à échéance. Personne ne me dit ce qui sert le projet d'établissement et ce qui peut attendre. »
- **Mme Nathalie GARDEBOSC, directrice des soins** : « Les soignants utilisent le système d'information jour et nuit, dans les trois sites. Ils doivent avoir leur mot à dire, et pas seulement à Bramonde. »
- **Mme Corinne VAURAGNE** : « Nous sommes débordés et on nous reproche tout. Les services nous voient comme un guichet de dépannage, la direction comme un poste de dépenses. »

### ANNEXE 1.4 – La télésurveillance et la cartographie des trois sites (présentation du Dr Claire SALVEDÈNE, cardiologue référente du projet pilote, et cartographie établie par la DSI, janvier 2028)

**A. Le projet pilote de télésurveillance**

- **Les patients** : depuis 2026, 400 patients atteints d'insuffisance cardiaque, presque tous suivis par les cardiologues de Bramonde, sont surveillés à domicile après une hospitalisation.
- **Le fonctionnement** : chaque patient dispose d'une balance et d'un tensiomètre connectés. Chaque matin, ses mesures sont transmises, par un petit boîtier relié au réseau de téléphonie mobile, à la plateforme de la jeune entreprise DOMIVEILLE, utilisée par navigateur. Le cardiologue fixe pour chaque patient des seuils d'alerte (prise de poids rapide, tension trop haute ou trop basse). Quand une mesure dépasse un seuil, ou quand aucune mesure n'arrive, la plateforme affiche une alerte.
- **Le traitement des alertes** : deux infirmières de coordination, à Bramonde, traitent les alertes du lundi au vendredi, de 8 h à 18 h : elles appellent le patient, vérifient la mesure et préviennent le cardiologue si nécessaire. Les alertes du week-end sont traitées le lundi.
- **Les volumes** : environ 1 200 alertes par mois, dont environ deux sur trois se révèlent non pertinentes (balance mal posée, mesure oubliée, boîtier débranché). À organisation constante, 1 500 patients produiraient environ 4 500 alertes par mois.
- **Le dossier patient** : la plateforme n'est reliée à aucun des deux dossiers patients. Les patients y sont inscrits à la main ; chaque mois, les infirmières ressaisissent un compte rendu de suivi dans le dossier patient du site concerné.
- **Les limites signalées** : une trentaine de patients habitent des zones mal couvertes par le réseau mobile ; plusieurs patients âgés ont renoncé, gênés par les objets connectés.

**B. L'outil d'IA de tri des alertes proposé par DOMIVEILLE**

- DOMIVEILLE propose un module complémentaire fondé sur l'apprentissage automatique. Le modèle a été entraîné sur les alertes de 2026 et de 2027 et sur les décisions prises par les infirmières pour chacune d'elles. Pour toute nouvelle alerte, il calcule un score et la classe en « à traiter en priorité », « à vérifier » ou « probablement non pertinente ».
- DOMIVEILLE annonce que « plus de la moitié des alertes non pertinentes pourraient être écartées sans intervention humaine ». Elle souhaite utiliser les données des patients de l'hôpital pour améliorer son modèle et le proposer à d'autres clients.
- **Mme Sandrine OUSTRIAC, infirmière de coordination** : « Si l'outil écarte une vraie alerte, qui en répond ? Et il n'a appris que sur nos patients cardiaques : que fera-t-il avec des patients diabétiques ? »

**C. La cartographie applicative simplifiée (DSI, janvier 2028)**

| Application | Domaine | Sites | Flux existants | Remarques de la DSI |
|---|---|---|---|---|
| Trois logiciels de rendez-vous et d'admission | accueil des patients | un par site | identité du patient et admission envoyées au dossier patient du site | aucun échange entre les trois logiciels : un patient venu dans deux sites y est créé deux fois |
| Portail des patients | prise de rendez-vous en ligne | Bramonde | rendez-vous envoyés au logiciel de Bramonde | aucun rendez-vous en ligne à Lisseval ni à Châtelvigne |
| Dossier patient de Bramonde (dont module urgences) | soins | Bramonde | reçoit les identités, les résultats du laboratoire et les comptes rendus d'imagerie | — |
| Dossier patient de Lisseval et Châtelvigne | soins | Lisseval, Châtelvigne | reçoit les identités | résultats du laboratoire reçus en document par messagerie, puis classés à la main |
| Logiciel du laboratoire | analyses | commun depuis 2025 | résultats envoyés au dossier patient de Bramonde | aucun envoi automatique vers l'autre dossier patient |
| Imagerie (archivage et diffusion des images) | examens d'imagerie | commun depuis 2025 | images consultables depuis les deux dossiers patients | — |
| Logiciel de la pharmacie | médicaments | commun depuis 2025 | flux non décrits dans cette cartographie | — |
| Logiciel du bloc opératoire | programmation et suivi des interventions | Bramonde | — | programme ressaisi dans le tableur de l'unité ambulatoire ; identité du patient ressaisie depuis le logiciel d'admission |
| Gestion des lits | lits disponibles | un tableur par site | aucun | mis à jour par téléphone ; aucun lien avec les admissions ni avec les urgences |
| Plateforme de télésurveillance DOMIVEILLE | suivi à domicile | projet pilote (Bramonde) | reçoit les mesures des balances et des tensiomètres | aucun lien avec les logiciels d'admission ni avec les dossiers patients |
| Applications achetées par la réadaptation (Lisseval) et la maternité | suivi des exercices ; messages aux futures mères | Lisseval, Bramonde | inconnus | découvertes par la DSI en 2027 |
| Gestion financière, paie et gestion du temps | gestion | communes depuis 2026 | — | — |

Les équipements biomédicaux reliés au réseau ne figurent pas dans cette cartographie. Aucune cartographie n'existait avant ce tableau ; il ne décrit ni les processus ni les fonctions, et personne n'est chargé de le tenir à jour.

### ANNEXE 1.5 – Le projet de logiciel unique de rendez-vous et d'admission PASSAVIA (fiche du projet, extraits du cahier des charges, registre des risques, plan qualité et constats de la recette, janvier 2028)

**A. Fiche du projet**

- **Objet** : remplacer les trois logiciels de rendez-vous et d'admission par PASSAVIA, progiciel de l'éditeur ORLÉVANCE Informatique, installé dans la salle informatique de Bramonde et maintenu par l'éditeur, qui s'y connecte à distance.
- **Acteurs** : un comité de pilotage présidé par M. MARQUENOT ; un chef de projet à la DSI, M. Yannick SORBÈZE, seul agent de la DSI à connaître le produit ; quatre agents des bureaux des admissions, tous de Bramonde, utilisateurs clés.
- **Calendrier** : cahier des charges en 2026 ; paramétrage en 2027 ; recette de janvier à mars 2028 ; mise en service prévue à Bramonde en juin 2028, puis à Lisseval et à Châtelvigne en septembre 2028.
- **Adaptations** : à la demande des trois sites, qui souhaitaient garder leurs habitudes, ORLÉVANCE Informatique a réalisé 35 développements spécifiques. L'éditeur publie deux nouvelles versions de PASSAVIA par an.
- **Données** : les identités, les rendez-vous à venir et l'historique des admissions des trois logiciels actuels sont à reprendre dans PASSAVIA.

**B. Extraits du cahier des charges (2026)**

| Partie | Contenu |
|---|---|
| 1. Contexte et objectifs | un seul logiciel pour les trois sites ; un accueil plus rapide des patients |
| 2. Besoins fonctionnels (42 pages) | prise de rendez-vous et gestion des agendas des consultations ; préadmission ; admission et sortie ; impression des étiquettes et des bracelets d'identification ; statistiques d'activité |
| 3. Exigences techniques (une page) | « Le logiciel fonctionne sur les postes de travail de l'hôpital. L'éditeur assure la maintenance. » |
| 4. Calendrier | mise en service en 2028 |

**C. Registre des risques du projet (2027)**

| Risque | Probabilité | Impact | Mesure |
|---|---|---|---|
| Retard du paramétrage | moyenne | fort | relances de l'éditeur |
| Retard de la formation des agents des admissions | moyenne | moyen | formations groupées en mai 2028 |
| Retard de livraison des corrections par l'éditeur | forte | fort | relances de l'éditeur |

**D. Le plan qualité du projet (adopté en mars 2027)**

- Une **revue à chaque jalon** (fin du paramétrage, fin de la recette, mise en service), avec un procès-verbal signé par le comité de pilotage.
- Un **cahier de recette** pour chaque site, dont les cas de test sont reliés aux exigences du cahier des charges.
- Des **critères d'acceptation** : aucune anomalie bloquante, dix anomalies majeures au plus, au moins 95 % des cas de test réussis.
- Une **gestion des anomalies** : chaque anomalie est enregistrée dans l'outil de suivi, classée (bloquante, majeure, mineure), confiée à un responsable, corrigée puis testée à nouveau.
- Une **procédure des demandes d'évolution** : toute demande est présentée au comité de pilotage, qui l'accepte ou la refuse.

**E. Les constats de la recette (note de M. SORBÈZE, fin janvier 2028)**

- Le jalon « fin du paramétrage » de décembre 2027 a été franchi sans revue ni procès-verbal : le comité de pilotage ne s'est pas réuni depuis septembre 2027.
- 180 anomalies sont enregistrées, dont 12 bloquantes ; 7 anomalies bloquantes attendent depuis plus de trois semaines, sans correction ni responsable désigné. Des anomalies sont signalées à l'éditeur par courriel sans être enregistrées.
- Le cahier de recette compte 320 cas de test : 300 pour Bramonde, 20 pour Lisseval et aucun pour Châtelvigne, dont les agendas de consultation réunissent pourtant plusieurs professionnels pour un même patient âgé. Aucun agent de Lisseval ni de Châtelvigne ne participe à la recette.
- 85 % des cas de test exécutés sont réussis.
- 25 demandes d'évolution ont été adressées directement à l'éditeur par des services, hors procédure ; 10 sont déjà développées et modifient des écrans déjà testés.
- La recette se fait sur une copie complète des données réelles des patients de Bramonde ; les testeurs se partagent un même identifiant.
- ORLÉVANCE Informatique indique que la version installée ne comporte pas la prise de rendez-vous en ligne, proposée dans un module complémentaire.

### ANNEXE 1.6 – Ce que savent les soignants (constats de Mme Nathalie GARDEBOSC, directrice des soins, et témoignages, janvier 2028)

**A. Constats de la directrice des soins**

- **Les protocoles de soins** : l'établissement compte près de 700 protocoles (préparation d'un patient avant une opération, prévention des chutes, surveillance d'une perfusion, accueil d'un patient âgé…) pour environ 250 sujets : la plupart existent en deux ou trois versions, une par ancien hôpital. À Bramonde, ils sont rangés dans un dossier partagé du réseau, classé par service ; à Lisseval et à Châtelvigne, dans des classeurs papier, dans chaque unité. Environ 40 % n'ont pas été revus depuis plus de cinq ans.
- **Les événements indésirables** : en 2027, 900 événements indésirables (chutes, erreurs de transmission, retards de prise en charge…) ont été déclarés. Chaque service analyse les siens en réunion, sans rien partager avec les autres services ni les autres sites. En 2027, deux chutes de patients la nuit, à Lisseval puis à Châtelvigne, avaient la même cause (sonnette hors de portée du lit) ; la seconde unité n'a connu la mesure prise par la première que six mois plus tard.
- **Les nouveaux venus** : environ 150 infirmiers sont recrutés chaque année, en majorité jeunes diplômés, et une trentaine d'intérimaires travaillent chaque semaine dans l'établissement, souvent sur plusieurs sites.
- **Les outils** : une GED et un intranet, issus de l'ancien hôpital de Bramonde, accessibles depuis les trois sites depuis 2026 ; ils sont organisés selon les services de l'ancien hôpital de Bramonde et servent surtout aux notes de service de la direction. Les soignants de Lisseval et de Châtelvigne n'y trouvent pas leurs services.
- **Les responsabilités** : personne n'est chargé de tenir les protocoles à jour ; la cellule qualité (deux agents) recense les déclarations d'événements indésirables.

**B. Témoignages**

- **Une infirmière de Châtelvigne, diplômée en 2027** : « La nuit, je cherche le protocole dans le classeur et j'en trouve deux versions. J'appelle l'infirmière de l'unité voisine. »
- **Un infirmier intérimaire** : « Chaque site fait à sa façon, et personne ne m'explique où sont les consignes. »
- **Mme Martine TRESCALÈNE, cadre de santé à Lisseval** : « Nous analysons nos événements indésirables avec sérieux, mais je ne sais jamais ce que les autres services en ont appris. »
- **Une infirmière de Bramonde, en poste depuis 25 ans** : « Ce que je sais, je l'ai appris des anciennes, au lit du patient. Je montre volontiers, mais je n'ai pas le temps d'écrire. »
- **Dr Bertrand LOUSTRÉAC, président de la CME** : « Les médecins valident des protocoles qui ne sont pas les mêmes d'un site à l'autre. Il en faut un par sujet pour tout l'hôpital, validé une fois et tenu à jour. »

### ANNEXE 1.7 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Alignement stratégique du système d'information | notion de cours | mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation ; elle se refait à chaque changement de stratégie et ne se réduit pas à un choix technique |
| Matrice d'alignement | notion de cours | tableau qui croise les objectifs stratégiques, les processus qui les servent et les applications qui soutiennent ces processus, pour repérer les objectifs mal servis, les doublons et les ruptures |
| Gouvernance du système d'information | notion de cours ; COBIT 2019 (ISACA) | ensemble des instances, des règles et des responsabilités par lesquelles la direction évalue les besoins, oriente les choix et surveille la performance et les risques du système d'information ; COBIT 2019 est un référentiel de gouvernance et de management du système d'information |
| Apprentissage automatique et IA générative | notions de cours | l'apprentissage automatique produit, à partir de données passées, un modèle qui prédit, classe ou attribue un score ; l'IA générative, une famille de ces techniques, produit des contenus nouveaux (textes, images) |
| Règlement sur l'intelligence artificielle | Règlement (UE) 2024/1689 du 13 juin 2024 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques : les obligations dépendent du niveau de risque du système ; depuis le 2 février 2025, les organisations qui utilisent des systèmes d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; application générale depuis le 2 août 2026 |
| Règlement général sur la protection des données | Règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données de santé bénéficient d'une protection renforcée ; l'établissement qui détermine les finalités et les moyens d'un traitement en est responsable ; un prestataire qui traite des données pour son compte agit sur ses instructions |
| Cartographie applicative | notion de cours | représentation des applications, de leurs domaines et des flux qui les relient (nature, sens) ; elle fait apparaître les doublons, les ressaisies, les applications isolées et les flux manquants, et se complète d'une vue des processus et des fonctions |
| Cahier des charges | notion de cours | il exprime les besoins fonctionnels (ce que le logiciel doit faire) et les exigences techniques (disponibilité, performances, interfaces, reprise des données, sécurité, exploitation, évolutivité), chacune vérifiable par un critère de recette |
| Risques d'un projet | notion de cours | identifier, coter (probabilité et impact), traiter et suivre les risques, y compris ceux de la maintenance (corrective, évolutive), de l'évolutivité et de la sécurité |
| Plan qualité et recette | notions de cours ; ISO 9001 — Systèmes de management de la qualité — Exigences, 6e édition (2026) | le plan qualité fixe l'organisation, les revues, le plan de tests, les critères d'acceptation et la gestion des anomalies et des changements ; la recette vérifie, cas de test à l'appui, que le logiciel répond aux exigences ; ISO 9001 est une norme de management de la qualité |
| Gestion des connaissances | notions de cours | connaissances tacites (savoir-faire incorporé dans les personnes) et explicites (formalisées et transmissibles) ; un dispositif de gestion des connaissances identifie, formalise, organise, diffuse, fait utiliser et met à jour les connaissances ; il combine des outils, des processus, des rôles et une culture du partage et ne se réduit pas à la numérisation de documents |

### Travail à faire

« Parcours 2032 » demande au système d'information de soutenir le virage ambulatoire, d'accélérer la prise en charge aux urgences, d'unifier les trois sites et de réduire l'empreinte de l'hôpital. Or le système d'information n'a jamais été relié au projet d'établissement, personne n'arbitre les demandes, la télésurveillance grandit en dehors des dossiers patients, le logiciel unique de rendez-vous et d'admission arrive en recette dans de mauvaises conditions, et les soignants des trois sites ne partagent ni leurs protocoles ni leurs retours d'expérience. M. MARQUENOT vous demande d'aligner le système d'information sur « Parcours 2032 », de proposer sa gouvernance, de situer la télésurveillance et son outil d'IA dans la cartographie des trois sites, de redresser le projet PASSAVIA, puis d'organiser le partage des connaissances des soignants. Vous mobiliserez pour cela les annexes 1.1 à 1.7 ainsi que vos connaissances professionnelles.

**1.1 – L'alignement du système d'information sur « Parcours 2032 » (3 points)**

a) Après avoir défini l'alignement stratégique du système d'information et expliqué le principe d'une matrice d'alignement, complétez la matrice de l'annexe 1.2 en corrigeant ses cases vides ou contestables, puis commentez-la en dégageant trois constats.

b) Proposez trois orientations du système d'information, chacune reliée à un objectif de « Parcours 2032 », à une technologie ou à un usage à saisir, et aux demandes de l'annexe 1.2 qu'elle reprend. Aucun chiffrage n'est demandé.

**1.2 – La gouvernance du système d'information (3 points)**

a) Après avoir défini la gouvernance du système d'information, proposez, à partir de l'annexe 1.3, une gouvernance du système d'information du Centre hospitalier de Bramonde associant la direction, la communauté médicale, les soignants des trois sites et la DSI : les instances (composition, fréquence, rôle), les règles d'arbitrage des demandes, deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe, et un critère de durabilité à appliquer aux choix.

b) Analysez trois tensions entre la DSI, la direction et les services de soins, et proposez pour chacune un levier pour la dépasser.

**1.3 – La télésurveillance, l'outil d'IA de tri des alertes et la cartographie des trois sites (3 points)**

a) Après avoir distingué l'apprentissage automatique de l'IA générative, expliquez, à partir de l'annexe 1.4, le fonctionnement et les usages de la télésurveillance des patients et de l'outil de tri des alertes proposé par DOMIVEILLE, puis présentez trois limites de ce dispositif. Aucune expertise médicale n'est attendue ; l'AI Act n'est à citer qu'en principe, sans classement du système au regard de ce règlement.

b) Après avoir défini la cartographie applicative, situez la plateforme de télésurveillance et l'outil de tri dans la cartographie des trois sites, en indiquant les flux à créer, puis relevez trois défauts de la cartographie actuelle à corriger, avec pour chacun la correction proposée.

**1.4 – Le projet PASSAVIA : cahier des charges, risques et plan qualité (2,5 points)**

a) Relevez, à partir de l'annexe 1.5, quatre exigences techniques qui manquent au cahier des charges de PASSAVIA, en justifiant chacune par un fait du cas.

b) Identifiez trois risques du projet, l'un de maintenance, l'un d'évolutivité et l'un de sécurité, et proposez pour chacun une mesure de traitement.

c) Après avoir défini le plan qualité d'un projet, appréciez son application d'après les constats de la recette, puis proposez trois actions correctives. Aucun nouveau plan qualité, aucun planning et aucun chiffrage ne sont demandés ; aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le partage des connaissances entre les soignants des trois sites (2,5 points)**

a) Après avoir distingué connaissances tacites et explicites, proposez, à partir de l'annexe 1.6, une stratégie de partage des connaissances entre les soignants des trois sites, soutenue par le système d'information : objectifs, connaissances visées en priorité, dispositif (pratiques et outils) et conditions de son appropriation. Aucun produit du marché n'est à nommer.

b) Proposez la gouvernance de ce dispositif : quatre rôles et leurs responsabilités, et deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. La gestion des compétences n'est pas à traiter.

---

## DOSSIER 2 – ORGANISER, ANALYSER ET GOUVERNER LES DONNÉES DES PATIENTS, ET PILOTER LA TÉLÉSURVEILLANCE (13 points)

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

---

## DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DE L'HÔPITAL (13 points)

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
