# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 78 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0, facteurs de succès ; § 1.1 et § 1.2, définition, démarche et livrables ; § 2, contrôle interne du SI ; § 3.1 et § 3.2, habilitations et traçabilité), F12 sécurité et résilience (§ 0 et § 1, CID et traçabilité, PSSI et acteurs ; § 2, référentiels ; § 4, continuité et ISO 22301 ; § 5, menaces et gestion d'incident), F13 intelligence artificielle (§ 1 à § 4, apprentissage automatique, usages en cybersécurité, risques, gouvernance ; § 5, AI Act en principe), F14 numérique responsable (§ 1, empreinte ; § 2, loi REEN et RGESN ; § 3, Green IT, IT for green et sobriété ; § 5, cloud et centres de données), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 4, protection dès la conception ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 59 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit du circuit informatisé du médicament | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 3 |
| 3.2 Les risques des équipements biomédicaux connectés et l'outil d'IA de détection | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.3 La politique de sécurité et la gouvernance des systèmes critiques | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3,5 |
| 3.4 La stratégie du système d'information responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information de l'hôpital** |  | **13** |

Répartition indicative : connaissances (audit du SI, typologie des risques et apprentissage automatique, politique de sécurité et résilience organisationnelle, Green IT, IT for green et sobriété : items 3.1 a-1, 3.2 b-1, 3.3 a-1 et 3.4 a-1, chacun en partie appliqué au cas) environ 2 points ; analyse des annexes et recommandations environ 11 points, soit environ 85 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – L'audit du circuit informatisé du médicament (3 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI ». Limites : aucune réglementation du médicament ni de la pharmacie, aucune expertise médicale ni appréciation des pratiques de soins ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité ; aucune note de synthèse ni fiche de constat à rédiger.

**Annexes mobilisées** : annexe 3.1 (demande du directeur, circuit et constats de la pharmacienne cheffe, erreurs déclarées, mission), annexe 3.5 (RGPD) et annexe 1.1 (trois sites, 620 lits et places dont 170 à Lisseval et 120 à Châtelvigne, deux dossiers patients, logiciel de la pharmacie commun, directoire, organigramme).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations) ; étapes de la mission (cadrage et lettre de mission, prise de connaissance, analyse des risques, programme de travail, tests, restitution, suivi), livrables et échéancier tenus de février à fin avril 2028, pour le directoire de mai | 0,5 |
| a-2 | Cartographie du processus en quatre à six étapes, de la prescription à l'enregistrement de l'administration, avec les acteurs, les applications et les deux interfaces, et le risque principal de chaque étape | 0,5 |
| a-3 | Évaluation des risques qui oriente les travaux, appuyée sur les chiffres de l'annexe (Lisseval et Châtelvigne, administration, prescriptions sur papier, interface sans alerte, comptes communs et droits non revus) | 0,5 |
| a-4 | Trois contrôles à tester, chacun rattaché à une étape, avec sa nature (préventif ou détectif, automatisé ou manuel) et la façon de le tester (sondage, rapprochement refait, observation) | 0,5 |
| b-1 | Trois facteurs de succès propres à la mission (mandat et accès, compétences complémentaires, adhésion des soignants et des pharmaciens) | 0,5 |
| b-2 | Trois points de vigilance propres à la mission (indépendance du cabinet, données de santé, périmètre et délai, nuit et trois sites) | 0,5 |

**Réponse attendue**

*3.1 a) – La démarche de la mission*

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (règles internes, bonnes pratiques, référentiel), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne**, demandé par le directeur et conduit par une auditrice qui lui est rattachée : il porte sur le système d'information qui soutient le circuit du médicament (applications, interfaces, accès, traçabilité), et non sur les pratiques médicales ni sur la réglementation du médicament.

**Étapes, livrables et échéancier** (a-1), en trois mois :

| Étape | Période | Contenu appliqué | Livrable |
|---|---|---|---|
| Cadrage | début février 2028 | objectifs (fiabilité du circuit informatisé, respect des règles internes, sécurité des accès, responsabilités), périmètre (trois sites, 38 unités de soins, deux dossiers patients, logiciel de la pharmacie, deux interfaces, droits d'accès, prescriptions sur papier), critères à faire valider faute de règles écrites, équipe, calendrier | lettre de mission signée par le directeur |
| Prise de connaissance | février | entretiens (pharmacie, cadres de santé, médecins, DSI), déclarations d'erreurs de 2027, visite d'unités dans les trois sites | cartographie du processus et des risques |
| Programme de travail | fin février | contrôles à tester, unités et périodes à sonder, de jour, de nuit et le week-end | programme de travail |
| Tests | mars à mi-avril | sondages, rapprochements, observations dans les unités | feuilles de constats |
| Restitution | fin avril | constats validés avec les audités, recommandations hiérarchisées | rapport et présentation au directoire de mai 2028 |
| Suivi | à partir de mai | responsables et échéances, audit de suivi fin 2028 | plan d'action |

**Cartographie du processus** (a-2) :

| Étape | Acteurs | Applications | Risque principal (annexe 3.1) |
|---|---|---|---|
| 1. Prescription | médecin, médecin remplaçant, interne ; infirmier qui recopie | dossier patient de Bramonde ; dossier patient de Lisseval et de Châtelvigne ; papier (environ 40 % à Lisseval et à Châtelvigne) | prescription sur papier mal lue ou mal recopiée (40 des 60 erreurs de prescription) ; prescription par un interne dont le droit n'a pas de fin, ou sous le compte d'un agent parti |
| 2. Transmission et relecture | pharmacien | deux interfaces vers le logiciel de la pharmacie | prescription non transmise (interface arrêtée deux jours en octobre 2027 sans alerte) ; prescriptions sur papier jamais relues |
| 3. Préparation et livraison | pharmacie centrale, navette | logiciel de la pharmacie | livraison incomplète ou erronée (20 erreurs) |
| 4. Administration au patient | infirmier | dossier patient sur l'ordinateur du chariot | médicament oublié, donné deux fois ou à une mauvaise heure (100 erreurs) |
| 5. Enregistrement de l'administration | infirmier | dossier patient, compte nominatif ou compte commun | enregistrement en fin de poste (une administration sur trois) : le dossier est faux pendant le poste, l'équipe suivante peut redonner un médicament ; compte commun dans 9 unités : on ne sait pas qui a administré |
| Transversal : gestion des accès | DSI, services | deux dossiers patients | environ 120 comptes d'agents partis encore actifs, aucune revue des droits depuis la fusion |

**Évaluation des risques qui oriente les travaux** (a-3) : l'auditrice classe les risques par probabilité et par gravité, en s'appuyant sur les faits de l'annexe, pour concentrer ses quinze jours d'appui extérieur sur ce qui compte :
- *Lisseval et Châtelvigne d'abord* : ces deux sites réunissent 290 des 620 lits et places, moins de la moitié, mais déclarent 110 des 180 erreurs, plus de la moitié ; c'est là que se cumulent les prescriptions sur papier non relues, l'interface qui s'est arrêtée, les comptes communs et les comptes d'agents partis.
- *L'administration et sa traçabilité* : 100 erreurs sur 180, plus de la moitié ; un enregistrement sur trois en fin de poste ; c'est l'étape la plus risquée et la moins tracée.
- *Les interfaces* : un arrêt de deux jours non détecté montre l'absence de contrôle des échanges entre applications.
- *Les accès* : comptes communs, comptes non fermés et droits sans fin rendent toute action non imputable.
La préparation à la pharmacie (20 erreurs, application commune, relecture des prescriptions informatisées) est un risque plus faible, revu plus légèrement.

**Trois contrôles internes à tester** (a-4) :

| Contrôle attendu | Étape | Nature | Comment le tester |
|---|---|---|---|
| Rapprochement quotidien, pour chaque interface, du nombre de prescriptions émises par le dossier patient et reçues par le logiciel de la pharmacie, avec une alerte à la DSI et à la pharmacie en cas d'écart ou d'arrêt | 2 | détectif, automatisé | demander la preuve du contrôle ; refaire le rapprochement sur un échantillon de jours, dont ceux d'octobre 2027, pour les deux interfaces |
| Revue des droits d'accès des deux dossiers patients chaque semestre par les chefs de service et les cadres de santé, et fermeture des comptes à chaque départ ; droits de prescrire des internes limités à leur stage | 1 et transversal | détectif (revue) et préventif (fermeture) ; manuels | rapprocher la liste des comptes actifs de la liste des agents présents tenue par la direction des ressources humaines ; sondage sur les départs de 2027 et sur les droits des internes |
| Enregistrement de chaque administration au moment du soin, sous un compte nominatif, sur le chariot | 4 et 5 | préventif, automatisé (identification de l'infirmier, heure enregistrée par le système) | observation dans des unités des trois sites, de jour et de nuit ; analyse, sur un échantillon de patients, de l'écart entre l'heure prévue et l'heure d'enregistrement ; recherche des comptes communs dans les journaux du dossier patient |

Aujourd'hui, ces contrôles n'existent pas ou ne sont pas formalisés : la mission en constate d'abord l'absence ou la faiblesse (conception), puis mesure l'étendue des écarts par les sondages (fonctionnement). Elle ne corrige pas elle-même les droits ni les interfaces.

*3.1 b) – Facteurs de succès et points de vigilance*

**Trois facteurs de succès** (b-1) :
1. **Un mandat fort et des accès garantis** : lettre de mission signée par le directeur et présentée au directoire, soutenue par le président de la CME et la directrice des soins, qui ouvre à l'équipe les trois sites, les unités de nuit, les applications et les journaux.
2. **Des compétences complémentaires** : l'auditrice apporte la méthode et la connaissance de l'établissement, le consultant l'audit des SI ; il faut y ajouter la connaissance du circuit (un pharmacien ou un cadre de santé d'un site non audité, comme personne-ressource), sans juger les pratiques médicales.
3. **L'adhésion des audités** : présenter la mission comme une démarche d'amélioration et non comme la recherche de coupables (crainte du Dr MORVEZAC), valider chaque constat avec les équipes, confier chaque recommandation à un responsable.

**Trois points de vigilance** (b-2) :
1. **L'indépendance du consultant** : CORVALDE Conseil a accompagné en 2025 le paramétrage de l'interface entre le dossier patient de Lisseval et de Châtelvigne et le logiciel de la pharmacie ; le consultant ne peut pas auditer ce travail. Il faut le déclarer dans la lettre de mission et confier l'examen de cette interface à l'auditrice, avec un autre appui si besoin.
2. **Les données de santé** : l'extraction complète et nominative des prescriptions et des administrations de 2027, analysée dans les locaux du cabinet, va au-delà du nécessaire. En principe (RGPD, annexe 3.5 ; secret médical en principe), l'analyse se fait dans l'établissement, sur les seuls champs utiles (unité, dates et heures, étape, compte utilisé), sans le nom des patients, avec des accès tracés ; le délégué à la protection des données est consulté.
3. **Un périmètre réaliste et représentatif** : une auditrice seule, quinze jours de consultant et trois mois pour trois sites ; il faut hiérarchiser (Lisseval et Châtelvigne, administration, interfaces, accès), aller voir les équipes de nuit et du week-end, qui portent une grande part des prescriptions sur papier, et ne pas dériver vers l'évaluation des pratiques de soins ou de la réglementation du médicament.

**Réponses tolérées**
- Démarche en cinq à sept étapes autrement nommées, si le périmètre, les livrables et l'échéancier y figurent et si l'échéance du directoire de mai est tenue.
- Cartographie en quatre étapes (administration et enregistrement réunis), ou sous forme de schéma ou de diagramme de flux.
- Autres contrôles justes : double vérification de la recopie d'une prescription sur papier et transmission à la pharmacie ; contrôle par la pharmacie des livraisons à Lisseval et à Châtelvigne ; alerte du dossier patient quand une administration prévue n'est pas enregistrée dans un délai donné.
- Autres facteurs ou points de vigilance justes : sponsor désigné au directoire ; suites données aux recommandations ; charge des unités pendant la mission ; risque de découvrir des faits graves à remonter aussitôt au directeur.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou échéancier oubliés (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers des normes d'exercice professionnel (`ET-34`).
- *Essais techniques de sécurité* proposés comme diligences — non attendus (`JUR-T12`).
- *Évaluation des pratiques médicales ou exposé de la réglementation du médicament* — non attendus.
- *Contrôles cités sans dire comment les tester*, ou contrôles sans lien avec les constats de l'annexe (`JUR-T08`).
- *Facteurs de succès génériques* (« bonne communication ») sans lien avec le cabinet, les données de santé et les équipes de nuit (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche d'audit du SI | définition, étapes, livrables, échéancier | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles préventifs et détectifs, contrôles d'interface, habilitations et revue des droits, traçabilité | F10 § 2, § 3.1 et § 3.2 | notion de cours |
| Facteurs de succès de l'audit | indépendance, compétences, accès aux données, adhésion, suites | F10 § 0 | notion de cours |
| RGPD | données de santé, minimisation | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.2 – Les risques des équipements biomédicaux connectés et l'outil d'IA de détection (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » ; `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : aucune réglementation des dispositifs médicaux, aucun paramétrage d'équipement, aucune analyse de sécurité technique détaillée ; AI Act en principe, sans classement du système ; aucune analyse d'impact chiffrée d'une panne.

**Annexes mobilisées** : annexe 3.2 (parc, incidents et alertes de 2027, projet d'outil d'IA, échelle d'évaluation), annexe 3.5 (RGPD, AI Act) et annexe 1.1 (environ 4 800 équipements biomédicaux, dont 900 reliés au réseau sans inventaire complet ; DSI de 24 agents).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux risques formulés comme des événements redoutés, rattachés chacun à sa catégorie de la typologie, appuyés sur des faits de l'annexe | 0,5 |
| a-2 | Deux autres risques, de deux autres catégories, les quatre catégories étant couvertes | 0,5 |
| a-3 | Évaluation avec l'échelle fournie (probabilité et gravité justifiées par un fait, criticité, hiérarchie des risques) | 0,5 |
| a-4 | Un traitement par risque (réduire, transférer, éviter, accepter), concret et proportionné, sans paramétrage | 0,5 |
| b-1 | Apport et limites de l'outil : apprentissage automatique et détection d'écarts, surveillance d'équipements qu'on ne peut pas mettre à jour, aide à l'inventaire ; faux positifs (1 200 alertes, une trentaine utiles), alertes non traitées la nuit, comportement « habituel » déjà risqué, outil qui ne remplace pas les mesures de base | 0,5 |
| b-2 | Dimension éthique (pas de blocage automatique d'un équipement de soins, décision humaine ; surveillance de l'activité des agents écartée ou strictement encadrée ; données de santé ; AI Act en principe) et conditions pour retenir l'outil | 0,5 |

**Réponse attendue**

*3.2 a) – Quatre risques, leur évaluation et leur traitement*

Un **risque du SI** est un événement redouté, dont la survenue est incertaine, qui affecterait les objectifs de l'établissement ; on le décrit par sa cause, l'événement et ses conséquences, puis on l'évalue par sa probabilité et sa gravité. La typologie du programme distingue les **cybermenaces** (actes malveillants), les **défaillances opérationnelles** (pannes, erreurs, fournisseurs), les **risques réglementaires** (manquement à une obligation, comme la protection des données) et les **risques métiers** (atteinte à l'activité elle-même, ici les soins) (F12 § 0 et § 5).

**Quatre risques** (a-1, a-2), **évalués avec l'échelle de l'annexe 3.2 D** (a-3) :

| Événement redouté | Catégorie | Faits de l'annexe | Probabilité | Gravité | Criticité |
|---|---|---|---|---|---|
| **Un logiciel malveillant, entré par l'accès à distance permanent d'un fabricant ou par un équipement sans mises à jour, bloque les moniteurs de plusieurs unités** | cybermenace | 150 équipements sans mises à jour, dont 120 moniteurs ; accès des fabricants ouverts en permanence et non tracés ; même réseau que les postes ; alerte de septembre 2027 | 3 : toutes les causes sont présentes dans l'établissement | 3 : surveillance des patients interrompue dans plusieurs unités | **9, prioritaire** |
| **Une intervention à distance non annoncée d'un fabricant ou une coupure du réseau rend inutilisable un équipement critique** | défaillance opérationnelle | scanner arrêté 36 heures en mars 2027, 25 patients des urgences transportés ; 60 pompes effacées en juin 2027 | 3 : survenu dans l'établissement en 2027 | 2 : examens ou soins retardés dans un service | **6, prioritaire** |
| **Une pompe reprogrammée à la main pendant une panne délivre une mauvaise dose à un patient** | risque métier (les soins) | reprogrammation de 60 pompes pendant deux jours, sans procédure écrite ; bibliothèque des médicaments chargée par le réseau | 2 : aucune erreur déclarée, une partie des causes seulement est présente (les infirmiers ont vérifié à deux) | 3 : erreur de traitement possible dans plusieurs unités | **6, prioritaire** |
| **Les mesures de patients conservées dans des moniteurs repris par un fabricant, ou consultées par un accès à distance non tracé, sont divulguées** | risque réglementaire (protection des données de santé) | 40 moniteurs repris en 2027 sans effacement ; accès des fabricants sans trace | 2 : aucune divulgation constatée, une partie des causes est présente ; la reprise de 2027 reste à éclaircir (une probabilité 3 est défendable) | 2 : données de quelques patients par appareil | **4, à traiter** |

Hiérarchie : la cybermenace sur les moniteurs passe en premier ; la défaillance après une intervention à distance et l'erreur de dose en fonctionnement manuel suivent ; le risque sur les données est à traiter dans l'année.

**Traitements** (a-4) :
- *Cybermenace* — **réduire** : un inventaire commun à l'ingénierie biomédicale et à la DSI des équipements reliés au réseau (type, version de logiciel, service, criticité) ; des accès des fabricants fermés par défaut, ouverts à la demande pour une intervention, nominatifs et tracés ; les équipements biomédicaux séparés des postes de travail sur le réseau (principe, sans paramétrage) ; un plan de remplacement des 150 équipements sans mises à jour, en commençant par les moniteurs ; la garantie de mises à jour pendant la durée d'usage comme critère de choix des futurs équipements. Le risque résiduel est surveillé (question b).
- *Défaillance opérationnelle* — **réduire** et **transférer en partie** : toute intervention à distance planifiée, annoncée et validée par l'ingénierie biomédicale et la DSI, hors des heures de forte activité, avec un retour en arrière prévu ; des engagements de délai et de prévenance demandés aux fabricants dans les contrats de maintenance, sans analyse juridique ; une solution d'examen de secours organisée à l'avance pour le scanner.
- *Risque métier* — **réduire** : une copie de la bibliothèque des médicaments rechargeable rapidement ; une procédure écrite de fonctionnement manuel des pompes, avec double vérification, intégrée aux procédures dégradées (question 3.3) et connue des équipes ; le risque résiduel, faible une fois la procédure en place, est **accepté** par la direction.
- *Risque réglementaire* — **traiter l'événement de 2027, puis réduire** : analyser aussitôt avec le délégué à la protection des données la reprise des 40 moniteurs (le fabricant a-t-il effacé les données ? peut-il l'attester ?), consigner l'événement dans le registre des violations et apprécier s'il faut le notifier à l'autorité de contrôle, en principe ; ensuite, effacement attesté des données de tout équipement qui sort de l'établissement (reprise, réparation, mise au rebut) ; accès à distance tracés ; délégué à la protection des données associé ; toute divulgation constatée est consignée dans le registre des violations et notifiée à l'autorité de contrôle si elle présente un risque pour les personnes (annexe 3.5).

*3.2 b) – L'outil d'IA de détection*

L'outil relève de l'**apprentissage automatique**, et non de l'IA générative : il construit à partir des échanges observés un modèle du comportement habituel de chaque équipement, puis attribue aux nouveaux échanges un degré d'anomalie (F13 § 1 et § 2).

**Apport** (b-1) :
- Il surveille des équipements qu'on ne peut ni mettre à jour ni équiper d'un logiciel de sécurité (150 équipements) : c'est une des rares protections possibles pour eux.
- Il détecte ce que personne ne voyait : deux connexions d'un fabricant un dimanche à 3 h, un moniteur qui envoie des données vers une adresse à l'étranger (à analyser aussitôt comme une possible violation de données).
- Il dresse la liste des équipements vus sur le réseau : une aide à l'inventaire qui manque aujourd'hui.

**Limites** (b-1) :
- *Trop d'alertes* : 1 200 en quatre semaines, soit environ 300 par semaine, pour une trentaine d'utiles ; une RSSI seule ne peut pas les traiter, et une alerte utile se perd dans le bruit.
- *Personne pour répondre* : aucune alerte n'est traitée la nuit ni le week-end ; une détection sans réponse ne protège pas.
- *Un « habituel » déjà risqué* : l'outil apprend un mois de comportement d'un parc où les accès des fabricants sont ouverts en permanence ; il peut tenir pour normal ce qui ne l'est pas.
- *Un complément, pas un remède* : il ne remplace ni l'inventaire, ni la fermeture des accès, ni le remplacement des équipements ; ses résultats sont difficiles à expliquer, et l'hôpital dépend de son prestataire.

**Dimension éthique** (b-2) :
- *Le blocage automatique* : bloquer automatiquement une pompe ou un moniteur en cours de soin peut mettre un patient en danger, plus que l'attaque elle-même ; toute mesure sur un équipement de soins doit rester une décision humaine, prise avec le service et l'ingénierie biomédicale.
- *La surveillance des agents* : analyser l'activité de chaque agent (heures de connexion, dossiers patients consultés) dépasse le but poursuivi, la sécurité des équipements, et installerait une surveillance générale des soignants ; cette option est à écarter, ou à limiter à des règles connues de tous, définies avec le délégué à la protection des données et appliquées sous contrôle humain.
- *Les données de santé* : l'outil observe des échanges qui contiennent des données de patients ; il ne doit traiter que ce qui est nécessaire à la détection, conserver ses traces une durée limitée et être protégé (RGPD en principe, annexe 3.5).
- *L'AI Act*, en principe : son approche par les risques fait dépendre les obligations du niveau de risque du système ; l'établissement qui utilise l'outil doit assurer un niveau suffisant de maîtrise de l'IA de son personnel, ici la RSSI et ceux qui traiteront les alertes. Aucun classement juridique de l'outil n'est attendu.

**Conditions pour le retenir** (b-2) : le retenir comme un complément, après les mesures de base (inventaire, accès des fabricants fermés par défaut) ; refaire l'apprentissage une fois ces accès maîtrisés ; organiser le traitement des alertes en permanence (astreinte de la DSI ou prestataire de surveillance) avant de l'étendre ; réduire les fausses alertes et mesurer le résultat lors d'un second essai, sur les trois sites ; exclure le blocage automatique des équipements de soins et l'analyse de l'activité des agents ; associer le délégué à la protection des données ; former les personnes qui l'utilisent.

**Réponses tolérées**
- Autres rattachements cohérents : perte de la bibliothèque des pompes en défaillance opérationnelle et dépendance aux fabricants (équipements arrêtés, support abandonné) en risque métier ; atteinte à la confiance des patients en risque métier.
- Autres évaluations justifiées par l'échelle : probabilité 3 pour l'erreur de dose (la panne de juin 2027 a réuni toutes les causes), criticité 9 ; gravité 3 pour l'arrêt du scanner (patients des urgences transportés), criticité 9 ; gravité 3 pour les données (40 moniteurs, nombreux patients), criticité 6 ; probabilité 3 pour les données (40 moniteurs repris en 2027 sans effacement : les données sont déjà sorties de l'établissement), criticité 6, ou 9 avec une gravité 3 ; probabilité 2 pour la cybermenace si le candidat retient que l'attaque n'est survenue qu'ailleurs, criticité 6.
- Refus argumenté de l'outil à ce stade (moyens insuffisants pour traiter les alertes), si l'apport est reconnu et les conditions d'une adoption ultérieure indiquées.
- Mention d'un centre de supervision de la sécurité ou d'une surveillance des événements de sécurité, cités en principe.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas d'inventaire ») et non comme un événement redouté ; *évaluation qui ne suit pas l'échelle fournie* (`JUR-T08`).
- *Typologie non appliquée* : quatre cybermenaces, ou catégories citées sans faits de l'annexe (`JUR-T01`).
- *Traitements techniques détaillés* (paramétrage d'équipements de réseau, outils nommés) — non attendus (`JUR-T12`).
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`) ; *opportunités sans risques* ou *éthique ignorée* (`ET-19`).
- *Réglementation des dispositifs médicaux exposée*, ou *classement de l'outil au regard de l'AI Act* — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie et traitement des risques | événement redouté, probabilité et gravité, réduire, transférer, éviter, accepter | F12 § 0 et § 5 | notion de cours |
| IA de détection | apprentissage automatique, détection d'anomalies, faux positifs, biais, explicabilité, gouvernance | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA du personnel | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | en vigueur ; application générale depuis le 02/08/2026 |
| RGPD | données de santé, minimisation, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – La politique de sécurité et la gouvernance des systèmes critiques (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucun plan de continuité détaillé ni durée maximale d'interruption chiffrée ; aucune architecture de confiance, aucune gestion détaillée des identités ; aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme ; aucun droit de la fonction publique ni du travail ; aucune réglementation de la gestion des crises sanitaires.

**Annexes mobilisées** : annexe 3.3 (exercice des 23 et 24 novembre 2027, note de la RSSI), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (trois sites, directoire, CME, équipe de direction, DSI de 24 agents avec un correspondant à Lisseval et un à Châtelvigne, organigramme).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle) et résilience organisationnelle définie, appliquées à l'hôpital (disponibilité et intégrité des données de soins au premier plan) | 0,5 |
| a-2 | Axe des procédures dégradées : communes aux trois sites, par système critique, disponibles et connues des équipes de nuit, avec les règles de décision et de retour à la normale ; justifié par l'exercice | 0,5 |
| a-3 | Axe des exercices : programme régulier par site et par système, de nuit et le week-end, retour d'expérience et mise à jour, sensibilisation des équipes ; justifié par l'exercice | 0,5 |
| a-4 | Axe de la gouvernance des systèmes critiques (liste, responsable de chaque système, astreintes, engagements des prestataires) et quatrième axe (socle unique approuvé par le directoire ou accès et prestataires), chacun justifié | 0,5 |
| b-1 | Tableau : trois acteurs avec des rôles et des responsabilités précis et appliqués | 0,5 |
| b-2 | Tableau : trois autres acteurs, dont les acteurs métiers (soins, pharmacie, biomédical) ou les prestataires | 0,5 |
| b-3 | Rattachement de la RSSI hors de la DSI, avec un accès direct au directoire, justifié (indépendance, transversalité des systèmes critiques) ; moyens | 0,5 |

**Réponse attendue**

*3.3 a) – Quatre axes de la politique de sécurité du système d'information*

La **politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité (confidentialité, intégrité, disponibilité et traçabilité), son périmètre, ses principes, l'organisation et les rôles, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). La **résilience organisationnelle** est la capacité de l'établissement, et pas seulement de son informatique, à continuer ses activités essentielles pendant une crise, en mode dégradé, puis à revenir à la normale : elle repose sur des procédures, des personnes formées, des décisions claires et des exercices (F12 § 4 ; ISO 22301:2019 en principe, annexe 3.5). Pour un hôpital, la **disponibilité** et l'**intégrité** des informations de soins passent au premier plan, car elles conditionnent la sécurité des patients, avec la **confidentialité** des données de santé et la **traçabilité** des actes.

**Quatre axes** (a-2 à a-4) :

1. **Un socle commun, approuvé par le directoire, fondé sur les risques** : une seule politique pour les trois sites, qui remplace la charte de Bramonde de 2018 et l'absence de règles à Lisseval et à Châtelvigne ; elle couvre les applications, les équipements biomédicaux reliés au réseau et les prestataires ; ses règles de base (accès nominatifs, accès des prestataires ouverts à la demande et tracés, équipements suivis) découlent des risques évalués ; elle est revue chaque année à partir des incidents et des exercices. *Constat* : « aucune politique de sécurité du système d'information n'a été écrite depuis la fusion ».
2. **Des procédures dégradées pour chaque système critique** : des procédures communes aux trois sites, écrites avec les soignants, les médecins, la pharmacie et l'ingénierie biomédicale (prescription, administration, demandes d'examens, délivrance des médicaments, surveillance des patients sans moniteurs reliés) ; des formulaires présents dans chaque unité, vérifiés chaque année ; une règle de décision (qui déclenche le mode dégradé, qui y met fin) et une procédure de retour à la normale (ressaisie, contrôle de ce qui a été ressaisi). *Constats* : 12 soignants de nuit sur 40 savaient où se trouvait le classeur de Bramonde ; procédure de Lisseval de 2016 qui renvoie à un logiciel disparu ; aucun formulaire à Châtelvigne ; personne ne savait qui décide ; feuilles perdues et huit heures de soins ressaisies.
3. **Des exercices réguliers et une sensibilisation des équipes** : un programme d'exercices, au moins un par site et par an, alterné entre les systèmes critiques (dossiers patients, pharmacie, réseau, équipements biomédicaux), souvent la nuit ou le week-end, avec des observateurs et un retour d'expérience qui met à jour les procédures ; une formation aux procédures dégradées à l'arrivée des soignants, des intérimaires et des cadres de garde. *Constats* : un seul exercice depuis la fusion ; équipes de nuit qui ignorent les procédures.
4. **Une gouvernance des systèmes critiques** : une liste des systèmes critiques approuvée par le directoire (à partir de celle de la RSSI) ; pour chacun, un responsable métier et un responsable technique désignés ; une astreinte de la DSI fiable, joignable par un numéro tenu à jour dans les trois sites et capable d'intervenir sur les deux dossiers patients (plus un seul agent qui sait le faire) ; une joignabilité de l'ingénierie biomédicale ; des engagements d'intervention la nuit demandés aux éditeurs et aux fabricants des systèmes critiques ; un comité de sécurité des systèmes critiques qui suit les risques, les incidents et les exercices. *Constats* : aucune liste ; astreinte jointe après une heure quarante, numéro périmé à Lisseval et à Châtelvigne ; ingénieur biomédical sans astreinte ; éditeurs sans intervention la nuit ; responsabilités dispersées entre directions.

*3.3 b) – Rôles et responsabilités dans la gouvernance des systèmes critiques*

| Acteur | Rôle | Responsabilités appliquées aux systèmes critiques |
|---|---|---|
| **Directeur et directoire** (b-1) | approuvent et arbitrent | approuvent la politique de sécurité et la liste des systèmes critiques ; fixent le niveau de risque accepté et donnent les moyens ; reçoivent chaque année le bilan des risques, des incidents et des exercices ; le directeur, ou l'administrateur de garde la nuit, dirige la cellule de crise |
| **Directeur (directrice) adjoint(e) chargé(e) du numérique et des parcours des patients** (vous) (b-1) | porte la politique | pilote sa mise en œuvre, préside le comité de sécurité des systèmes critiques, rend compte au directoire, coordonne les directions concernées |
| **RSSI** (b-1) | définit et contrôle | rédige et fait vivre la politique, tient la liste des systèmes critiques et la cartographie de leurs risques, organise les exercices et leurs retours d'expérience, suit les incidents, conseille les responsables ; elle n'exploite pas les systèmes |
| **Responsable de la DSI et ses équipes** (b-2) | mettent en œuvre et exploitent | astreinte fiable sur les trois sites et sur les deux dossiers patients, sauvegardes et reprise, accès des prestataires ouverts à la demande et tracés, relation technique avec les éditeurs ; deux agents au moins formés à chaque système critique |
| **Responsables métiers : président de la CME et chefs de service, directrice des soins et cadres de santé** (b-2) | propriétaires des usages | valident les procédures dégradées de soins, décident avec l'administrateur de garde du passage en mode dégradé dans les unités, forment les équipes de jour et de nuit, revoient les droits d'accès de leur service |
| **Pharmacienne cheffe** (b-2) | propriétaire du circuit du médicament et du logiciel de la pharmacie | procédure dégradée du circuit du médicament (dont l'accès aux traitements en cours de Lisseval et de Châtelvigne), participation aux exercices, garde formée |
| **Direction des travaux et de l'ingénierie biomédicale, ingénieur biomédical** (b-2) | propriétaire des équipements biomédicaux | inventaire commun avec la DSI, comportement des équipements en mode dégradé, accès des fabricants, joignabilité en dehors des heures ouvrables |
| **Délégué à la protection des données** | conseille et contrôle sur les données personnelles | associé aux exercices et aux incidents ; tenue du registre des violations, préparation de la notification à l'autorité de contrôle |
| **Direction des achats et de la logistique, prestataires (éditeurs, fabricants)** | engagements des fournisseurs | la direction des achats inscrit les exigences de sécurité et d'intervention dans les contrats ; les prestataires interviennent selon leurs engagements, annoncent leurs interventions et signalent leurs incidents |
| **Agents utilisateurs** | appliquent | connaissent les procédures dégradées de leur unité, utilisent des comptes nominatifs, signalent les incidents |

**Le rattachement de la RSSI** (b-3) : la RSSI est aujourd'hui rattachée à la responsable de la DSI, qui exploite les systèmes qu'elle doit contrôler, et elle n'a jamais présenté la sécurité au directoire. Il est proposé de la rattacher **hors de la DSI**, au directeur de l'établissement, avec une présentation annuelle au directoire et une place de secrétaire du comité de sécurité : les systèmes critiques relèvent de plusieurs directions (numérique, ingénierie biomédicale, soins, pharmacie, achats), et seule une RSSI indépendante de l'exploitation et placée haut peut les faire travailler ensemble et signaler un risque sans conflit d'intérêts (F12 § 1). Elle reçoit des moyens à la mesure de trois sites : un correspondant sécurité par site (les correspondants de la DSI de Lisseval et de Châtelvigne, formés), et l'appui d'un prestataire pour la surveillance.

**Réponses tolérées**
- Rattachement de la RSSI au directeur (à la directrice) adjoint(e) chargé(e) du numérique, à côté de la responsable de la DSI et non sous son autorité, avec un accès direct au directoire : accepté si l'indépendance vis-à-vis de l'exploitation est justifiée.
- Autres axes justes : sécurité des prestataires et des accès à distance ; sensibilisation présentée comme un axe distinct ; continuité d'activité organisée en principe selon ISO 22301:2019, sans durées chiffrées ; référence à ISO/IEC 27001:2022 pour structurer la politique, sans démarche de reconnaissance formelle.
- Tableau qui regroupe autrement les acteurs (direction des soins et cadres de santé distincts de la CME ; correspondants de site présentés comme un acteur), si six acteurs au moins ont des responsabilités précises.

**Erreurs fréquentes**
- *PSSI confondue avec la charte informatique* (`ET-27`) ; *RSSI présentée comme une technicienne subordonnée au DSI* (`ET-15`).
- *Sécurité réduite à la technique*, sans les procédures, les personnes et les décisions (`JUR-S08`, `JUR-T11`).
- *Plan de continuité détaillé avec des durées chiffrées* — non demandé (`JUR-T07`) ; *PCA et PRA confondus* s'ils sont cités (`ET-02`).
- *Rôles génériques* (« la direction est responsable ») sans lien avec les constats de l'exercice (`JUR-T01`).
- *Démarche de reconnaissance formelle d'une norme décrite*, *droit de la fonction publique* ou *réglementation des crises sanitaires* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| PSSI, CID et traçabilité, acteurs | contenu de la politique, rôles de la direction, du RSSI, du DPO, de la DSI | F12 § 1 | notion de cours |
| Résilience et continuité | mode dégradé, retour à la normale, exercices | F12 § 4 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | délégué à la protection des données, violation de données | `rgpd` ; F15 § 1 et § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – La stratégie du système d'information responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué à l'établissement ; aucun chiffrage ; aucune règle propre à l'hébergement des données de santé ; ni instance de gouvernance RSE ni indicateurs d'impact à proposer.

**Annexes mobilisées** : annexe 3.4 (note du directeur des travaux et de l'ingénierie biomédicale, demande de la commission de développement durable), annexe 3.5 (RGESN, loi REEN) et annexe 1.1 (quatrième objectif de « Parcours 2032 », 2 300 postes de travail et terminaux, deux salles informatiques, portail des patients, DOMIVEILLE, 400 patients suivis et objectif de 1 500).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT, IT for green et sobriété numérique distingués et appliqués au cas ; sobriété qui questionne le besoin et ne se réduit pas à éteindre les écrans | 0,5 |
| a-2 | Ambition et principes de la stratégie, reliés à « Parcours 2032 » et à la gouvernance du SI ; réponse à la crainte des soignants (le juste besoin, les soins d'abord) | 0,5 |
| a-3 | Étapes datées jusqu'en 2032 (diagnostic et premières mesures en 2028, achats et écoconception, décision sur l'hébergement, généralisation et bilan), loi REEN en principe | 0,5 |
| b-1 | Deux bonnes pratiques justifiées par l'annexe (écoconception du portail avec le RGESN ; durée de vie, réparation et réemploi des équipements) | 0,5 |
| b-2 | Deux autres bonnes pratiques justifiées par l'annexe (mutualisation des impressions ; récupération et reconditionnement des objets connectés avec DOMIVEILLE) | 0,5 |
| c-1 | Apport et limites de l'hébergement externe au regard de l'empreinte (PUE annoncé de 1,3 contre 2,0, électricité, chaleur ; chiffres annoncés et non mesurés, empreinte déplacée, liaisons réseau, volume des données) | 0,5 |
| c-2 | Comparaison avec la modernisation des salles et recommandation conditionnée, qui commence par la sobriété des données (durées de conservation, archivage distinct du stockage) | 0,5 |

**Réponse attendue**

*3.4 a) – La stratégie du système d'information responsable*

Le **Green IT** réduit l'empreinte environnementale du système d'information lui-même (équipements, salles informatiques, logiciels, usages) ; l'**IT for green** met le numérique au service de la réduction de l'empreinte de toute l'organisation ; la **sobriété numérique** questionne d'abord le besoin, avant de chercher l'efficacité : renoncer à ce qui n'est pas utile, dimensionner au juste besoin, faire durer (F14 § 3) (a-1). À Bramonde, le Green IT, c'est allonger la vie des 2 300 postes et terminaux ou alléger le portail ; l'IT for green, c'est par exemple remplacer les dossiers imprimés pour passer d'un site à l'autre par des échanges numériques, et éviter des transports ; la sobriété, c'est se demander si 1 100 imprimantes, des pages de 8 Mo ou une durée de conservation illimitée des fichiers sont nécessaires. La commission a raison : éteindre les écrans est utile, mais ne suffit pas, car l'empreinte des équipements tient surtout à leur fabrication.

**L'ambition** (a-2) : un numérique au service des soins, plus sobre et plus durable, qui contribue au quatrième objectif de « Parcours 2032 » sans réduire la qualité ni la sécurité des soins. La stratégie est intégrée à la gouvernance du SI et aux projets (portail, système d'information unique, télésurveillance), et non ajoutée à côté.

**Les principes** (a-2) :
1. *Le juste besoin, les soins d'abord* : la sobriété porte sur ce qui est inutile (postes des bureaux allumés la nuit, imprimantes individuelles, renouvellement par lots, données jamais relues, pages trop lourdes) ; les postes des unités de soins restent disponibles jour et nuit et sont réparés ou remplacés dès que les soins l'exigent. C'est la réponse à la crainte des soignants : la sobriété ne leur retire rien d'utile, elle libère des moyens.
2. *Faire durer avant d'acheter* : la fabrication pesant le plus dans l'empreinte des équipements, l'allongement de leur durée de vie est le premier levier.
3. *Concevoir sobre* : tout nouveau service numérique (portail étendu, applications) respecte les critères d'écoconception du RGESN.
4. *Mesurer et associer* : partir d'un état des lieux mesuré (parc, consommation des salles, volume des données) et rendre compte chaque année à la commission de développement durable, qui est associée aux choix.
5. *Acheter responsable* : critères de durée de vie, de réparabilité et de reprise dans le choix des équipements, et exigences environnementales demandées aux prestataires (hébergeur, DOMIVEILLE).

**Les étapes jusqu'en 2032** (a-3) :
- *2028* : état des lieux (inventaire du parc, état des 900 postes et écrans stockés, consommation des salles, volume et âge des données) ; premières mesures (extinction des postes des bureaux et des consultations la nuit et le week-end, impression partagée dans un premier bâtiment) ; présentation de la stratégie à la commission avant l'été.
- *2029* : nouvelle règle de renouvellement selon l'état, critères d'achat, filière de réemploi et de reconditionnement ; écoconception du portail avant son extension aux trois sites ; récupération des objets connectés avec DOMIVEILLE.
- *2030* : décision sur l'hébergement et sur les deux salles, dont la climatisation est à remplacer ; durées de conservation des fichiers appliquées.
- *2031-2032* : généralisation dans les trois sites, bilan présenté à la commission et au directoire, ajustement des engagements.
La loi REEN, en principe, va dans le même sens : sensibilisation au numérique responsable, limitation du renouvellement des terminaux, écoconception des services numériques et centres de données moins énergivores (annexe 3.5).

*3.4 b) – Quatre bonnes pratiques Green IT*

1. **Écoconcevoir le portail des patients** (b-1) : la page de prise de rendez-vous pèse environ 8 Mo et charge plus de 150 éléments ; elle s'affiche mal sur les téléphones de plus de cinq ans, et seuls 10 % des rendez-vous de Bramonde sont pris en ligne. Il faut l'alléger (vidéo et carte supprimées, images réduites, parcours de rendez-vous court) et la rendre utilisable sur des téléphones anciens, comme le prévoit le RGESN, avant de l'étendre aux trois sites. Le gain est double : moins de données transférées et un portail utilisable par des patients âgés ou modestement équipés.
2. **Allonger la durée de vie des équipements** (b-1) : renouveler les 2 300 postes et terminaux selon leur état et non tous les quatre ans par lots ; viser six ans quand c'est possible, ce qui réduirait d'environ un tiers les achats annuels (environ 575 aujourd'hui) ; réparer ; réemployer ou faire reconditionner par une filière tracée les 900 postes et écrans stockés à Lisseval, au lieu de les laisser sans décision ; choisir les nouveaux équipements aussi sur leur durée de vie, leur réparabilité et leur reprise.
3. **Mutualiser les impressions** (b-2) : remplacer une grande partie des 1 100 imprimantes, dont neuf sur dix sont individuelles, par des appareils partagés par étage ou par unité, avec impression déclenchée par l'agent à l'appareil, ce qui protège aussi la confidentialité des documents des patients ; réduire les 20 millions de pages par an en supprimant les dossiers imprimés pour passer d'un site à l'autre.
4. **Faire vivre plus longtemps les objets connectés de la télésurveillance** (b-2) : aujourd'hui, chaque patient reçoit une balance, un tensiomètre et un boîtier neufs, que les familles jettent le plus souvent ; une vingtaine de lots seulement ont été rapportés en 2027, puis jetés. Avec DOMIVEILLE, organiser la récupération à la fin du suivi (retour simple pour la famille, collecte lors d'une visite), le contrôle, le nettoyage et la réattribution des objets en état, et le recyclage par une filière des autres ; en faire une exigence demandée à DOMIVEILLE. L'enjeu grandit : « Parcours 2032 » prévoit 1 500 patients suivis.

*3.4 c) – L'hébergement externe chez NIVÉLIA Data*

**Apport au regard de l'empreinte** (c-1) : un centre de données récent et mutualisé est plus efficace : un PUE annoncé de 1,3 contre environ 2,0 pour les salles de l'hôpital, soit, pour chaque kilowattheure consommé par les serveurs, environ 0,3 kWh de plus pour le refroidissement et l'alimentation au lieu d'environ 1 ; une électricité annoncée d'origine renouvelable ; la chaleur récupérée ; l'hôpital n'aurait pas à remplacer la climatisation de deux salles.

**Limites** (c-1) :
- *Des chiffres annoncés, non mesurés* : NIVÉLIA Data ne publie ni la consommation réelle ni les émissions de chaque client ; l'hôpital ne pourrait pas vérifier le gain.
- *Une empreinte déplacée, non supprimée* : les serveurs et leur fabrication restent dans l'empreinte de l'hôpital, comptée chez l'hébergeur ; le PUE ne mesure ni la fabrication ni l'origine de l'électricité.
- *Le réseau* : tous les échanges passeraient par des liaisons vers un centre situé à 120 km ; il faudrait des liaisons doublées vers chaque site, qui ont aussi une empreinte ; et les six coupures de 2027 à Lisseval et à Châtelvigne y arrêteraient l'accès aux dossiers patients, ce qui pèse plus lourd, pour un hôpital, que le gain d'énergie.
- *Le volume des données* : environ 600 To, qui doublent tous les cinq ans ; les déplacer ne réduit pas ce volume, et une capacité qui paraît illimitée peut l'accroître encore (effet rebond).

**Comparaison et recommandation** (c-2) : moderniser les deux salles garde la maîtrise et le fonctionnement local en cas de coupure des liaisons, mais oblige à remplacer deux climatisations et laisse deux petites salles moins efficaces qu'un grand centre. Dans les deux cas, il faut commencer par la **sobriété des données** : appliquer des durées de conservation aux fichiers bureautiques et aux copies (40 % des fichiers n'ont pas été ouverts depuis trois ans), supprimer les doublons, et **archiver**, c'est-à-dire conserver à part, sur un support moins coûteux en énergie, les données rarement consultées, comme les images anciennes, selon des règles fixées avec les responsables médicaux ; l'archivage n'est pas le stockage courant. Ensuite, l'hébergement externe est à retenir **sous conditions** : mesures réelles de consommation et d'émissions publiées pour l'hôpital, liaisons doublées vers les trois sites, maintien d'un fonctionnement local de secours pour les systèmes critiques, possibilité de reprendre ses données. Si ces conditions ne sont pas réunies d'ici 2030, la modernisation des salles, sur un volume de données réduit, reste préférable. La protection des données de santé chez un hébergeur relève d'autres règles, qui ne sont pas à traiter ici.

**Réponses tolérées**
- Autres bonnes pratiques justes, si les quatre thèmes demandés sont couverts : achats responsables présentés avec la durée de vie ; extinction des postes des bureaux la nuit présentée avec la mutualisation, si le candidat la distingue de la sobriété.
- Durée de vie cible de cinq ans, ou renouvellement seulement selon l'état, si l'effet sur les achats est expliqué.
- Recommandation inverse (modernisation des salles d'abord, ou hébergement externe dès 2030), si elle est argumentée sur l'empreinte, les liaisons réseau et la sobriété des données.
- Mention de l'EcoIndex comme moyen d'apprécier l'allègement des pages du portail, sans indicateur détaillé.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou *Green IT, IT for green et sobriété confondus* (`ET-12`).
- *Empreinte du SI réduite à l'électricité*, sans la fabrication et la durée de vie des équipements ; *PUE présenté comme la mesure de l'empreinte totale* (`ET-38`).
- *Hébergement externe présenté comme sans empreinte* (« le cloud est vert »), sans les liaisons ni le volume des données ; *stockage et archivage confondus*.
- *Chiffres de l'empreinte du numérique cités sans source datée*, ou *calcul d'empreinte* — non attendus.
- *Durabilité traitée comme un ajout marginal*, hors des projets et de la gouvernance du SI (`JUR-T11`).
- *Règles propres à l'hébergement des données de santé exposées* — hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, IT for green, sobriété | distinction et application, actions par domaine | F14 § 3 | notion de cours |
| Empreinte du numérique | fabrication des équipements, centres de données, effet rebond | F14 § 1 | notion de cours |
| Cloud et centres de données | mutualisation, PUE, empreinte déplacée, transparence | F14 § 4 et § 5 | notion de cours |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Loi REEN | sensibilisation, limitation du renouvellement des terminaux, écoconception, centres de données | `loi_reen` ; F14 § 2 | en vigueur |
