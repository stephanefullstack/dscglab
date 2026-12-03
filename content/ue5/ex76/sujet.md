# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 76

**DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « PARCOURS 2032 » ET CONDUIRE SES PREMIERS PROJETS (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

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
