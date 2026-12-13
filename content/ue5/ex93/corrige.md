# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 93 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, définition, types et démarche de l'audit du SI, livrables ; § 2, contrôles généraux et applicatifs ; § 3.1 et § 3.2, séparation des tâches, habilitations et piste d'audit ; § 3.5, SI décisionnels), F12 sécurité et résilience (§ 0, typologie des risques ; § 1, CID et traçabilité, PSSI et acteurs ; § 2, référentiels ; § 3, architecture de confiance, Zero Trust, MFA, micro-segmentation, gestion de flotte mobile ; § 5, menaces), F13 intelligence artificielle (§ 1, apprentissage automatique ; § 3 et § 4, risques, explicabilité, gouvernance, maîtrise de l'IA ; § 5, AI Act en principe), F14 numérique responsable (§ 0, gouvernance orientée RSE ; § 1, empreinte et cycle de vie ; § 2, RGESN ; § 3, sobriété ; § 4, indicateurs, scopes et EcoIndex), F15 RGPD opérationnel (§ 4, protection dès la conception ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 63 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La conduite de la mission d'audit de l'extranet « Mon ORGELANDE » | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ; `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2,5 |
| 3.2 Les risques des silos, de leurs automatismes et des itinérants | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 2 |
| 3.3 La fiabilisation des comptes des adhérents et des tableaux de marge | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 2 |
| 3.4 La politique de cybersécurité et l'architecture de confiance | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 4 |
| 3.5 La gouvernance responsable du système d'information et la mesure de son impact environnemental | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (audit du SI, typologie des risques, fiabilisation, politique de cybersécurité, architecture de confiance, gouvernance orientée RSE, démarche de mesure : items 3.1 a-1, 3.2 a-1, 3.3 a-1, 3.4 a-1 et b-1, 3.5 a-1 et b-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes.

---

### 3.1 – La conduite de la mission d'audit de l'extranet « Mon ORGELANDE » (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » ; `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » (démarche, analyse des risques, programme de travail). Limites : aucun constat d'audit ni note de synthèse à rédiger ; aucune cartographie détaillée des processus ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité ; RGPD en principe, sans analyse juridique.

**Annexes mobilisées** : annexe 3.1 (demande du conseil d'administration, note de la responsable de l'audit interne), annexe 3.6 (RGPD, ISO/IEC 27001:2022) et annexe 1.1 (extranet utilisé par 55 % des 4 200 adhérents, PGI qui gère les comptes des adhérents, DSI rattachée au directeur administratif et financier).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations hiérarchisées) et appliqué : audit interne mandaté par le conseil d'administration, conduit par une auditrice rattachée à la directrice générale, qui rend compte au conseil | 0,5 |
| a-2 | Objectifs déclinés selon les trois axes, chacun appuyé sur un fait de l'annexe : performance (disponibilité et temps de réponse en moisson, exactitude et complétude des documents), conformité (accès, cloisonnement entre adhérents, incident de mai 2028, information, conservation), gouvernance (propriétaire, pilotage, contrat de l'agence web, gestion des changements) | 0,5 |
| a-3 | Périmètre précisé (extranet, flux nocturne depuis le PGI, gestion des comptes, agence web, organisation et pilotage), exclusions et critères d'audit | 0,5 |
| a-4 | Étapes de la mission, du cadrage au suivi, avec un calendrier tenable entre le 18 septembre et le 27 octobre 2028 et l'échéance du conseil du 23 novembre 2028, et des travaux ciblés sur les faits de l'annexe | 0,5 |
| a-5 | Acteurs et rôles (conseil d'administration, président, directrice générale, auditrice, cabinet VELDRAC Conseil et ses dix jours, audités, adhérents) et livrables (lettre de mission, programme de travail, rapport, synthèse, plan d'action, suivi) | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (référentiel, règles internes, contrat, exigences réglementaires), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne** : le **conseil d'administration** en est le mandant et le destinataire du rapport ; la mission est conduite par Mme TRAVENEL, rattachée à la directrice générale et sans responsabilité dans le fonctionnement de l'extranet, ce qui fonde son indépendance ; elle rend compte directement au conseil (a-1). L'enjeu est la confiance des adhérents, qui sont à la fois les utilisateurs de l'extranet et les propriétaires de la coopérative : le président doit pouvoir rendre compte à l'assemblée générale du 14 décembre 2028.

**Objectifs** (a-2) :

| Axe | Question posée par l'audit | Faits de l'annexe 3.1 qui la justifient |
|---|---|---|
| Performance | L'extranet rend-il le service attendu, notamment en moisson, avec des documents exacts et complets ? | plus de 30 secondes pour afficher un relevé d'apports le soir en moisson, trois soirs d'indisponibilité en juillet 2028, factures de plus de deux ans introuvables, environ 300 plaintes, 55 % d'utilisateurs |
| Conformité | Les données personnelles des adhérents sont-elles protégées conformément aux principes du RGPD (annexe 3.6) ? | environ 400 comptes d'adhérents sortis toujours actifs, comptes partagés entre associés, documents d'autres adhérents visibles pendant deux jours en mai 2028 sans que l'incident soit qualifié ni traité, aucune information des adhérents, aucune durée de conservation, personne chargé de la protection des données |
| Gouvernance | L'extranet est-il piloté : un propriétaire, des objectifs, des indicateurs, une instance, un prestataire encadré ? | aucun propriétaire, renvoi entre la DSI et les directions, contrat reconduit tacitement sans niveau de service, aucune mesure de disponibilité ni de satisfaction, incident de mai 2028 survenu après une mise à jour de l'agence web, sans que personne sache qui devait décider de la suite, aucune instance depuis 2016 |

**Périmètre** (a-3) : l'extranet et ses fonctions (apports, contrats, factures, relevés) ; le flux nocturne qui l'alimente depuis le PGI ; la gestion des comptes des adhérents (création, partage, fermeture au départ) ; la maintenance et les mises à jour assurées par l'agence web ; l'organisation et le pilotage de l'extranet. Période examinée : l'exercice 2027-2028 et la moisson 2028. **Hors périmètre** : le PGI lui-même et les règles de calcul des sommes dues aux adhérents, fixées par le conseil d'administration ; l'outil de préconisation ; les comptes et l'audit légal ; tout essai d'attaque, le cabinet se limitant à revoir la configuration, les journaux et les pratiques. **Critères** : les attentes du conseil d'administration, les principes du RGPD (annexe 3.6), les mesures de l'annexe A d'ISO/IEC 27001:2022 relatives au contrôle d'accès et à la gestion des changements, utilisées comme référentiel et non comme démarche de reconnaissance formelle, et, pour la gouvernance, les bonnes pratiques d'un cadre comme COBIT 2019, cité en principe.

**Étapes et calendrier** (a-4) :

| Étape | Période | Contenu appliqué au cas |
|---|---|---|
| 1. Cadrage | semaine du 18 septembre 2028 | lettre de mission validée par la directrice générale et présentée au président : objectifs, périmètre, critères, calendrier, intervention du cabinet, accès aux données et aux personnes |
| 2. Prise de connaissance | du 18 au 29 septembre | lecture du registre des plaintes, du contrat de l'agence web et de la description du flux PGI-extranet ; entretiens avec la DSI, le responsable de la sécurité, la direction de la collecte, le service des comptes des adhérents et l'agence web ; entretiens avec un échantillon d'adhérents, dont des plaignants |
| 3. Analyse des risques | fin septembre | hiérarchisation des risques : accès et cloisonnement entre adhérents d'abord, puis disponibilité en moisson, puis gouvernance ; choix des travaux |
| 4. Programme de travail et travaux | du 2 au 20 octobre | rapprochement des comptes actifs de la liste des adhérents du PGI (les 400 comptes d'adhérents sortis) ; revue des comptes partagés ; reconstitution de l'incident de mai 2028 (cause, contrôles faits avant la mise à jour, documents vus, suite donnée) ; analyse par le cabinet des journaux de disponibilité et des temps de réponse de juillet 2028 et des pratiques de sécurité de l'agence web ; vérification de l'information des adhérents et des durées de conservation ; sondage sur des factures déclarées introuvables |
| 5. Restitution contradictoire | du 23 au 27 octobre | constats validés avec les audités, projet de recommandations hiérarchisées |
| 6. Rapport | début novembre | rapport final remis à la directrice générale, puis présenté au conseil d'administration le 23 novembre 2028 |
| 7. Suivi | 2029 | plan d'action (responsable, échéance), point d'avancement au conseil et audit de suivi |

**Acteurs et rôles** (a-5) : le **conseil d'administration**, mandant, reçoit le rapport et décide des suites ; son **président** en rend compte à l'assemblée générale ; la **directrice générale**, à qui l'auditrice est rattachée, valide la lettre de mission, garantit l'accès aux personnes et aux données et arbitre le plan d'action ; **Mme TRAVENEL** pilote la mission, conduit les entretiens et les travaux non techniques, rédige le rapport ; le **cabinet VELDRAC Conseil**, en une dizaine de jours, apporte la compétence technique qui lui manque, ciblée sur la sécurité des accès, le cloisonnement entre adhérents et la performance ; les **audités** (DSI, responsable de la sécurité, direction de la collecte, service des comptes des adhérents, agence web) fournissent les informations et valident les constats ; un **échantillon d'adhérents** fait entendre le point de vue des utilisateurs.

**Livrables** (a-5) : lettre de mission ; programme de travail et grille d'analyse des risques ; feuilles de travail ; rapport (constats, risques, recommandations hiérarchisées par priorité) ; synthèse d'une page, rédigée simplement, que le président peut présenter aux adhérents ; plan d'action ; rapport de suivi.

**Réponses tolérées**
- Autre découpage des étapes (cadrage, collecte, analyse, restitution) ou autre calendrier, s'il tient dans la fenêtre de l'annexe et respecte l'échéance du 23 novembre 2028.
- Calendrier présenté sous forme de diagramme de Gantt.
- Objectifs regroupés autrement (fiabilité, sécurité, conformité, pilotage), si les trois axes de la question restent couverts et appuyés sur l'annexe.
- Lettre de mission signée par le président au nom du conseil d'administration ; restitution au conseil par l'auditrice accompagnée de la directrice générale.
- Mention des facteurs de succès (indépendance, compétences complémentaires, adhésion des audités, suites données), sans développement.

**Erreurs fréquentes**
- *Méthodologie incomplète* : oubli du périmètre, des livrables ou du calendrier (`JUR-A01`).
- *Constats ou diagnostic rédigés* à la place de la conduite de la mission (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Essais d'attaque ou balayages techniques proposés comme diligences* : hors programme.
- *Objectifs génériques*, sans lien avec les plaintes, l'incident de mai 2028 ou l'absence de propriétaire (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, livrables | F10 § 1.1 et § 1.2 | notion de cours |
| RGPD | principes de finalité, minimisation, conservation limitée, sécurité, information, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | mesures de l'annexe A comme critères d'audit des accès et des changements | `iso_27001_2022` ; F12 § 2 | en vigueur |
| COBIT 2019 | cadre de gouvernance, critères de pilotage | `cobit_2019` ; F10 § 2 | en vigueur |

---

### 3.2 – Les risques des silos, de leurs automatismes et des itinérants (2 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ». Limites : aucune analyse d'impact chiffrée ; aucun traitement demandé (il relève de la question 3.4) ; aucun essai technique de sécurité ; RGPD en principe.

**Annexes mobilisées** : annexe 3.2 (liaisons, automatismes, postes des ponts-bascules, tablettes, courriels piégés, coopérative voisine, séchoir du secteur est, moisson), annexe 3.6 (RGPD) et annexe 1.1 (62 sites, 120 itinérants, automatismes supervisés par un prestataire, collecte de 1,1 million de tonnes concentrée sur la moisson).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Risque du SI défini (événement redouté, causes, conséquences) et typologie en quatre catégories, chacune définie et illustrée dans le cas | 0,5 |
| a-2 | Deux risques formulés comme des événements redoutés, avec leurs causes tirées de l'annexe et leurs conséquences pour la coopérative | 0,5 |
| a-3 | Deux autres risques, formulés et analysés de la même façon | 0,5 |
| a-4 | Classement justifié des quatre risques, couvrant au moins trois catégories, avec la remarque qu'un risque peut relever de plusieurs catégories | 0,5 |

**Réponse attendue**

Un **risque du SI** est un événement redouté, dont la survenue est incertaine, qui affecterait les objectifs de l'organisation ; on le décrit par ses causes (menace et vulnérabilités), l'événement et ses conséquences, avant de l'évaluer et de le traiter. La **typologie** permet de n'en oublier aucune famille (a-1) :

| Catégorie | Définition | Illustration à ORGELANDE |
|---|---|---|
| Cybermenaces | actes malveillants contre le SI : rançongiciel, hameçonnage, fraude, intrusion, y compris par les prestataires | coopérative voisine attaquée par l'accès d'un prestataire ; courriels piégés |
| Défaillances opérationnelles | pannes, erreurs, obsolescence, ruptures de liaison, sans malveillance | liaisons instables de 22 sites, alarme non transmise, postes non maintenus |
| Risques réglementaires | manquement à une obligation légale ou contractuelle | données personnelles des adhérents exposées (RGPD en principe) |
| Risques métiers | atteinte à l'activité, à la relation avec les adhérents ou dépendance envers un fournisseur, du fait du SI | collecte arrêtée en moisson, adhérents qui livrent ailleurs, logiciel de pesée lié à un système non maintenu |

**Quatre risques** (a-2 pour R1 et R2, a-3 pour R3 et R4, a-4 pour le classement) :

| Événement redouté | Causes (annexe 3.2) | Conséquences pour la coopérative | Catégorie |
|---|---|---|---|
| **R1. Un rançongiciel entre par l'accès permanent du prestataire des automatismes ou par un poste de pont-bascule non maintenu, et arrête la pesée et la gestion en pleine moisson** | accès permanent de BRUNAVENT Automatismes ouvert sur chaque site ; 62 postes sous un système non mis à jour depuis 2020 ; scénario déjà subi par la coopérative voisine, entré par l'accès d'un prestataire | bennes refusées pendant plusieurs jours, comme chez la voisine (quatre jours) ; récolte livrée à des négociants ; grain non ventilé exposé à l'échauffement | cybermenace |
| **R2. Une alarme de surchauffe d'un séchoir ou d'une cellule n'est pas transmise, et un incendie ou un échauffement du grain n'est pas détecté à temps** | 22 sites reliés par une liaison radio ou mobile qui se coupe ; alarme transmise par un seul canal ; incident du séchoir du secteur est en octobre 2027 | atteinte à la sécurité des personnes et aux installations ; grain chauffé et déclassé au-delà de deux jours d'arrêt de la ventilation | défaillance opérationnelle |
| **R3. Les données personnelles des adhérents contenues dans une tablette perdue ou volée sont consultées par un tiers** | une dizaine de tablettes perdues ou volées en 2027-2028, aucune retrouvée ; fiches, parcelles et contrats des adhérents suivis enregistrés sur chaque tablette | violation de données personnelles de plusieurs dizaines d'adhérents par tablette, à documenter et, selon le risque, à notifier (RGPD en principe, annexe 3.6) ; atteinte à la confiance des adhérents | risque réglementaire |
| **R4. Un poste de pont-bascule tombe en panne en moisson sans pouvoir être remplacé, faute de logiciel de pesée compatible avec un système récent** | logiciel de pesée qui ne fonctionne que sur un système d'exploitation abandonné depuis 2020 ; nouvelle version annoncée pour 2030 seulement | site arrêté pendant la période où arrive l'essentiel de la collecte ; dépendance envers un seul fournisseur | risque métier (dépendance envers un fournisseur) |

Un même risque peut relever de plusieurs catégories : R1, cybermenace par sa cause, est aussi un risque métier par ses conséquences (perte d'adhérents) ; R4 est aussi une défaillance opérationnelle. Le classement retient la catégorie dominante, en la justifiant.

**Réponses tolérées**
- **Hameçonnage** : des comptes d'itinérants sont volés par un courriel piégé et servent à envoyer aux adhérents de faux avis de changement de coordonnées bancaires (six mots de passe saisis, deux adhérents ont payé sur le compte frauduleux) : cybermenace, avec un risque métier (confiance des adhérents) ; accepté à la place de l'un des quatre risques.
- Risque métier formulé comme la perte d'adhérents au profit des négociants après un arrêt de la collecte, si l'événement et ses causes sont distincts de R1.
- Classement différent d'un risque (R3 en cybermenace en cas de vol, R4 en défaillance opérationnelle), s'il est justifié, à condition que trois catégories au moins soient couvertes.
- Présentation des risques sur une matrice vraisemblance-gravité, non demandée ici, sans pénalité.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas de mise à jour ») et non comme un événement redouté (`JUR-T01`).
- *Typologie récitée sans application* aux silos, aux automatismes et aux itinérants (`ET-39`).
- *Traitements ou mesures techniques développés* alors qu'ils ne sont pas demandés (`JUR-T07`, `JUR-T12`).
- *Analyse juridique* de la violation de données (bases légales, sanctions) — non attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI | cybermenaces, défaillances, risques réglementaires et métiers ; rançongiciel, hameçonnage, chaîne d'approvisionnement, dépendance | F12 § 0 et § 5 | notion de cours |
| RGPD | violation de données, sécurité des données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – La fiabilisation des comptes des adhérents et des tableaux de marge (2 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels ». Limites : aucune écriture, aucune règle comptable, aucun audit légal ; le prix payé aux adhérents est un fait donné ; aucune analyse des marges ni calcul de coûts.

**Annexes mobilisées** : annexe 3.3 (compte de l'adhérent, avoirs et remises, facturation du conseil, tableaux de marge, réclamations, droits, traçabilité) et annexe 1.1 (PGI qui gère l'approvisionnement, les comptes des adhérents et la comptabilité ; outil de préconisation en ligne ; nombreux tableurs ; 75 commerciaux ; 18 magasins).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fiabilisation définie (dispositifs qui garantissent des informations exactes, complètes, autorisées et traçables) ; mesure relevant des contrôles applicatifs sur les avoirs et les remises, justifiée par l'annexe | 0,5 |
| a-2 | Mesure relevant des interfaces (facturation du conseil et alimentation des tableaux de marge), justifiée par l'annexe | 0,5 |
| a-3 | Mesure relevant des droits d'accès (moindre privilège, séparation des tâches, revue), justifiée par l'annexe | 0,5 |
| a-4 | Mesure relevant de la piste d'audit (historique des créations et des modifications, versions des tableaux), justifiée par l'annexe | 0,5 |

**Réponse attendue**

La **fiabilisation** d'un SI comptable et décisionnel regroupe les dispositifs qui garantissent que les informations produites sont **exactes, complètes, autorisées et traçables**, et qu'on peut remonter de chaque montant à son origine : contrôles applicatifs à la saisie et aux interfaces, séparation des tâches et habilitations, piste d'audit, sauvegardes (F10 § 2 et § 3). À ORGELANDE, le compte de chaque adhérent réunit ce qu'il achète et ce que lui rapporte sa récolte : une erreur touche directement un associé coopérateur, comme en témoignent les quelque 800 réclamations de 2027-2028 ; les tableaux de marge éclairent les décisions du comité de direction et du conseil d'administration (a-1).

| Mesure | Contenu | Fait de l'annexe 3.3 qui la justifie |
|---|---|---|
| **M1. Contrôles applicatifs sur les avoirs et les remises** (a-1) | dans le PGI : motif obligatoire choisi dans une liste ; plafond de remise par profil (commercial, responsable) ; validation par un responsable au-delà du plafond ; contrôle des doublons (même adhérent, même facture d'origine, même montant) ; aucun avoir sans facture d'origine ; contrôle de cohérence des tableaux de marge (total des marges rapproché du total issu du PGI) | environ 6 000 avoirs et remises saisis à la main sans motif, plafond ni validation ; environ une réclamation sur trois tient à une remise ou à un avoir erroné, oublié ou saisi deux fois, soit environ 270 |
| **M2. Interfaces maîtrisées** (a-2) | facturation du conseil : interface automatique de l'outil de préconisation vers le PGI, avec le numéro d'adhérent du PGI comme identifiant commun et les tarifs tenus dans le PGI ; totaux de contrôle (nombre et montant des prestations exportées égaux à ceux des prestations facturées), rejets tracés et traités ; tableaux de marge : alimentation automatique à partir du PGI ou d'un outil décisionnel, avec des règles de répartition des frais de séchage écrites et appliquées par le système, et une seule version publiée et datée | export retraité dans un tableur, noms rapprochés à la main, ressaisie, aucune vérification d'exhaustivité ni de doublon ; environ une réclamation sur dix, soit environ 80, tient au conseil ; quinze extractions corrigées à la main, erreur de formule pendant quatre mois, trois versions du même tableau |
| **M3. Droits d'accès** (a-3) | moindre privilège : création et modification des factures, avoirs et remises réservées au service des comptes des adhérents, les commerciaux et les vendeurs proposant une remise dans leur plafond, sans aucun droit pour les stagiaires ; séparation des tâches entre la saisie d'un avoir et sa mise en paiement ; revue semestrielle des droits par le directeur administratif et financier ; tableurs de marge modifiables par le seul contrôle de gestion | environ 140 utilisateurs, dont des stagiaires, peuvent créer ou modifier une facture, un avoir ou une remise ; le même agent saisit et met en paiement ; droits jamais revus |
| **M4. Piste d'audit** (a-4) | historique dans le PGI de toute création et de toute modification d'une facture, d'un avoir ou d'une remise (auteur, date, ancienne et nouvelle valeur, motif) ; document mis en paiement non modifiable, toute correction passant par un nouveau document qui renvoie au premier ; journal des reclassements et des corrections des tableaux de marge et conservation des versions ; revue mensuelle des modifications les plus sensibles | le PGI ne conserve que la dernière version, sans auteur, date ni motif ; les corrections des tableurs ne laissent aucune trace : on ne peut ni expliquer un relevé contesté, ni reconstituer une marge |

Ces mesures se complètent : les contrôles applicatifs et les droits **préviennent** l'erreur et la fraude, l'interface et le rapprochement **détectent** les écarts, la piste d'audit permet d'**expliquer** et de **corriger** ; elles réduisent les réclamations et rendent les tableaux de marge dignes de confiance pour le conseil d'administration.

**Réponses tolérées**
- Rattachement du rapprochement entre l'export et la facturation aux contrôles applicatifs plutôt qu'aux interfaces, si les quatre catégories restent couvertes.
- Proposition d'un outil décisionnel alimenté par le PGI pour les tableaux de marge, présentée comme une démarche (alimentation, règles, restitution) et non comme un simple logiciel.
- Mention des sauvegardes et d'une restauration éprouvée, en complément des quatre mesures.
- Mention d'une revue des écarts par le contrôle de gestion avant toute diffusion d'un tableau.

**Erreurs fréquentes**
- *Glissement vers les écritures et les règles comptables*, ou vers l'audit légal des comptes (`ET-34`).
- *Analyse des marges* ou calcul de coûts au lieu de la fiabilité des données qui les produisent — hors de la question.
- *Mesures sans lien avec un fait de l'annexe*, ou catégorie manquante (`JUR-T01`, `JUR-T08`).
- *Contrôles cités sans dire ce qu'ils empêchent ou détectent* (`JUR-T03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle interne du SI | contrôles applicatifs à la saisie, au traitement et aux interfaces ; préventifs et détectifs | F10 § 2 | notion de cours |
| Habilitations, séparation des tâches, piste d'audit | moindre privilège, revue des droits, historique des modifications | F10 § 3.1 et § 3.2 | notion de cours |
| SI décisionnels | règles de qualité à l'alimentation, rapprochement avec la source, version unique | F10 § 3.5 | notion de cours |

---

### 3.4 – La politique de cybersécurité et l'architecture de confiance (4 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » ; `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) ». Limites : aucun paramétrage d'équipement, aucun produit du marché ; aucune démarche de reconnaissance formelle d'une norme ; aucun essai technique de sécurité ; ni plan de continuité ni gestion complète des identités et des accès ; NIS 2 n'est pas un thème.

**Annexes mobilisées** : annexe 3.4 (note du responsable de la sécurité, échelle d'évaluation), annexe 3.2 (accès permanent du prestataire, tablettes, coopérative voisine, liaisons, moisson), annexe 3.6 (ISO/IEC 27001:2022, guide d'hygiène informatique, EBIOS Risk Manager, RGPD) et annexe 1.1 (PGI de MOISSANDRE Logiciels au siège, automatismes supervisés à distance, 120 itinérants, DSI de 22 personnes).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de cybersécurité définie (document approuvé par la direction qui fixe objectifs, périmètre, principes, organisation, règles et contrôle ; objectifs de confidentialité, d'intégrité, de disponibilité et de traçabilité), fondée sur l'analyse des risques et appliquée au cas | 0,5 |
| a-2 | Trois risques évalués avec l'échelle de l'annexe 3.4 B (vraisemblance et gravité justifiées par les faits), et leur caractère prioritaire selon la règle de l'annexe | 0,5 |
| a-3 | Principes, chacun justifié par un fait de l'annexe, et périmètre complet (siège, 62 silos y compris les automatismes, 120 itinérants, prestataires, saisonniers) | 0,5 |
| a-4 | Engagements de chacun des acteurs (conseil d'administration, directrice générale, responsable de la sécurité, DSI, sites, itinérants, prestataires) et revue de la politique ; référentiels cités en principe | 0,5 |
| b-1 | Architecture de confiance présentée (aucune confiance par défaut, vérification de chaque accès, moindre privilège ; modèle Zero Trust comme cadre et non comme produit) | 0,5 |
| b-2 | Authentification : comptes nominatifs et authentification multifacteur pour les prestataires et les tablettes, accès à la demande par un point d'entrée unique, sessions tracées | 0,5 |
| b-3 | Chiffrement des tablettes et des échanges, gestion de flotte mobile et effacement à distance, données limitées au nécessaire | 0,5 |
| b-4 | Segmentation : automatismes, pesée et gestion séparés dans chaque silo et au siège, prestataire limité aux automates du site, postes non maintenus isolés ; prise en compte de la contrainte de la moisson | 0,5 |

**Réponse attendue**

*3.4 a) – La politique de cybersécurité d'ORGELANDE*

Une **politique de cybersécurité** (politique de sécurité du système d'information) est le document de référence, approuvé par la direction, qui fixe les **objectifs** de sécurité — confidentialité, intégrité, disponibilité et traçabilité de l'information —, le **périmètre**, les **principes**, l'**organisation** et les responsabilités, les **règles** et le **dispositif de contrôle** ; elle est déclinée en une charte opposable aux utilisateurs et en procédures. **Fondée sur l'analyse des risques**, elle consacre les moyens aux scénarios les plus vraisemblables et les plus graves, plutôt qu'à une liste uniforme de mesures (F12 § 1). Pour ORGELANDE, l'objectif dominant est la **disponibilité** de la collecte en moisson et la **sécurité des installations**, puis la **confidentialité** des données des adhérents et la **traçabilité** des accès des prestataires (a-1).

**Trois risques évalués** avec l'échelle de l'annexe 3.4 B (a-2) :

| Risque | Vraisemblance | Gravité | Prioritaire ? |
|---|---|---|---|
| **Rançongiciel qui chiffre le PGI et ses sauvegardes en moisson**, entré par un accès de prestataire ou un courriel piégé et propagé par le réseau | **3** : scénario survenu chez la coopérative voisine en juillet 2027 ; vulnérabilités connues et non traitées (compte d'administrateur commun de l'éditeur, accès permanent du prestataire, réseau des silos relié sans séparation au réseau de gestion, sauvegardes dans la même salle, jamais restaurées, six mots de passe livrés en avril 2028) | **4** : arrêt de la collecte pendant plus de deux jours en moisson, sans copie de secours pour redémarrer | oui |
| **Prise de contrôle à distance des automatismes de ventilation ou de séchage** par un tiers qui utilise l'identifiant du prestataire | **3** : identifiant unique pour les 62 sites, inchangé depuis 2015, accès permanent, aucune trace des connexions ; aucun incident constaté, mais l'accès d'un prestataire a servi d'entrée chez la voisine | **4** : atteinte possible à la sécurité des personnes (incendie de séchoir) et grain déclassé | oui |
| **Divulgation des données des adhérents après la perte ou le vol d'une tablette** | **4** : une dizaine de tablettes perdues ou volées au cours de l'année | **3** : chaque tablette porte les fiches, les parcelles et les contrats de plusieurs dizaines d'adhérents ; tablettes non chiffrées, sans code ni effacement à distance | oui |

Les trois risques sont prioritaires ; les deux premiers, de gravité critique, appellent les mesures les plus rapides ; le troisième, le plus fréquent, se traite à faible coût.

**Principes** (a-3), chacun justifié :
1. *La sécurité sert la collecte* : aucune mesure ne doit arrêter la collecte en moisson ; les automatismes continuent de fonctionner et d'alerter même si la liaison est coupée (contrainte de M. LANGERAC, séchoir du secteur est) ; les changements se déploient hors moisson.
2. *Une personne, un compte* : comptes nominatifs et droits limités au besoin pour tous, salariés, saisonniers et prestataires (mot de passe unique des ponts-bascules, comptes communs de l'éditeur et du prestataire).
3. *Aucun accès sans trace* : tout accès à distance, en particulier d'un prestataire, est autorisé, limité dans le temps et enregistré (aucune trace aujourd'hui).
4. *Cloisonner* : séparer les automatismes, la pesée et la gestion, pour qu'une attaque ne se propage pas d'un silo au PGI (réseau relié sans séparation).
5. *Pouvoir repartir* : sauvegardes hors ligne et hors du siège, restaurations essayées régulièrement (sauvegardes dans la même salle, jamais restaurées).
6. *Protéger les données des adhérents* conformément aux principes du RGPD (annexe 3.6), y compris sur les tablettes.
7. *Former chacun* : sensibilisation annuelle de tous, saisonniers compris (aucune depuis 2019, courriels piégés).

**Périmètre** (a-3) : le **siège** (PGI, sauvegardes, messagerie, extranet) ; les **62 silos**, y compris l'informatique industrielle (automates, sondes, séchoirs) et les postes de pesée et d'analyse ; les **120 itinérants** et leurs tablettes ; les **18 magasins** ; les **prestataires** qui accèdent au SI (MOISSANDRE Logiciels, BRUNAVENT Automatismes, agence web de l'extranet) ; toutes les personnes, y compris les **150 saisonniers**.

**Engagements** (a-4) :
- *Le conseil d'administration* approuve la politique en janvier 2029 et en reçoit un bilan chaque année.
- *La directrice générale* la porte, arbitre les moyens et fait de la sécurité un sujet du comité de direction ; elle veille à ce que le responsable de la sécurité dispose du temps et de l'autorité nécessaires.
- *Le responsable de la sécurité* tient l'analyse des risques, pilote le plan d'action, organise la sensibilisation, gère les incidents et rend compte.
- *La DSI* met en œuvre les règles : comptes nominatifs, sauvegardes hors ligne, cloisonnement, accès des prestataires.
- *Les responsables de site* veillent aux comptes nominatifs des agents et des saisonniers, signalent tout incident et vérifient chaque semaine la remontée des alarmes.
- *Les itinérants* verrouillent leur tablette, signalent sans délai toute perte et toute demande suspecte.
- *Les prestataires* s'engagent à n'utiliser que des comptes nominatifs, à se connecter à la demande, à accepter l'enregistrement de leurs accès et à signaler tout incident ; ces engagements sont repris dans leurs contrats.
- *Revue* : bilan annuel des incidents et des indicateurs, mise à jour de l'analyse des risques après tout incident majeur.

Les **référentiels** structurent la politique sans viser de reconnaissance formelle : ISO/IEC 27001:2022, norme d'exigences, pour la logique d'appréciation des risques, d'engagement de la direction et d'amélioration continue ; le guide d'hygiène informatique de l'ANSSI (2017), guide de bonnes pratiques, pour les mesures de base ; EBIOS Risk Manager (version 1.5), méthode, pour les scénarios qui passent par l'écosystème des prestataires.

*3.4 b) – L'architecture de confiance*

L'**architecture de confiance** organise l'accès au SI de sorte qu'aucune confiance ne soit accordée **par défaut**, du seul fait d'être sur le réseau ou d'être un prestataire habituel : chaque accès est accordé à une **identité vérifiée**, pour une **ressource précise**, dans un **contexte contrôlé**, avec le **moindre privilège**, et il est **tracé**. Le modèle **Zero Trust** (« ne jamais faire confiance, toujours vérifier ») en est le cadre de référence : c'est un **modèle d'architecture**, qui se construit progressivement en complément de la défense en profondeur, **pas un produit** que l'on achète. Il repose sur trois piliers : **authentification**, **chiffrement**, **segmentation** (b-1).

| Pilier | Accès à distance aux automatismes (BRUNAVENT Automatismes) et au PGI (MOISSANDRE Logiciels) | Tablettes des itinérants |
|---|---|---|
| **Authentification** (b-2) | un compte nominatif par technicien ou consultant, à la place de l'identifiant unique des 62 sites et du compte d'administrateur commun ; authentification multifacteur ; accès ouvert **à la demande**, pour une durée limitée, après accord de la DSI ou du responsable de site (procédure d'urgence prévue pour la nuit) ; passage obligatoire par un **point d'entrée unique** au siège, qui enregistre les sessions ; la surveillance des alarmes reste permanente, mais la prise en main des automates n'est ouverte que sur demande | code de verrouillage obligatoire ; authentification multifacteur pour la messagerie et le module mobile du PGI (la tablette enrôlée comme facteur de possession, avec un code ou une empreinte) ; accès refusé à une tablette non enrôlée ou non à jour |
| **Chiffrement** (b-3) | échanges chiffrés entre le prestataire et le point d'entrée, puis entre le point d'entrée et les sites, et entre les sites et le siège | stockage chiffré, indispensable puisque le module mobile garde les données hors connexion ; échanges chiffrés ; gestion de flotte mobile qui impose ces règles et permet d'**effacer à distance** une tablette perdue ; données limitées aux adhérents suivis par l'itinérant |
| **Segmentation** (b-4) | dans chaque silo, trois zones séparées : automatismes, pesée et analyse, bureautique ; seuls les flux nécessaires sont autorisés (pesée vers le PGI) ; le technicien du prestataire n'atteint que les automates du site concerné, jamais le réseau de gestion ni le PGI ; les postes des ponts-bascules non maintenus sont isolés dans leur zone, sans accès à internet, en attendant la version de 2030 ; au siège, le PGI et les sauvegardes sont dans des zones distinctes | la tablette n'accède qu'au module mobile et à la messagerie, par le point d'entrée, jamais aux réseaux des silos |

**La contrainte de la moisson** (b-4) : les automatismes fonctionnent de façon autonome et alertent localement si la liaison est coupée, avec un second canal de transmission des alarmes ; les changements (comptes nominatifs, cloisonnement) se déploient entre septembre et mai ; une procédure d'accès d'urgence, tracée, évite qu'une règle de sécurité bloque une intervention nécessaire sur un séchoir. Cette architecture répond directement aux trois risques prioritaires : elle ferme les portes d'entrée (comptes communs, accès permanent), elle empêche la propagation d'un silo au PGI, et elle rend une tablette perdue inexploitable.

**Réponses tolérées**
- Autres risques évalués à partir de l'annexe (mot de passe partagé des ponts-bascules, sauvegardes inutilisables après un sinistre de la salle informatique), si la vraisemblance et la gravité sont justifiées par l'échelle.
- Vraisemblance de 2 pour la prise de contrôle des automatismes (aucun incident constaté dans la coopérative), si elle est justifiée : le risque n'est alors pas prioritaire selon la règle de l'annexe, mais sa gravité critique justifie de le traiter.
- Engagements présentés sous forme de tableau (acteur, engagement) ; mention d'un comité de sécurité.
- Mention du rattachement du responsable de la sécurité à la direction générale pour garantir son indépendance vis-à-vis de la DSI, sans développement.
- Pour les postes de saisonniers : badge nominatif ou code personnel plutôt qu'une authentification multifacteur, justifié par la contrainte de la moisson.
- Mention de la signature électronique ou des certificats pour authentifier les équipements, en principe.

**Erreurs fréquentes**
- *Politique réduite à une liste de mesures techniques*, sans analyse des risques, sans périmètre ni engagements (`JUR-S01`, `JUR-T03`).
- *Politique de sécurité confondue avec la charte informatique* (`ET-27`).
- *Échelle de l'annexe ignorée*, ou niveaux attribués sans les justifier par les faits (`JUR-T08`).
- *Zero Trust présenté comme un produit* (`JUR-S03`, `ET-04`) ; *norme, référentiel et solution confondus* (`JUR-S06`, `ET-01`).
- *Authentification multifacteur confondue avec un mot de passe complexe* (`ET-28`) ; *gestion de flotte mobile sans précision* (`ET-13`).
- *Paramétrage d'équipements ou produits nommés* (`JUR-T12`) ; *mesures qui arrêteraient la collecte en moisson*, contraires à l'annexe.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle ; acteurs | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | norme d'exigences fondée sur l'appréciation des risques, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Guide d'hygiène informatique | 42 mesures de base, guide de bonnes pratiques | `guide_hygiene_anssi_2017` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | méthode d'appréciation des risques, cinq ateliers, scénarios par l'écosystème | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| Architecture de confiance | Zero Trust comme cadre, authentification multifacteur, chiffrement, micro-segmentation, gestion de flotte mobile | F12 § 3 | notion de cours |
| RGPD | sécurité des données des adhérents | `rgpd` | applicable depuis le 25/05/2018 |

---

### 3.5 – La gouvernance responsable du système d'information et la mesure de son impact environnemental (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » ; `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'empreinte, aucun chiffrage ; aucun chiffre d'étude nationale sur l'empreinte du numérique ; aucun cadre de durabilité appliqué à ORGELANDE ; ni écoconception détaillée des services, ni stratégie complète de SI responsable ; RGESN et AI Act en principe, sans classement de l'outil.

**Annexes mobilisées** : annexe 3.5 (note de la responsable de la responsabilité sociétale, demande de la commission « adhérents »), annexe 3.6 (RGESN, AI Act, RGPD) et annexe 1.1 (plan « ORGELANDE 2032 », 4 200 adhérents, extranet utilisé par 55 % d'entre eux, 120 tablettes, outil de préconisation acquis en 2026, salle informatique du siège).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI orientée RSE définie (inclusion, éthique et sobriété intégrées aux instances, aux décisions et au pilotage du SI, et non ajoutées en marge) ; instances et acteurs proposés pour ORGELANDE, dont la place des adhérents | 0,5 |
| a-2 | Une mesure d'inclusion justifiée par l'annexe (45 % de non-utilisateurs et leurs raisons, zones mal couvertes, suppression envisagée du courrier, extranet peu accessible) | 0,5 |
| a-3 | Une mesure d'éthique justifiée par l'annexe (préconisations non expliquées, outil présenté comme fondé sur l'IA, soupçon de conflit d'intérêts) ; AI Act en principe | 0,5 |
| a-4 | Une mesure de sobriété justifiée par l'annexe (images conservées sans limite, tablettes renouvelées tous les trois ans, équipements allumés) ; sobriété distinguée de la seule économie d'énergie | 0,5 |
| b-1 | Démarche de mesure (périmètre et cycle de vie, inventaire et données d'activité, méthode et facteurs d'émission, mesure de référence, suivi) et outils (bilan carbone du SI par scopes, analyse du cycle de vie, sous-compteurs, EcoIndex), avec leurs limites | 0,5 |
| b-2 | Trois indicateurs complets (formule, source, fréquence, cible, axe), reliés aux constats de l'annexe | 1 |

**Réponse attendue**

*3.5 a) – Une gouvernance du SI orientée vers la responsabilité sociétale*

Une **gouvernance du SI orientée RSE** intègre trois exigences dans la façon dont le SI est orienté, arbitré et piloté : l'**inclusion** (aucun utilisateur, ici aucun adhérent, laissé de côté par le numérique), l'**éthique** (usage loyal, transparent et explicable des données et des algorithmes) et la **sobriété** (n'équiper, ne stocker et ne calculer qu'à la mesure du besoin). Elle se traduit par des instances, des critères de décision et des indicateurs, et non par une action isolée ajoutée en marge du SI (F14 § 0) (a-1).

**Instances et acteurs** (a-1) : un **comité numérique responsable**, présidé par la directrice générale, réunissant la responsable de la responsabilité sociétale, le DSI, le responsable de la sécurité, les directions de la collecte, agronomique et des approvisionnements, et **un membre de la commission « adhérents »**, pour que les adhérents participent aux décisions qui les concernent ; il fixe les règles (charte du numérique responsable), examine les projets du SI selon des critères d'inclusion, d'éthique et de sobriété, suit les indicateurs et rend compte chaque année à la commission « adhérents » et au conseil d'administration, qui porte l'objectif n° 4 d'« ORGELANDE 2032 ». La responsable de la responsabilité sociétale anime la démarche ; la DSI fournit les données et met en œuvre ; les techniciens-conseil relaient auprès des adhérents.

| Mesure | Contenu | Faits de l'annexe 3.5 qui la justifient |
|---|---|---|
| **Inclusion** (a-2) | garantir à chaque adhérent un canal adapté : maintien du relevé papier pour ceux qui le demandent, au lieu de sa suppression générale en 2029 ; avis d'apport par message court sur un téléphone simple ; accompagnement à l'extranet dans les magasins et les silos et par les techniciens-conseil ; extranet utilisable sur téléphone, avec une faible connexion et sur des équipements anciens (principe du RGESN), plus lisible (caractères, contrastes) | 45 % de non-utilisateurs, soit environ 1 900 adhérents ; 35 % le trouvent trop compliqué, 30 % n'ont pas d'équipement adapté, 25 % manquent de réseau ; environ 30 % des exploitations mal couvertes ; extranet qui ne s'affiche bien que sur ordinateur ; « que la coopérative n'oublie aucun adhérent » |
| **Éthique** (a-3) | rendre les préconisations explicables : chaque préconisation est accompagnée des données utilisées et des principaux facteurs qui l'expliquent, et validée par le technicien-conseil, qui en répond devant l'adhérent ; exiger de l'éditeur la documentation des données et de la méthode de son outil ; former les techniciens-conseil à la maîtrise de l'IA (obligation en vigueur depuis le 2 février 2025, AI Act en principe, annexe 3.6) ; traiter le soupçon de conflit d'intérêts en vérifiant que les objectifs des techniciens-conseil ne dépendent pas des volumes d'engrais vendus et en le disant aux adhérents | préconisations envoyées sans explication ; outil présenté comme « fondé sur l'intelligence artificielle » sans données ni méthode connues ; techniciens non formés ; « Personne n'a su me dire pourquoi. Et c'est la coopérative qui me vend l'engrais. » ; « que l'on nous explique les conseils que l'on nous donne » |
| **Sobriété** (a-4) | ne stocker que ce qui sert : fixer, par décision du comité, une règle interne de conservation des images satellitaires (haute définition limitée à la période d'usage, puis résolution réduite ou suppression), supprimer les images rendues inutilisables par les nuages, éviter les copies inutiles ; allonger la durée de vie des tablettes à cinq ans et les remplacer selon leur état, les anciennes étant réemployées ou reconditionnées plutôt que jetées ; éteindre les postes des silos hors campagne et les serveurs sans usage | images conservées en haute définition sans limite, nuageuses comprises, copiées deux fois, volume quadruplé en deux ans ; 120 tablettes renouvelées ensemble tous les trois ans quel que soit leur état, anciennes rangées ou jetées ; postes des silos et anciens serveurs allumés toute l'année |

La sobriété ne se réduit pas à une économie d'énergie : elle interroge d'abord le **besoin** (faut-il garder toutes les images en haute définition ? remplacer une tablette qui fonctionne ?), ce qui réduit aussi la fabrication d'équipements et le stockage.

*3.5 b) – La mesure de l'impact environnemental du SI*

**Démarche** (b-1) :
1. *Définir l'objectif et le périmètre* : répondre à la question de la commission, « ce que pèse notre numérique » ; périmètre complet — terminaux (tablettes, postes du siège, des magasins et des silos), salle informatique (serveurs, stockage, climatisation), liaisons, services numériques achetés (outil de préconisation, stockage des images, extranet) ; sur tout le **cycle de vie** (fabrication, usage, fin de vie) et sur plusieurs critères (émissions de gaz à effet de serre, énergie, ressources, déchets).
2. *Inventorier et collecter les données d'activité* : compléter l'inventaire du parc (date d'achat inconnue pour environ 40 % des postes) ; installer un sous-compteur sur la salle informatique, qui n'en a pas ; relever les consommations des sites ; mesurer les volumes stockés ; demander aux prestataires leurs données environnementales.
3. *Choisir la méthode et les facteurs d'émission* : bilan des émissions du SI par **scopes** (scope 2 pour l'électricité consommée, scope 3 pour la fabrication des équipements achetés et les services numériques achetés), selon le GHG Protocol ou la méthode Bilan Carbone, avec des facteurs d'émission issus d'une base reconnue ; **analyse du cycle de vie**, en principe, pour comparer deux choix, par exemple prolonger les tablettes ou les remplacer.
4. *Établir une mesure de référence* sur l'exercice 2028-2029, puisqu'aucun chiffre n'existe, fixer une trajectoire, puis suivre les indicateurs dans le tableau de bord du SI (axe environnemental) et en rendre compte chaque année à la commission « adhérents » et au conseil.

**Outils et limites** (b-1) : sous-compteurs et relevés d'énergie ; inventaire du parc ; outil de bilan des émissions ; **EcoIndex**, qui note de A à G une page web (l'extranet obtient F) d'après sa complexité, son poids et le nombre de requêtes : utile pour suivre les pages de l'extranet, mais indicateur relatif, qui n'est pas une analyse du cycle de vie. Les mesures restent incertaines (facteurs d'émission moyens, données des prestataires) ; une mesure limitée à l'électricité oublierait la fabrication des équipements, souvent prépondérante pour les terminaux.

**Trois indicateurs** (b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du SI | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements achetés dans l'année (scope 3), de l'électricité consommée par la salle informatique, les sites et les équipements (scope 2) et des services numériques achetés (scope 3), chaque donnée d'activité étant multipliée par son facteur d'émission | inventaire du parc et factures d'achat, sous-compteur de la salle informatique et factures d'électricité, données des prestataires, facteurs d'émission de la méthode retenue | annuelle | mesure de référence sur l'exercice 2028-2029, puis baisse d'au moins 20 % d'ici l'exercice 2031-2032 | environnement |
| Durée de vie moyenne des tablettes | somme des durées d'utilisation des tablettes retirées du parc dans l'année / nombre de tablettes retirées | inventaire du parc (dates de mise en service et de retrait) | annuelle | au moins 5 ans, contre 3 ans aujourd'hui | environnement |
| Part des images satellitaires conservées en haute définition au-delà de la durée fixée | volume des images en haute définition plus anciennes que la durée de conservation fixée par le comité / volume total des images stockées | état des volumes du stockage des images | trimestrielle | 0 % à la fin de 2029 | environnement |

**Réponses tolérées**
- Instances différentes, si l'inclusion, l'éthique et la sobriété entrent dans les décisions du SI et si les adhérents y ont une place (par exemple, un rôle confié directement à la commission « adhérents »).
- Autres mesures justes : formation des adhérents au numérique par des journées en magasin ; accessibilité de l'extranet évaluée par un référentiel d'accessibilité ; transparence sur les données utilisées par l'outil dans l'extranet ; mise en veille automatique des équipements ; climatisation de la salle informatique moins froide, présentée comme un complément et non comme la seule mesure de sobriété.
- Autres indicateurs complets : consommation électrique mensuelle de la salle informatique (sous-compteur, baisse de 20 % par rapport à la mesure de référence) ; indicateur d'efficacité énergétique de la salle informatique (énergie totale / énergie des équipements informatiques) une fois le sous-compteur installé ; part des tablettes retirées réemployées ou reconditionnées ; note EcoIndex des pages les plus consultées de l'extranet (cible C) ; part des adhérents non utilisateurs de l'extranet qui disposent d'un canal adapté (axe social).
- Cible exprimée autrement (trajectoire annuelle), si elle est datée et cohérente avec l'absence de mesure de référence.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* (`ET-12`) ; *empreinte limitée à l'électricité* (`ET-38`).
- *IA présentée comme infaillible*, ou préconisations acceptées sans explication ni validation humaine (`ET-19`) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09`).
- *Indicateurs génériques ou incomplets* (sans formule, source, fréquence, cible ou axe) (`ET-18`) ; *chiffres nationaux d'empreinte cités sans source datée*.
- *Inclusion réduite à la dématérialisation*, ou suppression du papier proposée sans solution pour les adhérents non équipés (`JUR-T08`).
- *Durabilité traitée comme un ajout marginal*, sans instance ni critère de décision (`JUR-T11`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance du SI orientée RSE | comité numérique responsable, inclusion, éthique, sobriété, intégration au pilotage | F14 § 0 et § 3 | notion de cours |
| RGESN | service utilisable sur des équipements anciens et avec une faible connexion | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| AI Act | approche par les risques, maîtrise de l'IA du personnel depuis le 02/02/2025 | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |
| Explicabilité et validation humaine | risques de l'IA, gouvernance | F13 § 3 et § 4 | notion de cours |
| Mesure de l'empreinte | scopes 1, 2 et 3 ; bilan des émissions ; analyse du cycle de vie ; EcoIndex | `ghg_protocol`, `methode_bilan_carbone`, `ecoindex` ; F14 § 4 | en vigueur |
