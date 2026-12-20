# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 108 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, définition, types et démarche de l'audit du SI, livrables ; § 2, contrôle interne du SI, contrôles généraux et applicatifs ; § 7, pièges), F12 sécurité et résilience (§ 0, typologie des risques ; § 2, référentiels : norme, méthode, cadre ; § 3, architecture de confiance, Zero Trust, gestion des identités et des accès, authentification à plusieurs facteurs, micro-segmentation ; § 5, menaces), F14 numérique responsable (§ 1, empreinte et cycle de vie ; § 3, sobriété et actions ; § 4, indicateurs, scopes, durée de vie, EcoIndex ; § 5, informatique en nuage et centres de données), F15 RGPD opérationnel (§ 2, registre des traitements ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 63 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La mission de contrôle interne avant l'audit de la région | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 3 |
| 3.2 Les incidents de 2027 et la typologie des risques du système d'information | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 2 |
| 3.3 Règlement, norme et méthode au service du traitement des risques | `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 1,5 |
| 3.4 La gestion des identités et des accès | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 2 |
| 3.5 L'architecture de confiance des autocars connectés et des dépôts | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 1,5 |
| 3.6 La mesure de l'empreinte du numérique | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 2,5 |
| 3.7 La trajectoire de réduction de l'empreinte du numérique | `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 1,5 |
| **Dossier 3 – Contrôler, sécuriser et rendre plus sobre le système d'information** |  | **14** |

Répartition indicative : connaissances (contrôle interne du SI et audit externe, typologie des risques, nature des référentiels, gestion des identités et des accès, architecture de confiance et modèle Zero Trust, démarche de mesure, sobriété : items 3.1 a-1, 3.2 a-1, 3.3 a-3, 3.4 a-1, 3.5 a-1, 3.6 a-2 et 3.7 a-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes.

---

### 3.1 – La mission de contrôle interne avant l'audit de la région (3 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ». Limites : aucun constat à rédiger ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; aucun essai technique de sécurité ; RGPD en principe, sans analyse juridique ; aucune réglementation des transports.

**Annexes mobilisées** : annexe 3.1 (courrier de la région, note de la gérante, SI du transport scolaire, constats connus, moyens et contraintes de calendrier), annexe 3.2 (incidents n° 2, 5 et 6 et registre de la DSI), annexe 3.5 (RGPD, ISO/IEC 27001:2022) et annexe 1.1 (160 circuits, 9 000 élèves chaque jour d'école, SAE et logiciel d'exploitation, conventions jusqu'en 2031).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Contrôle interne du SI et mission de contrôle interne définis, distingués de l'audit externe mandaté par la région ; la limite d'indépendance de la DSI, relevée et compensée (gérante mandante, déléguée à la protection des données et responsable du transport scolaire associées, constats fondés sur des preuves), est valorisée | 0,5 |
| a-2 | Objectifs déclinés selon la performance, la conformité et la gouvernance, chacun appuyé sur un fait de l'annexe 3.1 ou 3.2, et périmètre précisé (applications, données, acteurs, période, exclusions, grille de contrôle) | 0,5 |
| a-3 | Deux travaux de contrôle précis, appliqués au cas, avec les preuves à réunir | 0,5 |
| a-4 | Troisième travail de contrôle avec ses preuves, et exigences de qualité des preuves (datées, sourcées, conservées, vérifiables par un tiers) | 0,5 |
| a-5 | Calendrier tenable entre le 18 avril et le 30 juin 2028 (dix jours par personne, indisponibilité du service du transport scolaire à partir de la mi-juillet) et restitution au comité de direction du 6 juillet 2028 (rapport, plan d'action, dossier de preuves) | 0,5 |
| a-6 | Apport de la mission pour l'audit de la région : corrections avant la rentrée 2028, dossier documentaire demandé par la région, responsabilités et interlocuteurs, transparence sur les faiblesses et le plan d'action ; limite (le cabinet garde son jugement) | 0,5 |

**Réponse attendue**

Le **contrôle interne du système d'information** est l'ensemble des règles, des procédures et des contrôles (gestion des accès, gestion des changements, exploitation, contrôles des données à la saisie et dans les échanges) qui donnent à la direction une confiance suffisante dans le fait que le SI fournit des informations fiables, protège les données, reste disponible et respecte les obligations de l'entreprise (F10 § 2). Une **mission de contrôle interne** vérifie, au regard d'une grille fixée à l'avance, que ces contrôles existent (conception) et qu'ils sont appliqués (fonctionnement), à partir de preuves, et débouche sur un plan d'action. Elle se distingue de l'**audit annoncé par la région** : celui-ci est un audit externe, mandaté par un tiers en application de la convention, conduit par un cabinet indépendant de l'entreprise, dont le rapport est remis à la région ; la mission interne est commandée par la gérante, conduite par l'entreprise et ses conclusions lui sont destinées (F10 § 1.1). Sa limite est l'indépendance : la DSI contrôle un SI dont elle est responsable. Pour garder une posture critique, la gérante signe la lettre de mission et reçoit directement les conclusions ; la déléguée à la protection des données, Mme TALMORIN, et la responsable du transport scolaire, Mme ESCOUBRAC, sont membres de l'équipe ; chaque constat repose sur une preuve et non sur une déclaration (a-1).

**Objectifs** (a-2), alignés sur les quatre thèmes annoncés par la région :

| Axe | Question posée par la mission | Faits des annexes qui la justifient |
|---|---|---|
| Performance | Les listes d'élèves par circuit et les horaires de passage sont-ils exacts et à jour, et l'information en temps réel est-elle disponible ? | affectations tenues dans un tableur sans trace des modifications ; horaires recopiés à la main du logiciel d'exploitation dans le SAE ; disponibilité du SAE et du logiciel d'exploitation non mesurée ; boîtiers du dépôt D muets deux jours (n° 2) ; panne du matin de la rentrée, 12 circuits et environ 700 élèves en retard (n° 5) |
| Conformité | Les données des élèves et de leurs familles sont-elles protégées selon les principes du RGPD (annexe 3.5) et selon la convention ? | tableur ouvert à une quarantaine de personnes ; fichiers des rentrées 2019 à 2027 conservés sans durée fixée ; fichier de 48 élèves envoyé à une mauvaise adresse, sans suite (n° 6) ; traitement absent du registre ; région jamais informée, alors que la convention le prévoit |
| Gouvernance | Les responsabilités sont-elles définies, y compris celles des éditeurs, et les incidents sont-ils pilotés ? | aucune procédure écrite ; rôles du service du transport scolaire, du poste de commandement, de la DSI et des éditeurs non écrits ; mises à jour des éditeurs non annoncées (n° 2) ; registre des incidents classé selon la seule interruption du service |

**Périmètre** (a-2) : le SI du transport scolaire tel qu'il fonctionne aujourd'hui : réception des fichiers de la région, tableur des affectations et dossier partagé, listes par circuit, horaires dans le logiciel d'exploitation et dans le SAE, position des autocars et information en temps réel, données de validation reçues de la région, messageries où circulent les fichiers ; les comptes et les droits sur ces outils ; les acteurs (service du transport scolaire, poste de commandement, dépôts, DSI, ESN, éditeurs). Période examinée : l'année scolaire 2027-2028, rentrée de septembre 2027 comprise. **Hors périmètre** : les lignes régulières, le tourisme et le transport à la demande, sauf pour les outils partagés ; la paie et le PGI ; les systèmes propres à la région (portail d'inscription, billettique) ; le choix du futur SAE ; toute refonte du processus, la mission contrôlant l'existant ; les comptes et l'audit légal ; tout essai d'attaque. **Grille de contrôle** : les quatre thèmes et les documents demandés par la région, les principes du RGPD (annexe 3.5) et, comme liste de mesures de référence, l'annexe A d'ISO/IEC 27001:2022 (contrôle d'accès, relations avec les fournisseurs, gestion des changements, gestion des incidents), utilisée comme grille et non comme démarche de certification.

**Trois travaux de contrôle** (a-3 pour les deux premiers, a-4 pour le troisième) :

| Travail | Ce qui est contrôlé et comment | Preuves à réunir |
|---|---|---|
| 1. Fiabilité des listes d'élèves et des horaires | sur un échantillon de circuits (par exemple une dizaine des 160, dont des circuits en retard à la rentrée 2027), rapprochement des élèves du tableur avec le dernier fichier de la région et avec les données de validation du mois ; rapprochement des horaires de passage du logiciel d'exploitation et du SAE ; recherche de la trace des modifications | extraits datés du fichier de la région, du tableur, des validations et des horaires des deux logiciels ; tableau des écarts relevés ; constat de l'absence d'historique des modifications |
| 2. Accès aux données des élèves et conservation | liste des personnes et des comptes qui accèdent au tableur, au dossier partagé et aux circuits dans le logiciel d'exploitation, rapprochée de la liste du personnel à jour (départs, intérimaires) ; inventaire des fichiers d'élèves conservés, par rentrée ; examen du traitement de l'incident n° 6 ; vérification de l'inscription du transport scolaire au registre des traitements | exports des droits et des comptes, liste du personnel à la même date, inventaire des fichiers, registre des traitements tenu par Mme TALMORIN, fiche et courriels de l'incident n° 6, trace de l'information de la région (absente) |
| 3. Disponibilité de l'information en temps réel et encadrement des éditeurs | reconstitution des incidents n° 2 et n° 5 (durée, cause, information du poste de commandement, de la région et des familles) ; demande aux éditeurs du SAE et du logiciel d'exploitation de leurs relevés de disponibilité de 2027 ; examen de leurs engagements (niveau de service, annonce des mises à jour, horaires d'assistance) ; recherche d'une consigne écrite en cas de panne | registre des incidents, relevés des éditeurs, journaux du SAE, extraits des contrats, consignes du poste de commandement ; à défaut, constat de leur absence |

Les preuves sont datées, rattachées à leur source, conservées dans un dossier de travail et assez précises pour qu'un tiers, le cabinet de la région, puisse refaire le contrôle (a-4).

**Calendrier** (a-5) : dix jours de travail par personne, répartis sur onze semaines, avant l'indisponibilité du service du transport scolaire.

| Étape | Période | Contenu |
|---|---|---|
| Cadrage | semaine du mardi 18 avril 2028 (le lundi 17 avril est le lundi de Pâques) | lettre de mission signée par la gérante : objectifs, périmètre, grille, rôles (DSI : pilotage et travaux sur les outils ; Mme ESCOUBRAC : listes et horaires ; Mme TALMORIN : données personnelles), calendrier, accès aux données et aux personnes |
| Prise de connaissance | du lundi 24 avril au vendredi 5 mai | inventaire des applications et des échanges du transport scolaire, lecture du registre des incidents, entretiens avec le service du transport scolaire, le poste de commandement, des chefs de dépôt, l'ESN et les éditeurs |
| Travaux de contrôle | du mardi 9 mai au vendredi 9 juin | travaux 1 à 3, collecte des preuves |
| Analyse et validation | du lundi 12 au vendredi 23 juin | constats validés avec les responsables concernés ; recommandations hiérarchisées |
| Rapport | du lundi 26 au vendredi 30 juin | rapport, plan d'action, dossier de preuves |
| Restitution | jeudi 6 juillet 2028 | présentation au comité de direction, décisions |
| Corrections et préparation | de juillet à septembre 2028 | corrections prioritaires avant et pendant la rentrée, point d'avancement à la mi-septembre, avant l'audit du 2 au 13 octobre 2028 |

**Restitution** (a-5) : un rapport court, organisé par thème de la région (constat, preuve, risque, recommandation, priorité, responsable, échéance) ; une synthèse au comité de direction du 6 juillet 2028, qui arbitre le plan d'action ; le dossier de preuves, conservé.

**Apport pour l'audit de la région** (a-6) :
- **corriger avant d'être audité** : les mesures prioritaires (comptes des personnes parties désactivés, accès au tableur restreint, durée de conservation des fichiers fixée, envoi des fichiers d'élèves sécurisé, règles d'information de la région) sont en place pour la rentrée 2028, que le cabinet observera en octobre ;
- **réunir les documents demandés par la région** : description des applications et des échanges, liste des personnes qui accèdent aux données des élèves, procédures écrites, registre des incidents complété, relevés de disponibilité obtenus des éditeurs ;
- **clarifier les responsabilités** et désigner les interlocuteurs du cabinet, y compris chez les éditeurs ;
- **montrer la maîtrise** : présenter au cabinet les faiblesses identifiées et le plan d'action engagé, plutôt que de les laisser découvrir, renforce la confiance de la région, qui pèse les trois quarts du chiffre d'affaires et dont les conventions s'achèvent en 2031.
La mission ne remplace pas l'audit : le cabinet garde son jugement et peut s'appuyer sur les travaux internes s'ils sont documentés.

**Réponses tolérées**
- Autre découpage des étapes (cadrage, collecte, analyse, restitution) ou autre calendrier, s'il tient dans la fenêtre du 18 avril au 30 juin 2028 et respecte la restitution du 6 juillet.
- Troisième travail portant sur l'organisation et les responsabilités (qui crée, modifie, transmet et protège chaque donnée, éditeurs compris), avec ses preuves (entretiens, documents, contrats).
- Mission confiée en premier rang à la déléguée à la protection des données pour les questions de données, si l'argument de l'indépendance est développé.
- Calendrier présenté sous forme de diagramme de Gantt.

**Erreurs fréquentes**
- *Méthodologie incomplète* : oubli du périmètre, des preuves ou du calendrier (`JUR-A01`).
- *Mission confondue avec l'audit légal des comptes* (`ET-34`) ou avec l'audit de la région ; *contrôle interne confondu avec la mission qui l'évalue* (F10 § 7).
- *Essais d'attaque ou balayages techniques proposés comme travaux* : hors programme.
- *Analyse ou refonte du processus du transport scolaire* à la place du contrôle de l'existant, et *objectifs génériques* sans lien avec les annexes (`JUR-T07`, `JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle interne et audit du SI | définitions, types d'audit, démarche, livrables | F10 § 1.1, § 1.2 et § 2 | notion de cours |
| RGPD | principes de finalité, minimisation, conservation limitée, sécurité, violation de données | `rgpd` ; F15 § 2 et § 6 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | mesures de l'annexe A comme grille de contrôle | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Les incidents de 2027 et la typologie des risques du système d'information (2 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ». Limites : aucun traitement des risques demandé ; aucune analyse d'impact chiffrée ; aucun essai technique de sécurité ; RGPD en principe.

**Annexes mobilisées** : annexe 3.2 (registre des sept incidents, classement et gravité selon la DSI, remarques), annexe 3.1 (part de la région dans le chiffre d'affaires, convention qui prévoit l'information de la région, audit d'octobre 2028) et annexe 1.1 (9 000 élèves chaque jour d'école, plan « ESTRALVE 2032 » : sécurité des élèves, données partagées avec la région).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Typologie présentée : les quatre catégories définies, avec la remarque qu'un incident peut relever de plusieurs catégories (cause et conséquences) | 0,5 |
| a-2 | Incidents n° 1 à 4 classés, chaque rattachement justifié par un fait de l'annexe | 0,5 |
| a-3 | Incidents n° 5 à 7 classés et justifiés, conséquences métiers relevées | 0,5 |
| a-4 | Catégorie sous-estimée identifiée (risques réglementaires) et justifiée : échelle de la DSI fondée sur la seule interruption, incidents n° 4 et n° 6 notés « faible » sans suite, données de mineurs, région non informée, audit d'octobre et conventions de 2031 | 0,5 |

**Réponse attendue**

Un risque du SI est un événement redouté et incertain qui affecterait les objectifs de l'entreprise ; la **typologie** sert à n'oublier aucune famille de risques et à confier chacune au bon responsable (F12 § 0) (a-1) :

| Catégorie | Définition |
|---|---|
| Cybermenaces | actes malveillants contre le SI : hameçonnage, intrusion, fraude, attaque par un prestataire ou un équipement connecté |
| Défaillances opérationnelles | pannes, erreurs humaines, changements mal maîtrisés, processus défaillants, sans intention de nuire, y compris chez un prestataire |
| Risques réglementaires | manquement à une obligation légale ou contractuelle, notamment de protection des données personnelles |
| Risques métiers | atteinte à l'activité, à la qualité du service, à l'image ou à la relation avec les clients, ici d'abord la région et les familles |

Un même incident peut relever de plusieurs catégories : on le rattache à celle qui exprime son enjeu principal, le plus souvent sa cause, et on signale les autres catégories touchées.

**Classement** (a-2 pour les incidents n° 1 à 4, a-3 pour les n° 5 à 7) :

| N° | Incident | Catégorie principale | Justification | Autres catégories touchées |
|---|---|---|---|---|
| 1 | hameçonnage du chef du dépôt C | cybermenace | acte malveillant d'un tiers qui vole un identifiant, puis utilise le compte pour attaquer 600 destinataires | métier (image auprès des clients du tourisme et des établissements scolaires) ; réglementaire (la messagerie contient des données personnelles) |
| 2 | boîtiers du dépôt D muets deux jours | défaillance opérationnelle | aucune malveillance : mise à jour de l'éditeur diffusée sans annonce et sans essai, dépendance à un prestataire | métier (45 autocars invisibles, écrans éteints sur les deux lignes du dépôt, information des voyageurs dégradée) |
| 3 | tentative depuis le wifi des voyageurs | cybermenace | tentative délibérée d'atteindre la page d'administration du boîtier, rendue possible par un réseau commun à bord ; repérée trois semaines plus tard | métier si elle avait réussi (boîtier atteint et, dans les autocars qui en sont équipés, valideur de la région) |
| 4 | feuille de service envoyée à un conducteur parti | défaillance opérationnelle | départ non répercuté sur les comptes : le processus de départ n'est pas relié au SI | métier (circuits scolaires, arrêts, horaires et code d'accès du parking connus d'un tiers : sécurité des élèves et du dépôt) ; cybermenace possible si l'ancien salarié était malveillant |
| 5 | panne du logiciel d'exploitation le matin de la rentrée | défaillance opérationnelle | indisponibilité du service en ligne chez l'éditeur, assistance fermée avant 8 h, aucun moyen de repli prévu | métier, fortement (12 circuits et environ 700 élèves en retard le jour de la rentrée, image auprès de la région et des familles) |
| 6 | fichier de 48 élèves envoyé à une mauvaise adresse | risque réglementaire | divulgation non autorisée de données personnelles d'élèves mineurs et de leurs familles : violation de données au sens du RGPD, à documenter et, si elle présente un risque, à notifier dans les 72 heures (annexe 3.5) ; information de la région prévue par la convention | défaillance opérationnelle (erreur humaine, envoi non sécurisé) ; métier (confiance de la région et des familles) |
| 7 | paie minorée après une mise à jour | défaillance opérationnelle | changement de l'éditeur non répercuté sur l'interface, sans contrôle des données transmises | métier (70 conducteurs touchés, une centaine d'appels aux chefs de dépôt, climat social) |

**Catégorie sous-estimée** (a-4) : les **risques réglementaires**. L'échelle de gravité de la DSI ne mesure que l'interruption du service : les deux seuls incidents notés « élevée » sont des pannes (n° 2 et n° 5), tandis que l'envoi des données de 48 élèves (n° 6) et l'envoi des circuits à un ancien salarié (n° 4) sont notés « faible », sans suite. Le registre ignore les données personnelles touchées ; l'incident n° 6 n'a été ni documenté comme violation, ni évalué, ni porté à la connaissance de la région, alors que la convention le prévoit. Or ces données concernent des mineurs, la protection des données est l'un des quatre thèmes de l'audit d'octobre 2028, et la région pèse les trois quarts du chiffre d'affaires : un risque réglementaire mal traité devient un **risque métier** majeur, celui de perdre la confiance de la région avant l'échéance des conventions en 2031.

**Réponses tolérées**
- Incident n° 4 classé en risque réglementaire ou en cybermenace (menace interne), si le classement est justifié par l'annexe.
- Incident n° 6 classé en défaillance opérationnelle (erreur humaine, envoi non sécurisé), si sa dimension réglementaire (violation de données personnelles de mineurs) est relevée.
- Catégorie sous-estimée : les cybermenaces (tentative n° 3 jugée « sans conséquence » et repérée par l'éditeur trois semaines plus tard, hameçonnage n° 1 traité par un simple changement de mot de passe), ou les risques métiers, si l'argument s'appuie sur l'annexe ; la note complète de l'item suppose d'avoir relevé la dimension réglementaire de l'incident n° 6.
- Classement présenté sous forme de matrice incidents × catégories.

**Erreurs fréquentes**
- *Classement sans justification*, ou une seule catégorie retenue pour tous les incidents « techniques » (`JUR-T03`).
- *Violation de données confondue avec une simple erreur d'envoi*, sans référence aux principes du RGPD (`JUR-T01`).
- *RGPD confondu avec NIS 2*, ou NIS 2 mobilisé comme obligation de l'entreprise (`ET-10`).
- *Traitement des risques développé* (mesures, plan d'action) alors que la question demande un classement (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI | quatre catégories, menaces (hameçonnage, chaîne d'approvisionnement) | F12 § 0 et § 5 | notion de cours |
| RGPD | violation de données, notification en 72 heures si risque | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – Règlement, norme et méthode au service du traitement des risques (1,5 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (distinction norme, référentiel et solution). Limites : aucune démarche de certification, aucune sanction, aucune analyse juridique ; NIS 2 non mobilisé.

**Annexes mobilisées** : annexe 3.5 (RGPD, ISO/IEC 27001:2022, ISO/IEC 27005:2022, EBIOS Risk Manager) et annexe 3.2 (incidents n° 1 à 7).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | RGPD présenté comme un règlement qui s'impose, avec ce qu'il exige en principe, appliqué aux incidents (n° 6 surtout, n° 1 et n° 4) | 0,5 |
| a-2 | ISO/IEC 27001:2022 présentée comme une norme d'exigences d'application volontaire (système de management fondé sur les risques, annexe A de 93 mesures), avec son apport pour les incidents, sans certification | 0,5 |
| a-3 | Méthode d'analyse des risques (EBIOS Risk Manager ou ISO/IEC 27005) présentée avec son apport (scénarios, écosystème, priorités, plan de traitement), et articulation des trois référentiels | 0,5 |

**Réponse attendue**

Les trois référentiels n'ont pas la même nature : un **règlement** européen est un texte obligatoire, directement applicable, qui s'impose à l'entreprise ; une **norme** est un document d'exigences établi par consensus, que l'entreprise applique volontairement ; une **méthode** est une démarche outillée pour apprécier et traiter les risques, qui ne fixe pas d'exigences par elle-même (F12 § 2).

| Référentiel | Nature | Ce qu'il impose ou apporte | Application aux incidents de 2027 |
|---|---|---|---|
| RGPD (a-1) | règlement (UE) 2016/679, applicable depuis le 25/05/2018 | il **impose** de traiter les données personnelles pour des finalités déterminées, de les limiter au nécessaire, de les conserver pendant une durée limitée et de les protéger par des mesures de sécurité appropriées ; toute violation est documentée et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle dans les 72 heures | l'incident n° 6 (données de 48 élèves mineurs et de leurs parents divulguées) aurait dû être documenté et évalué, puis notifié si le risque était avéré ; l'incident n° 1 (messagerie compromise) appelait la même analyse ; l'incident n° 4 révèle un accès non retiré ; les fichiers d'élèves conservés depuis 2019 (annexe 3.1) contredisent la conservation limitée |
| ISO/IEC 27001:2022 (a-2) | norme internationale d'exigences, d'application volontaire | elle **apporte** un cadre de management de la sécurité : politique approuvée par la direction, appréciation et traitement des risques, rôles, amélioration continue ; son annexe A propose 93 mesures organisationnelles, liées aux personnes, physiques et technologiques, parmi lesquelles l'entreprise choisit celles que ses risques justifient | mesures de contrôle d'accès et de gestion des identités (incidents n° 1 et n° 4), de relations avec les fournisseurs et de gestion des changements (n° 2, n° 5 et n° 7), de gestion des incidents (un registre qui évalue aussi les données touchées), de sensibilisation (n° 1 et n° 6), de séparation des réseaux (n° 3) ; aucune certification n'est nécessaire pour s'en servir comme référence, ni pour la présenter à la région |
| EBIOS Risk Manager, version 1.5 (2024), ou ISO/IEC 27005:2022 (a-3) | méthode (EBIOS RM, ANSSI) ; lignes directrices (ISO/IEC 27005) | elles **apportent** la démarche pour identifier, analyser, évaluer et traiter les risques ; EBIOS RM, en cinq ateliers, part des sources de risque et construit des scénarios d'attaque, y compris par l'écosystème, puis un plan de traitement et les risques résiduels acceptés | les incidents viennent surtout de l'écosystème : éditeurs du SAE et du logiciel d'exploitation (n° 2, n° 5, n° 7), voyageurs du wifi (n° 3), anciens salariés et affréteurs (n° 4, annexe 3.3) ; la méthode hiérarchise ces scénarios selon leurs conséquences pour les élèves et pour la région, au lieu de la seule durée de panne |

**Articulation** (a-3) : le RGPD fixe ce que l'entreprise doit obligatoirement protéger et documenter ; la méthode dit quels risques traiter en priorité ; la norme organise ce traitement dans la durée. Pour une PME de 310 salariés avec une DSI de sept personnes, une démarche réaliste consiste à conduire une analyse EBIOS RM ciblée sur le transport scolaire et les autocars connectés, puis à choisir les mesures dans l'annexe A d'ISO/IEC 27001:2022, sans viser de certification.

**Réponses tolérées**
- Candidat qui relève que la notification à l'autorité de contrôle incombe au responsable du traitement et que l'entreprise doit au moins alerter la région sans délai, sans développer le rôle de chaque partie.
- ISO/IEC 27005 retenue plutôt qu'EBIOS RM, si elle est présentée comme des lignes directrices de gestion des risques et appliquée aux incidents.
- Mention du guide d'hygiène informatique de l'ANSSI comme recueil de bonnes pratiques, s'il est distingué d'une norme.
- Présentation sous forme de texte plutôt que de tableau, si les trois natures sont distinguées.

**Erreurs fréquentes**
- *Norme, méthode et solution confondues* (« installer ISO 27001 », « acheter EBIOS ») ; *ISO/IEC 27001 présentée comme une obligation légale* (`ET-01`, `JUR-S06`).
- *Démarche de certification développée*, hors programme ; *sanctions du RGPD détaillées* (`JUR-T07`).
- *NIS 2 mobilisé comme obligation de l'entreprise* ou confondu avec le RGPD (`ET-10`) ; statut d'un texte affirmé sans date (`ET-41`).
- *Référentiels présentés sans lien avec les incidents* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| RGPD | principes, sécurité, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 | lignes directrices de gestion des risques | `iso_27005_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager, version 1.5 (2024) | méthode en cinq ateliers, écosystème | `ebios_rm_1_5` ; F12 § 2 | en vigueur |

---

### 3.4 – La gestion des identités et des accès (2 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) », ici par la gestion des identités et des accès (cycle de vie des accès, moindre privilège, revues). Limites : aucun produit du marché, aucun paramétrage d'équipement ; ni surveillance, ni continuité d'activité à traiter.

**Annexes mobilisées** : annexe 3.3 (personnes, arrivées et départs, comptes partagés, affréteurs, ESN, DSI, authentification et droits), annexe 3.2 (incidents n° 1 et n° 4) et annexe 1.1 (310 salariés dont 250 conducteurs, DSI de sept personnes, réseau et postes confiés à une ESN).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie (cycle de vie des identités et des droits, référentiel des personnes, rôles, moindre privilège, traçabilité ; identification, authentification et autorisation distinguées) et appliquée aux populations de l'entreprise | 0,5 |
| a-2 | Cycle des arrivées, des mobilités et des départs relié au référentiel des personnes, intérimaires avec date de fin, désactivation le jour du départ, rattrapage des 35 comptes et des 15 boîtes, mobilité du régulateur devenu chef de dépôt | 0,5 |
| a-3 | Fin des comptes partagés (pupitres, consoles du SAE, futurs équipements des conducteurs) et accès propres et limités des affréteurs, en lien avec l'incident n° 1 | 0,5 |
| a-4 | Accès de l'ESN et comptes à privilèges (comptes nominatifs distincts, accès à la demande, traces) et revue périodique des habilitations par les responsables des applications, dont une revue après l'été | 0,5 |

**Réponse attendue**

La **gestion des identités et des accès** organise le cycle de vie des identités numériques et de leurs droits, de la création à la suppression, pour que chaque personne n'accède qu'aux ressources nécessaires à sa fonction (**moindre privilège**), pendant la seule durée de cette fonction, et que chaque action lui soit imputable. Elle distingue l'**identification** (qui est la personne), l'**authentification** (la preuve de cette identité) et l'**autorisation** (les droits accordés) ; elle s'appuie sur un référentiel des personnes, des rôles types, des circuits de demande et de validation, la gestion des comptes à privilèges et des revues périodiques (F12 § 3 ; F10 § 3.1). À Autocars ESTRALVE, elle doit couvrir des populations très différentes : 250 conducteurs sans poste fixe, environ 40 intérimaires ou saisonniers l'été, les salariés du siège et des dépôts, six affréteurs, les techniciens de l'ESN et les éditeurs (a-1).

**Le dispositif proposé** :

1. **Arrivées, mobilités et départs** (a-2) :
   - le référentiel des personnes est tenu par les ressources humaines (logiciel de paie et de gestion des temps pour les salariés, liste des missions pour les intérimaires, avec leur date de fin) ; aucune création ni suppression de compte ne part plus d'un simple courriel ;
   - à l'arrivée, chaque personne reçoit un compte nominatif et les droits d'un rôle type (conducteur, régulateur, chef de dépôt, service du transport scolaire, siège) ; les comptes des intérimaires portent une date d'expiration égale à la fin de leur mission ;
   - à chaque mobilité, les droits du nouveau rôle sont accordés et ceux de l'ancien retirés : le régulateur devenu chef de dépôt en 2026 perd ses droits de régulation ;
   - au départ, tous les comptes (logiciel d'exploitation, messagerie, SAE, futurs équipements des conducteurs) sont désactivés le jour même, ce qui arrête aussi l'envoi automatique des feuilles de service (incident n° 4) ; les 35 comptes et les 15 boîtes de messagerie de personnes parties sont désactivés immédiatement.
2. **Fin des comptes partagés** (a-3) : chaque conducteur ouvre le pupitre du SAE avec un identifiant personnel, par exemple un badge et un code ; chaque régulateur, chef de dépôt et adjoint ouvre la console du SAE avec son propre compte ; les comptes communs à chaque site, inchangés depuis 2015, sont supprimés ; les équipements des conducteurs prévus pour 2029 reçoivent dès leur conception des accès nominatifs. Chaque action redevient imputable à une personne.
3. **Accès des affréteurs** (a-3) : chaque affréteur reçoit un compte propre, nominatif, limité aux services qui lui sont confiés, sans accès aux noms et aux téléphones des conducteurs ni aux autres circuits, et désactivé quand la relation cesse ; l'usage des identifiants des chefs de dépôt cesse, d'autant que ceux du chef du dépôt C ont déjà été victimes d'hameçonnage (incident n° 1).
4. **Accès de l'ESN et comptes à privilèges** (a-4) : chaque technicien de l'ESN dispose d'un compte d'administration nominatif ; l'accès à distance n'est plus permanent mais ouvert à la demande, pour une intervention et une durée limitées, avec une authentification renforcée, et ses connexions sont tracées et conservées ; les éditeurs qui interviennent à distance suivent la même règle. Les sept membres de la DSI utilisent un compte ordinaire pour la messagerie et le travail courant, et un compte d'administration distinct, réservé aux tâches d'administration.
5. **Revue des habilitations** (a-4) : chaque semestre, la DSI extrait la liste des comptes et des droits de chaque application ; le responsable de chaque application la valide (le directeur de l'exploitation pour le logiciel d'exploitation et le SAE, la responsable du transport scolaire pour les données des élèves, la directrice administrative et financière pour la paie et le PGI) ; une revue supplémentaire a lieu à la fin de septembre, après le départ des intérimaires de l'été ; les décisions sont conservées.

**Réponses tolérées**
- Revue annuelle des habilitations, si une revue après l'été est prévue pour les intérimaires.
- Référentiel des personnes tenu dans un annuaire central alimenté par les ressources humaines.
- Identification des conducteurs au pupitre par un code personnel, une carte ou le futur équipement, si elle est nominative.
- Envoi aux affréteurs des seuls services qui les concernent, sans compte dans le logiciel d'exploitation.

**Erreurs fréquentes**
- *Identification, authentification et autorisation confondues* ; *authentification à plusieurs facteurs réduite à un mot de passe complexe* (`ET-28`).
- *Comptes partagés conservés* avec un mot de passe changé, sans rendre les actions imputables (`JUR-S05`).
- *Dispositif réduit à un produit* ou à un paramétrage technique (`JUR-T12`).
- *Intérimaires, affréteurs ou ESN oubliés*, alors que l'annexe 3.3 les cite (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, comptes à privilèges, revues | F12 § 3 ; F10 § 3.1 | notion de cours |

---

### 3.5 – L'architecture de confiance des autocars connectés et des dépôts (1,5 point)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) ». Limites : le modèle Zero Trust est un cadre d'architecture et non un produit ; aucun paramétrage d'équipement ; aucune mise en œuvre technique détaillée.

**Annexes mobilisées** : annexe 3.3 (authentification par mot de passe seul, autocars connectés, flux en clair, réseau des dépôts), annexe 3.2 (incidents n° 1, n° 3 et n° 6) et annexe 3.5 (modèle Zero Trust de l'ANSSI).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Architecture de confiance présentée et modèle Zero Trust situé comme cadre d'architecture et non comme produit ; mesure d'authentification (plusieurs facteurs pour la messagerie, le logiciel d'exploitation et les accès à distance, authentification des boîtiers) reliée à l'incident n° 1 ou au constat des mots de passe seuls | 0,5 |
| a-2 | Mesure de chiffrement (échanges entre les boîtiers et le SAE, échanges de fichiers d'élèves) reliée au constat des flux en clair ou à l'incident n° 6 | 0,5 |
| a-3 | Mesure de segmentation (wifi des voyageurs séparé du boîtier et du valideur ; zones des dépôts séparées entre elles et du siège) reliée à l'incident n° 3 ou au constat du réseau des dépôts | 0,5 |

**Réponse attendue**

Une **architecture de confiance** combine des mesures qui garantissent que seules des personnes et des équipements identifiés et autorisés accèdent aux ressources, par des échanges protégés, dans des zones séparées, de sorte qu'une compromission reste contenue. Le **modèle Zero Trust** (avis de l'ANSSI, 2021, annexe 3.5) en est un **cadre d'architecture**, ni produit ni solution : aucune confiance n'est accordée par défaut parce qu'on se trouve dans l'autocar, au dépôt ou sur le réseau du siège ; chaque accès est authentifié, autorisé et évalué selon son contexte, avec le moindre privilège, une segmentation fine et une surveillance continue ; il se met en place progressivement (F12 § 3). Autocars ESTRALVE fait aujourd'hui l'inverse : des réseaux communs dans les autocars et les dépôts, reliés au siège, où un simple mot de passe ouvre tout.

| Mesure | Contenu | Incident ou constat qui la justifie |
|---|---|---|
| Authentification (a-1) | authentification à plusieurs facteurs de nature différente (mot de passe et code reçu sur le téléphone professionnel, par exemple) pour la messagerie en nuage, le logiciel d'exploitation lorsqu'il est utilisé hors des dépôts, notamment par les affréteurs, et tous les accès d'administration à distance de l'ESN et des éditeurs ; chaque boîtier embarqué est lui-même authentifié par le SAE avant de transmettre | incident n° 1 : le mot de passe saisi sur une fausse page n'aurait pas suffi à ouvrir le compte ; constat de l'annexe 3.3 : toutes les applications s'ouvrent avec un mot de passe seul |
| Chiffrement (a-2) | chiffrement des positions et des messages échangés entre les boîtiers et le SAE, à demander à l'éditeur actuel jusqu'à son remplacement et à exiger du SAE mis en service en 2029 ; fin de l'envoi des fichiers d'élèves par courriel, remplacé par un espace d'échange chiffré, à accès nominatif et journalisé, avec la région et les mairies | constat de l'annexe 3.3 : les échanges circulent en clair sur le réseau mobile ; incident n° 6 : un fichier de 48 élèves envoyé en clair à une mauvaise adresse |
| Segmentation (a-3) | dans l'autocar, le wifi des voyageurs est séparé du réseau du boîtier et du valideur, et la page d'administration du boîtier n'est plus accessible depuis le wifi, en accord avec la région pour le valideur ; dans les dépôts, des zones séparées pour les bureaux, le poste de diagnostic de l'atelier, les bornes de recharge et les caméras, avec des échanges entre zones et vers le siège limités au nécessaire | incident n° 3 : un voyageur a pu tenter d'atteindre le boîtier depuis le wifi ; constat de l'annexe 3.3 : réseau commun dans les dépôts, relié sans séparation au siège, qui permettrait à une attaque de se propager |

Ces trois mesures se complètent : l'authentification ferme la porte d'entrée, le chiffrement protège ce qui circule, la segmentation contient une compromission ; elles s'appuient sur la gestion des identités de la question 3.4 et se demandent à l'ESN et aux éditeurs, sans paramétrage à décrire.

**Réponses tolérées**
- Autre mesure d'authentification nominative au pupitre (badge, carte), si elle est reliée aux comptes partagés de l'annexe 3.3.
- Chiffrement des postes portables ou des futurs équipements des conducteurs, s'il est relié à un constat.
- Segmentation présentée comme une micro-segmentation qui limite les déplacements d'un attaquant d'une zone à l'autre.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit à acheter* ou comme une réponse à tous les risques (`ET-04`, `JUR-S03`).
- *Segmentation du réseau confondue avec la séparation des droits dans une application* (`ET-14`).
- *Mesures techniques détaillées* (description du paramétrage des équipements), hors programme (`JUR-T12`).
- *Mesures sans lien avec un incident ou un constat* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Le modèle Zero Trust (ANSSI, 2021) | cadre d'architecture, ni produit ni solution | `zero_trust_anssi` ; F12 § 3 | en vigueur |
| Architecture de confiance | authentification à plusieurs facteurs, chiffrement, micro-segmentation | F12 § 3 | notion de cours |

---

### 3.6 – La mesure de l'empreinte du numérique (2,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'empreinte ; aucun chiffre d'étude nationale ; aucun cadre de reporting de durabilité appliqué à l'entreprise ; analyse du cycle de vie citée en principe.

**Annexes mobilisées** : annexe 3.4 (mesure existante, équipements et services non pris en compte, données de géolocalisation, questions ouvertes, demande de la gérante), annexe 3.5 (GHG Protocol, méthode Bilan Carbone, EcoIndex) et annexe 1.1 (220 autocars, cinq dépôts, SI et plan « ESTRALVE 2032 », objectif n° 4).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Trois limites de la mesure actuelle, chacune appuyée sur l'annexe 3.4 : périmètre réduit à la salle informatique, usage seul sans fabrication ni fin de vie, méthode non maîtrisée et chiffre présenté comme l'empreinte du numérique | 0,5 |
| a-2 | Démarche : objectif (une référence 2028 et une trajectoire), périmètre défini (équipements et services possédés ou achetés, scopes), réponse argumentée aux questions des valideurs et des bornes de recharge | 0,5 |
| a-3 | Cycle de vie (fabrication, transport, usage, fin de vie ; plusieurs critères), données à collecter et outils (méthode Bilan Carbone ou GHG Protocol, facteurs d'émission, EcoIndex), incertitudes et pilotage | 0,5 |
| a-4 | Premier indicateur complet (formule, source, fréquence, cible, axe), cohérent avec la demande de la gérante | 0,5 |
| a-5 | Second indicateur complet, portant sur un autre levier | 0,5 |

**Réponse attendue**

**Trois limites de la mesure actuelle** (a-1) :
1. **Un périmètre réduit à la salle informatique** : la mesure ignore les 95 postes, les 310 téléphones, les 220 boîtiers, la quarantaine d'écrans aux arrêts, les équipements des conducteurs prévus pour 2029, les réseaux et les services en nuage (logiciel d'exploitation, messagerie et bureautique, site de réservation), c'est-à-dire l'essentiel du numérique d'une entreprise dont les équipements sont dispersés dans 220 autocars et cinq dépôts.
2. **L'usage seul, sans fabrication ni fin de vie** : seule l'électricité consommée est comptée, alors que, pour les terminaux, la fabrication pèse le plus souvent davantage que l'usage (F14 § 1) ; or les postes sont tous remplacés tous les quatre ans quel que soit leur état, et le devenir des 220 boîtiers retirés en 2029 et des postes repris par l'ESN est inconnu.
3. **Une méthode non maîtrisée, un chiffre trompeur** : le calculateur d'un fournisseur ne précise pas son facteur d'émission ; le résultat n'est ni vérifiable ni reproductible, il ne porte que sur le carbone, et, présenté comme « l'empreinte du numérique d'ESTRALVE », ses 2,4 tonnes équivalent CO2 laissent croire au comité de direction que l'enjeu est négligeable.

**La démarche de mesure** (a-2 et a-3) :

| Étape | Contenu appliqué au cas |
|---|---|
| Objectif | donner à la gérante, pour le comité de direction de décembre 2028, une mesure de référence de 2028, assortie de son incertitude, qui serve de point de départ à la trajectoire d'ici 2031 ; pilotage conjoint du responsable qualité-sécurité-environnement et de la DSI |
| Périmètre (a-2) | les équipements et services que l'entreprise possède ou achète pour son SI : salle informatique, postes, téléphones, boîtiers, écrans, futurs équipements des conducteurs, réseaux des dépôts, liaisons mobiles et wifi des autocars, services en nuage ; répartis selon les scopes du GHG Protocol ou de la méthode Bilan Carbone : électricité consommée par la salle informatique, les postes et les écrans aux arrêts (scope 2), fabrication des équipements achetés, services en nuage et fin de vie (scope 3), émissions directes de la salle informatique, comme les fluides de sa climatisation (scope 1). Les **valideurs**, possédés et gérés par la région, sont exclus du périmètre de l'entreprise et signalés à la région, ou comptés à part si l'on retient leur usage à bord ; les **bornes de recharge** relèvent de la flotte, déjà suivie : les compter dans le numérique ferait double emploi ; de même, la consommation des boîtiers, alimentés par l'autocar, est déjà comprise dans celle de la flotte : on compte leur fabrication et leur fin de vie, pas leur usage |
| Cycle de vie (a-3) | raisonner sur tout le cycle de vie, selon les principes de l'analyse du cycle de vie : fabrication, transport, usage, fin de vie ; suivre au moins le climat, et si possible les ressources et les déchets, pour ne pas réduire l'empreinte au carbone |
| Données à collecter (a-3) | inventaire du parc (type, quantité, date d'achat, durée d'usage, devenir) ; consommation de la salle (sous-compteur) et estimation de celle des postes, des boîtiers et des écrans ; données environnementales à demander à l'ESN, aux éditeurs et aux hébergeurs ; volumes de données stockés et copies de sauvegarde (positions conservées depuis 2015) ; facteurs d'émission tirés d'une base reconnue |
| Outils (a-3) | méthode Bilan Carbone ou GHG Protocol pour compter les émissions par scope ; tableau de collecte tenu par la DSI ; EcoIndex pour noter les pages du site de réservation du tourisme, indicateur relatif qui n'est pas une analyse du cycle de vie ; incertitudes et hypothèses écrites, pour que la mesure soit refaite à l'identique chaque année |

**Deux indicateurs** (a-4 et a-5) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du numérique (a-4) | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements mis en service dans l'année (scope 3), de l'électricité consommée par la salle informatique, les postes et les écrans aux arrêts (scope 2) et des services en nuage achetés (scope 3), chaque donnée d'activité étant multipliée par son facteur d'émission | inventaire du parc et factures d'achat, sous-compteur de la salle informatique, données de consommation des équipements, données demandées à l'ESN et aux éditeurs, facteurs d'émission de la méthode retenue | annuelle | mesure de référence sur 2028 présentée en décembre 2028, puis baisse d'au moins 20 % en 2031 | environnement |
| Part des équipements retirés du parc qui sont réemployés ou reconditionnés (a-5) | nombre d'équipements retirés dans l'année et réemployés, donnés ou reconditionnés / nombre total d'équipements retirés dans l'année | inventaire du parc et bordereaux de reprise de l'ESN et des repreneurs | annuelle | au moins 80 % dès 2029, y compris les 220 boîtiers du SAE actuel | environnement |

**Réponses tolérées**
- Autres indicateurs complets et appliqués au cas : durée d'usage moyenne des postes retirés (cible six ans), volume de données de géolocalisation conservé au-delà de la durée fixée (cible nulle), consommation électrique de la salle informatique, note EcoIndex des pages du site de réservation.
- Valideurs inclus dans le périmètre, ou bornes de recharge comptées pour leur seule partie communicante, si le choix est justifié et le double emploi évité.
- Cible de baisse différente, si elle est datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Empreinte du SI limitée à l'électricité*, oubli de la fabrication et de la fin de vie (`ET-38`).
- *Indicateurs génériques ou incomplets* (sans source, fréquence ou cible) (`ET-18`, `JUR-A02`).
- *Chiffre d'étude nationale cité de mémoire* ou facteur d'émission inventé présenté comme réel (F14 § 8).
- *Assujettissement à un cadre de reporting de durabilité recherché*, hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| GHG Protocol | scopes 1, 2 et 3 | `ghg_protocol` ; F14 § 4 | en vigueur |
| Méthode Bilan Carbone | comptabilité des émissions, facteurs d'émission | `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | en vigueur |
| Empreinte du numérique et cycle de vie | terminaux, réseaux, centres de données ; fabrication, usage, fin de vie | F14 § 1 | notion de cours |

---

### 3.7 – La trajectoire de réduction de l'empreinte du numérique (1,5 point)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul ; aucun choix d'hébergement du futur SAE ; aucun retour sur le choix des équipements des conducteurs.

**Annexes mobilisées** : annexe 3.4 (renouvellement des postes, boîtiers retirés en 2029, positions conservées depuis 2015, salle informatique du siège, services en nuage sans données environnementales, demande de la gérante), annexe 3.3 (remplacement du SAE en 2029) et annexe 1.1 (plan « ESTRALVE 2032 », objectif n° 4).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Sobriété numérique distinguée de la seule économie d'énergie et trajectoire posée (référence 2028, cible et jalons jusqu'en 2031, pilotage par le comité de direction, lien avec l'objectif n° 4 d'« ESTRALVE 2032 ») | 0,5 |
| a-2 | Action sur les équipements et action sur les données, chacune appuyée sur l'annexe 3.4 et assortie de son effet attendu | 0,5 |
| a-3 | Action sur l'hébergement ou les services en nuage, avec son effet attendu et sa limite (déplacement de l'empreinte vers le fournisseur, effet rebond), et suivi par les indicateurs | 0,5 |

**Réponse attendue**

La **sobriété numérique** consiste à interroger d'abord le besoin : renoncer à ce qui n'est pas utile, dimensionner au juste nécessaire, faire durer, avant de chercher à rendre plus efficace ce qui reste. Elle ne se réduit pas à une **économie d'énergie**, qui ne réduit que la consommation pendant l'usage, alors qu'à Autocars ESTRALVE l'empreinte tient aussi au nombre d'équipements fabriqués et au volume de données conservées (F14 § 3). La **trajectoire** part de la mesure de référence de 2028 (question 3.6), fixe une cible pour 2031, par exemple une baisse d'au moins 20 %, et des jalons annuels ; elle est portée par la DSI avec le responsable qualité-sécurité-environnement, revue chaque année par le comité de direction et inscrite dans l'objectif n° 4 du plan « ESTRALVE 2032 » (a-1).

| Année | Action | Effet attendu |
|---|---|---|
| 2028-2029 | **Équipements** (a-2) : remplacer les postes selon leur état et non plus tous les quatre ans, avec un objectif de six ans d'usage, en réparant et en achetant du reconditionné quand c'est possible, ce qui suppose de revoir la règle du contrat de l'ESN ; organiser le réemploi ou le reconditionnement des 220 boîtiers retirés en 2029 et des postes repris, avec une preuve de leur devenir ; exiger durabilité, réparabilité et reprise pour les équipements des conducteurs prévus en 2029, quel que soit le choix | environ un tiers de postes achetés en moins chaque année (de l'ordre de 16 au lieu de 24 pour 95 postes), donc moins d'émissions de fabrication (scope 3) et moins de déchets |
| 2028-2029 | **Données** (a-2) : fixer, avec la déléguée à la protection des données et le poste de commandement, une durée de conservation des positions détaillées adaptée à leur usage (quelques mois, puisqu'elles ne sont jamais consultées au-delà de trois mois, sauf réclamation ou accident, dont les données sont alors gardées à part), puis des données agrégées et anonymisées ; purger l'historique depuis 2015 et limiter le nombre de copies | moins de stockage et de sauvegardes, donc moins de serveurs et de disques à acheter et à alimenter ; respect du principe de conservation limitée du RGPD |
| 2029-2031 | **Hébergement** (a-3) : avec l'arrêt du SAE actuel en 2029, dont les serveurs quittent la salle, regrouper les serveurs restants de la salle informatique (PGI, fichiers, sauvegardes), puis choisir entre une salle réduite et un hébergement externe retenu sur des critères environnementaux (efficacité énergétique du centre de données, mesurée notamment par le PUE, électricité bas carbone, localisation dans l'Union européenne, données d'émissions fournies) ; exiger de tous les fournisseurs de services en nuage les données environnementales de leurs services | moins d'électricité et de climatisation au siège ; une empreinte des services en nuage enfin mesurable |

La migration vers un hébergeur ne réduit l'empreinte que si elle est mesurée : elle peut la **déplacer** vers le scope 3 du fournisseur, et un service plus facile à étendre peut entraîner davantage d'usages (**effet rebond**). Le suivi annuel par les deux indicateurs de la question 3.6 permet de vérifier que la trajectoire est tenue (a-3).

**Réponses tolérées**
- Autre action sur les équipements (durée d'usage des téléphones, écrans aux arrêts), si son effet est expliqué.
- Action sur les services en nuage plutôt que sur la salle (choix des offres, suppression des services inutilisés, critères environnementaux dans les contrats), si elle est appliquée au cas.
- Cible de baisse différente, datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* ; actions limitées à des gestes d'extinction (`ET-12`).
- *Migration vers le nuage présentée comme toujours plus sobre*, sans mesure ni effet rebond (F14 § 5) ; *empreinte réduite à l'électricité* (`ET-38`).
- *Actions génériques*, sans effet attendu ni lien avec l'annexe 3.4 (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Sobriété numérique et actions | durée de vie, réemploi, données, hébergement | F14 § 3 et § 5 | notion de cours |
| RGPD | conservation limitée des données | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| GHG Protocol | scope 3 des services achetés | `ghg_protocol` ; F14 § 4 | en vigueur |
