# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 150 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, définition, types, démarche, techniques et livrables de l'audit du SI ; § 7, pièges), F11 registres distribués (§ 1, principes et distinction avec une base de données ; § 2.2 et § 2.3, grille d'opportunité et limites ; § 3.4, ISO 22739 ; § 6, pièges), F02 gouvernance et référentiels (§ 1, norme, référentiel, méthode, texte réglementaire, solution), F04 contrats (§ 4, réversibilité et audit), F12 sécurité et résilience (§ 1, CID, politique de sécurité et acteurs ; § 2, référentiels ; § 3, authentification à deux facteurs ; § 4, continuité, mode dégradé et retour à la normale ; § 5, incidents ; § 10, pièges), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F14 numérique responsable (§ 0, gouvernance orientée RSE ; § 2, RGESN ; § 3, Green IT et sobriété ; § 5, mutualisation et achats ; § 8, pièges), F15 RGPD opérationnel (§ 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit du système d'information des publics | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 2,5 |
| 3.2 Le registre des prêts entre muséums | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) | 1 |
| 3.3 Les référentiels de la sécurité et la demande de la métropole | `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3,5 |
| 3.4 La politique de sécurité et les systèmes critiques du muséum | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3,5 |
| 3.5 Un numérique inclusif, éthique et sobre | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (conduite d'une mission d'audit du SI, fonctionnement d'un registre distribué, cadres de la sécurité et système de management de la sécurité de l'information, politique de sécurité intégrant la résilience et les systèmes critiques, gouvernance orientée RSE et Green IT : items 3.1 a-1, 3.2 a-1 en partie, 3.3 a-1, 3.4 a-1, 3.5 a-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 11,5 points, soit plus de 80 %. Durée conseillée : 14 points × 4,5 minutes, soit environ 1 h 03.

---

### 3.1 – L'audit du système d'information des publics (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » (lettre de mission, phases, évaluation des risques, techniques d'investigation, restitution ; zones de risque, livrables, indépendance de l'auditeur). Limites : aucun constat d'audit ni note de synthèse à rédiger ; aucune exécution de test technique ; aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable ou budgétaire ; la billetterie souscrite par la direction des publics est ici un défaut de gouvernance à auditer, non une relation entre le service du numérique et les directions à organiser (dossier 1).

**Annexes mobilisées** : annexe 3.1 (délibération du jeudi 22 mars 2029, trois questions des membres, rapport attendu le jeudi 29 novembre 2029 ; environ 31 000 commandes en ligne au premier trimestre 2029, 140 commandes payées sans billet et 60 billets sans paiement, outils reliés par un export mensuel ; billets du planétarium vendus à la caisse de la boutique et ressaisis le lundi, 35 séances survendues en 2028 ; 48 réclamations d'enseignants, 19 réservations introuvables et 29 confirmations non reçues ; billetterie souscrite en 2023 par acceptation des conditions générales, sans clause de réversibilité ni engagement de disponibilité ; 92 comptes nominatifs pour 58 agents et une quinzaine de vacataires, jamais revus ; un compte commun par caisse, mot de passe inchangé depuis 2023, remboursements possibles ; données conservées depuis mars 2023 sans durée, billetterie absente du registre des activités de traitement ; auditrice interne de la métropole, cabinet, M. DERSANVAL, Mme BRISSAUDEL) et annexe 1.1 (billetterie et réservation des groupes en mode SaaS souscrites en 2023 par la direction des publics ; caisse de la boutique gérée par le service du numérique ; 380 000 entrées, 110 000 spectateurs du planétarium, 9 500 titulaires du pass ; dépenses du SI d'environ 1,2 M€ ; service du numérique rattaché à l'administrateur (l'administratrice) général(e)).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Conduite d'une mission d'audit du SI présentée : examen indépendant au regard d'un référentiel, distinct de l'audit légal ; lettre de mission (mandant, objectifs, périmètre, référentiel, équipe, calendrier, livrables) ; phases (cadrage, prise de connaissance, évaluation des risques, programme de travail, collecte et évaluation, restitution contradictoire, suivi) ; évaluation des risques qui oriente les travaux ; techniques d'investigation (entretiens, revue documentaire, observation, suivi d'une opération de bout en bout, sondage sur échantillon, rapprochement de données fournies) | 0,5 |
| a-2 | Zone de risque de performance rattachée aux constats (écarts entre commandes et paiements, séances survendues, réservations perdues et confirmations non reçues : fiabilité des ventes et des réservations) et technique adaptée (rapprochement des commandes et des versements sur un échantillon, suivi de bout en bout d'une vente à la caisse de la boutique et d'une réservation de groupe) | 0,5 |
| a-3 | Zone de risque de conformité rattachée aux constats (données conservées sans durée, billetterie absente du registre, comptes non revus et comptes communs aux caisses) et technique adaptée (revue du registre et des durées de conservation, analyse de la liste des comptes rapprochée de la liste des agents et des vacataires, observation des caisses) | 0,5 |
| a-4 | Zone de risque de gouvernance rattachée aux constats (outil souscrit par une direction, sans le service du numérique, sans réversibilité ni engagement de disponibilité, responsabilités non définies) et technique adaptée (revue des conditions générales et du processus de souscription, entretiens avec la direction des publics, le service du numérique et l'éditeur) | 0,5 |
| a-5 | Livrables (lettre de mission, programme de travail, constats validés contradictoirement, rapport hiérarchisé, note de synthèse au conseil du 29 novembre, plan d'action et suivi) et choix argumenté de l'auditeur au regard de l'indépendance : M. DERSANVAL écarté (il s'auditerait lui-même : caisses, réseau, comptes, et il relève de l'administrateur (l'administratrice) général(e), qui dirige aussi l'administration) ; auditrice interne de la métropole retenue (extérieure à l'établissement et aux outils, compétente, calendrier compatible en dehors des vacances de la Toussaint, sans coût), ou cabinet si l'argument est l'indépendance vis-à-vis du membre majoritaire | 0,5 |

**Réponse attendue**

**La conduite d'une mission d'audit du système d'information** (a-1). L'**audit du SI** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel fixé à l'avance (règles internes, contrat, règlement, référentiel de gouvernance), la performance, la conformité, la sécurité et la gouvernance d'un système d'information, à partir de preuves, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). Il ne se confond pas avec l'audit légal des comptes : le conseil d'administration ne demande pas d'opinion sur des comptes, mais une réponse à trois questions sur les outils des publics. Sa conduite suit une démarche (F10 § 1.2) :
- la **lettre de mission** fixe le mandant, les objectifs, le périmètre, le référentiel, l'équipe, le calendrier, les livrables et les conditions d'accès aux personnes, aux documents et aux données ;
- les **phases** : cadrage ; prise de connaissance (outils, flux, contrats, organisation, incidents) ; **évaluation des risques**, qui classe les zones à examiner selon leur probabilité et leur impact et concentre le temps d'audit sur les plus exposées ; programme de travail (points de contrôle) ; collecte des preuves et évaluation des contrôles (existent-ils, sont-ils appliqués ?) ; restitution ; suivi ;
- les **techniques d'investigation** : entretiens, revue documentaire (contrats, procédures, registre), observation sur place, suivi d'une opération de bout en bout, sondage sur un échantillon, rapprochement de données extraites des outils par les audités, sans aucun test technique ;
- la **restitution** : constats validés contradictoirement avec les audités, rapport, note de synthèse au mandant, plan d'action suivi.

**Trois zones de risque et une technique par zone** (a-2, a-3, a-4)

| Zone de risque (question du conseil) | Risque formulé à partir des constats | Technique d'investigation | Ce que l'auditeur cherche |
|---|---|---|---|
| **Performance** : acheter et réserver sans incident, et encaisser ce qui est vendu (Mme PERDILLAC) (a-2) | ventes et réservations non fiables : 140 commandes payées sans billet et 60 billets sans paiement au premier trimestre 2029 (moins de 1 % de 31 000 commandes, mais inexpliqués) ; 35 séances survendues en 2028 parce que les ventes de la boutique sont ressaisies le lundi ; 19 réservations de groupes introuvables et 29 confirmations non reçues | **rapprochement** des commandes de la billetterie et des versements du prestataire de paiement sur un échantillon de journées, puis **suivi de bout en bout** d'une vente de séance à la caisse de la boutique et d'une réservation de groupe, de la demande à la confirmation | la cause des écarts (export mensuel, commandes interrompues, remboursements), l'absence de mise à jour en temps réel des places, le point où se perdent les réservations |
| **Conformité** : données protégées et conservées comme il convient (représentant de l'université) (a-3) | données des acheteurs, des titulaires du pass et des enseignants conservées sans durée depuis mars 2023 ; billetterie absente du registre des activités de traitement ; 92 comptes pour environ 73 personnes, jamais revus ; comptes communs aux cinq caisses, sans traçabilité des remboursements | **revue documentaire** du registre et des règles de conservation, **analyse de la liste des comptes** de la billetterie rapprochée de la liste des agents et des vacataires, **observation** des caisses un week-end | l'écart entre la règle (finalités, durées, sécurité, registre) et la pratique ; les comptes d'anciens agents ; l'impossibilité d'imputer une vente ou un remboursement à une personne |
| **Gouvernance** : qui a choisi, qui répond, qui contrôle (représentant du département) (a-4) | outil souscrit en 2023 par la direction des publics seule, par acceptation en ligne de conditions générales : aucune clause de réversibilité, aucun engagement de disponibilité ; service du numérique sans le contrat ; aucun responsable désigné de l'outil ni des accès | **revue des conditions générales** et du processus de souscription, **entretiens** avec Mme BRISSAUDEL, M. DERSANVAL, la personne chargée de la protection des données et l'éditeur | qui décide d'un outil des publics, qui en est propriétaire, qui suit l'éditeur ; ce qui se passerait en cas de changement d'éditeur (F04 § 4) |

L'audit constate et apprécie ; il ne corrige pas lui-même les écarts ni ne reconstruit l'organisation, qui relèvent de la directrice.

**Livrables** (a-5) : lettre de mission signée par la directrice, sur mandat du conseil ; programme de travail ; constats validés contradictoirement avec la direction des publics, le service du numérique et l'administration ; rapport avec des recommandations hiérarchisées (priorité, responsable, échéance) ; note de synthèse présentée au conseil le jeudi 29 novembre 2029 ; plan d'action arrêté par la directrice, puis point de suivi au conseil six mois plus tard.

**Qui conduit l'audit ?** (a-5)

| Critère | M. DERSANVAL et son équipe | Mme MORFRESNE, auditrice interne de la métropole | Cabinet spécialisé |
|---|---|---|---|
| Indépendance | nulle : le service gère la caisse de la boutique, le réseau et les postes, et relève de l'administrateur (l'administratrice) général(e), qui dirige aussi l'administration où se font les rapprochements ; il jugerait ses propres pratiques | extérieure à l'établissement ; son service n'a ni choisi ni exploité les outils ; elle intervient à la demande du conseil d'administration, mandant de l'audit | extérieur à l'établissement et à ses membres |
| Compétences | connaît les outils, pas l'audit | audits des SI de la métropole ; doit s'approprier les métiers des publics | spécialisé dans l'audit des SI |
| Calendrier et charge | — | 25 jours de septembre à mi-novembre : rapport avant le 29 novembre, travaux sur le terrain hors vacances de la Toussaint | 20 jours à partir de septembre |
| Coût | aucun coût externe | aucun coût pour le Muséum | 30 k€, environ 2,5 % des dépenses annuelles du SI |

**Recommandation** : confier l'audit à **Mme MORFRESNE**, dont l'indépendance tient à sa position extérieure aux services audités et à un mandat donné par le conseil ; lui rapporter directement, avec la directrice, et non par l'administrateur (l'administratrice) général(e), responsable du service du numérique et de l'administration. M. DERSANVAL et Mme BRISSAUDEL sont des **audités** et des personnes ressources (extractions, accès), non des auditeurs. Le planning évite les vacances de la Toussaint, comme le demande la directrice des publics.

**Réponses tolérées**
- Choix du cabinet, s'il est argumenté par l'indépendance vis-à-vis de la métropole, membre majoritaire dont la vice-présidente préside le conseil, ou par une spécialisation nécessaire sur les échanges entre la billetterie et le prestataire de paiement.
- Mission conjointe (auditrice interne pilote, cabinet en appui sur un point), si l'indépendance et la charge sont discutées.
- Autres techniques d'investigation adaptées (questionnaire aux enseignants, examen des réclamations, entretien avec l'éditeur), si chacune est reliée à une zone de risque.
- Présentation en tableau ou en texte rédigé.

**Erreurs fréquentes**
- *Audit du SI confondu avec l'audit légal des comptes*, ou rapprochement des ventes traité comme un contrôle comptable, avec écritures ou norme d'audit (`ET-34`, `JUR-T07`).
- *Démarche récitée sans application* : phases et techniques sans lien avec les constats (`JUR-T01`, `JUR-T08`).
- *Méthodologie incomplète* : livrables, calendrier ou restitution oubliés (`JUR-A01`, F10 § 7).
- *Technique d'investigation remplacée par un test technique* sur la billetterie : hors programme (F10 § 7).
- *Choix de l'auditeur non argumenté par l'indépendance*, ou M. DERSANVAL retenu parce qu'il « connaît les outils ».
- *Recommandations de réorganisation rédigées à la place de l'audit* : la question demande d'organiser la mission (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, démarche, techniques, livrables, indépendance | F10 § 1.1, § 1.2 et § 7 | notion de cours |
| Réversibilité, engagements de service | principes contractuels | F04 § 4 | notion de cours |
| RGPD | critère de conformité, en principe | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.2 – Le registre des prêts entre muséums (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » (registre partagé et synchronisé, nœuds, blocs chaînés par des empreintes, consensus, signature, registre à permission ; distinction avec une base de données commune ou distribuée). Limites : aucun développement ; aucun jeton ni aucune monnaie numérique ; aucune règle du code du patrimoine ; aucune valeur ni alternative chiffrée d'un projet.

**Annexes mobilisées** : annexe 3.2 (réseau SYLVALIA de douze muséums ; litige de 2027 sur deux constats d'état de départ différents ; douze nœuds admis par l'assemblée, copie complète ; inscriptions : numéro d'inventaire, muséums, dates, empreintes des documents, documents conservés par chaque muséum, aucun nom de personne ; double signature du prêteur et de l'emprunteur ; blocs chaque nuit, empreinte du bloc précédent, vérification par au moins sept nœuds sur douze ; correction par une nouvelle inscription ; 4 k€ par an ; 25 prêts sortants et 10 prêts entrants en 2028 ; question de la directrice), annexe 3.6 (ISO 22739:2024) et annexe 1.1 (recherche et sciences participatives avec les réseaux de muséums).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Fonctionnement expliqué et appliqué : registre répliqué dans douze nœuds tenus par les membres ; inscriptions signées par le prêteur et l'emprunteur ; blocs chaînés par l'empreinte du bloc précédent ; empreinte d'un document, qui prouve qu'il n'a pas changé sans le révéler ; consensus (vérification par au moins sept nœuds sur douze) ; permission (membres admis par l'assemblée) ; ISO 22739 présentée comme un vocabulaire | 0,5 |
| a-2 | Différence avec une base de données commune : une base, même partagée, dépend d'un administrateur (le muséum du secrétariat) qui peut modifier ou supprimer ; le registre organise la confiance entre muséums égaux sans administrateur unique, rend toute modification visible et donne à chaque membre la même preuve (litige de 2027) ; nuance : il prouve l'intégrité des documents et la date, pas l'exactitude d'un constat d'état ; une base commune suffirait si tous font confiance au secrétariat | 0,5 |

**Réponse attendue**

**Le fonctionnement du registre proposé** (a-1). Un **registre distribué** est un ensemble d'enregistrements **répliqué** entre plusieurs participants, les **nœuds**, et mis à jour selon une règle commune, le **consensus**, sans administrateur unique ; une chaîne de blocs en est une forme où les enregistrements sont regroupés en blocs chaînés (F11 § 1). Appliqué à la proposition de SYLVALIA :
- **nœuds** : les douze muséums tiennent chacun un nœud et une copie complète du registre ; chaque ajout est recopié dans les douze copies ;
- **inscriptions signées** : un prêt, un retour ou un constat d'état n'est inscrit que s'il est signé électroniquement par le muséum prêteur et par le muséum emprunteur : aucun des deux ne peut inscrire seul sa version ;
- **empreintes** : une empreinte est une courte suite de caractères calculée à partir d'un document ; si le document change d'un seul caractère, l'empreinte change entièrement, mais elle ne permet pas de reconstituer le document. Le registre ne contient que les empreintes de la convention, des constats d'état, des photographies et des documents de provenance : chaque muséum garde ses documents, et chacun pourra prouver plus tard qu'un constat présenté est bien celui qui a été inscrit ;
- **blocs** : les inscriptions sont regroupées chaque nuit en un bloc qui contient l'empreinte du bloc précédent ; modifier une ancienne inscription changerait l'empreinte de son bloc et romprait la chaîne, ce que tous les nœuds verraient ; une erreur se corrige par une nouvelle inscription, l'ancienne restant visible ;
- **consensus** : un bloc n'est ajouté aux copies qu'après vérification par au moins sept des douze nœuds, soit une majorité ;
- **permission** : seuls les muséums admis par l'assemblée du réseau participent ; c'est un registre de consortium, et non un registre public ouvert à tous, ce qui limite aussi sa consommation d'énergie.

ISO 22739:2024 n'en est que le **vocabulaire** (bloc, nœud, consensus) : ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification (annexe 3.6).

**Réponse à la directrice : en quoi est-ce différent d'une base de données commune ?** (a-2). Une **base de données commune**, même alimentée par les douze muséums et même répartie sur plusieurs serveurs, reste placée sous l'autorité d'un **administrateur** — ici le muséum du secrétariat — qui peut modifier, supprimer ou perdre une inscription : la confiance repose sur lui (F11 § 1, `ET-08`). Le registre distribué organise la confiance entre des muséums **égaux**, qui peuvent être en désaccord (le litige de 2027 sur deux constats d'état de départ différents) : chacun détient la même copie, aucune inscription ne peut être modifiée sans que tous le voient, et chaque constat est daté et signé par les deux parties. Deux nuances complètent la réponse :
- le registre prouve **l'intégrité et la date** d'un document, pas la **vérité** de son contenu : un constat d'état mal fait, signé par les deux muséums, reste faux (problème de l'oracle, F11 § 2.3) ;
- si tous les membres acceptent le muséum du secrétariat comme tiers de confiance, une base commune, avec des constats signés par les deux parties et des sauvegardes, suffirait et coûterait moins cher ; le registre se justifie par le nombre de membres égaux et le besoin d'une preuve partagée (F11 § 2.2). Pour le Muséum, 35 prêts par an et des prêts plus nombreux prévus par « Nature en partage 2033 » rendent la question légitime ; la décision suppose aussi de régler la gouvernance du réseau (admission des nœuds, évolution des règles, coût de 4 k€ par an).

**Réponses tolérées**
- Explication de l'empreinte sans le terme de hachage, si l'idée d'une « signature du contenu » qui change au moindre changement est exacte.
- Consensus expliqué sans le chiffre de la majorité, si le principe de la vérification par plusieurs nœuds est exact.
- Avis pour ou contre l'adhésion, s'il découle de la distinction.

**Erreurs fréquentes**
- *Registre distribué confondu avec une base de données partagée ou distribuée* (`ET-08`).
- *Registre présenté comme garantissant la vérité des constats d'état* ; « inaltérable » sans nuance (F11 § 6).
- *ISO 22739 présentée comme une norme certifiable* (F11 § 6, `JUR-S06`).
- *Jetons, monnaie numérique, développement ou règles des prêts de collections abordés* : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués | nœuds, blocs, empreintes, consensus, permission ; distinction avec une base de données ; limites | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |

---

### 3.3 – Les référentiels de la sécurité et la demande de la métropole (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (distinction entre norme, guide, méthode, règlement et solution ; ISO/IEC 27001:2022 et système de management de la sécurité de l'information ; ISO/IEC 27002:2022 ; EBIOS Risk Manager ; guide d'hygiène informatique ; RGPD : sécurité, violation, notification, information des personnes). Limites : aucune démarche de certification, aucune qualification pénale, aucune sanction, aucun assujettissement à déterminer, aucune analyse juridique ; aucune cartographie des risques à construire ; la perte des modèles 3D est un fait de sécurité, sans durées de conservation ni rôles de la gouvernance des données (dossier 2).

**Annexes mobilisées** : annexe 3.3 (panne du lundi 6 novembre 2028 : disques gérés par le laboratoire sans le service du numérique, copie hebdomadaire illisible depuis 2026 sur un disque de la même pièce, aucune restauration essayée, environ 150 modèles 3D de 2027 et 2028 perdus, huit mois de travail de deux techniciens ; faux écran de connexion le mardi 13 mars 2029, messagerie sans second facteur ; 400 courriels frauduleux du 13 au 15 mars, demande de 90 € par virement, boîte contenant les échanges depuis 2023 avec environ 1 200 enseignants ; appel le jeudi 15 mars à 10 h, mot de passe changé à 16 h, personne d'autre informé ; personne chargée de la protection des données informée le lundi 19 mars, aucune procédure, aucun enseignant prévenu au 2 avril, six virements ; aucune sensibilisation ; courrier de la métropole ; positions au comité de direction du 2 avril ; modèles 3D sans donnée personnelle), annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27002:2022, EBIOS Risk Manager 1.5, guide d'hygiène de 2017, RGPD) et annexe 1.1 (172 agents, service du numérique de 7 personnes, messagerie en mode SaaS, laboratoire de numérisation du centre de conservation, métropole membre majoritaire).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Cadres distingués (norme : document d'un organisme de normalisation, volontaire, d'exigences ou de lignes directrices ; guide de bonnes pratiques ; méthode : démarche outillée d'analyse ; règlement : texte obligatoire ; solution : produit) ; système de management de la sécurité de l'information défini (politique, rôles, processus et mesures portés par la direction, fondés sur l'appréciation des risques, amélioration continue en quatre temps) | 0,5 |
| a-2 | Cinq références classées et caractérisées : ISO/IEC 27001:2022 norme d'exigences, volontaire, base de la politique de la métropole ; ISO/IEC 27002:2022 norme guide des 93 mesures ; EBIOS Risk Manager méthode d'appréciation des risques en cinq ateliers ; guide d'hygiène de l'ANSSI guide de 42 mesures essentielles ; RGPD règlement européen qui s'impose à l'établissement pour les données personnelles | 0,5 |
| a-3 | Réponse aux deux positions : la sécurité n'est pas un logiciel (faux écran de connexion, pas de second facteur, pas de sensibilisation, pas de procédure : un filtrage des courriels réduirait le risque sans le supprimer) ; les disques du laboratoire entrent dans le périmètre (disponibilité et intégrité d'un patrimoine numérique, sauvegarde jamais restaurée, copie dans la même pièce) | 0,5 |
| a-4 | Démarche progressive en trois étapes appliquée : 1) socle immédiat (engagement de la directrice, référent de la sécurité, second facteur sur la messagerie, sauvegardes hors de la pièce et restaurations essayées, sensibilisation, procédure de violation) ; 2) appréciation des risques avec EBIOS RM à la mesure de l'établissement, mesures choisies dans ISO/IEC 27002 et le guide d'hygiène, politique alignée sur celle de la métropole ; 3) fonctionnement en système de management (indicateurs, revue annuelle, compte rendu au comité de sécurité de la métropole, amélioration) d'ici à la fin de 2030, sans certification | 1 |
| a-5 | Compromission du compte : violation de données (accès non autorisé et divulgation des données de 1 200 enseignants, courriels envoyés en leur nom au Muséum) ; notification à l'autorité de contrôle dans les meilleurs délais et si possible dans les 72 heures après la prise de connaissance du 15 mars (délai écoulé le 18 mars : notifier sans attendre, avec les motifs du retard) ; information des enseignants en raison du risque élevé (demande de paiement frauduleuse, six virements) ; registre des violations | 0,5 |
| a-6 | Autres principes appliqués (sécurité appropriée : second facteur ; limitation de la conservation et minimisation : six ans d'échanges dans une boîte individuelle) et procédure de gestion des violations ; perte des modèles 3D : pas une violation de données personnelles, puisqu'ils n'en contiennent pas, mais un incident de disponibilité et d'intégrité qui relève de la politique de sécurité | 0,5 |

**Réponse attendue**

**Les cadres de la sécurité et le système de management** (a-1) (F02 § 1, F12 § 2). Une **norme** est un document établi par consensus et approuvé par un organisme de normalisation ; elle est d'application volontaire, sauf si un texte la rend obligatoire, et peut fixer des exigences (que l'on peut vérifier) ou donner des lignes directrices. Un **guide** ou **référentiel de bonnes pratiques** recommande des mesures, sans exigences. Une **méthode** est une démarche outillée pour conduire une analyse. Un **règlement** européen est un texte obligatoire, directement applicable. Une **solution** est un produit ou un service (un logiciel de filtrage des courriels en est une). Un **système de management de la sécurité de l'information** est l'ensemble organisé d'une politique, de rôles, de processus et de mesures, porté par la direction, qui traite la sécurité de façon continue à partir de l'appréciation des risques, selon un cycle d'amélioration continue : planifier (périmètre, politique, appréciation des risques, choix des mesures), mettre en œuvre, vérifier (indicateurs, audits, revue de direction), améliorer (actions correctives). ISO/IEC 27001:2022 en fixe les exigences (annexe 3.6).

**Le classement des cinq références** (a-2)

| Référence | Nature | Ce qu'elle apporte | Caractère pour l'établissement |
|---|---|---|---|
| ISO/IEC 27001:2022 | **norme** internationale d'exigences | exigences d'un système de management de la sécurité de l'information ; annexe A de 93 mesures | volontaire ; c'est la base de la politique de la métropole, à laquelle elle demande de s'aligner |
| ISO/IEC 27002:2022 | **norme** guide | mise en œuvre des 93 mesures, en quatre thèmes (organisationnelles, liées aux personnes, physiques, technologiques) ; ne fixe pas d'exigences | volontaire ; outil pour choisir et décrire les mesures |
| EBIOS Risk Manager (ANSSI, version 1.5) | **méthode** d'appréciation et de traitement des risques | cinq ateliers, du cadrage et du socle de sécurité jusqu'au traitement des risques | volontaire ; outil pour l'appréciation des risques exigée par la norme et par la métropole |
| Guide d'hygiène informatique de l'ANSSI (2017) | **guide** de bonnes pratiques | 42 mesures essentielles, à un niveau standard ou renforcé | volontaire ; socle de départ accessible à un service de 7 personnes |
| RGPD | **règlement** européen | protection des données personnelles : finalités, minimisation, durée limitée, sécurité, violations | **obligatoire** : l'établissement traite les données des visiteurs, des enseignants, des observateurs et des agents |

Aucune de ces références n'est une solution ; seul le RGPD s'impose par lui-même. Les normes et guides deviennent des engagements de l'établissement parce que la métropole, membre majoritaire, lui demande de s'aligner sur sa politique.

**Réponse aux deux positions** (a-3)
- **M. DERSANVAL : « achetons un logiciel de filtrage des courriels »**. Un filtrage réduirait le nombre de faux courriels reçus, mais l'incident vient de plusieurs failles : aucune sensibilisation, un faux écran de connexion cru par un médiateur, une messagerie sans second facteur alors que l'éditeur le propose, une boîte conservant six ans d'échanges, aucune procédure, un incident traité comme « un simple piratage de boîte » sans prévenir la personne chargée de la protection des données. La sécurité combine des mesures organisationnelles, humaines, juridiques et techniques, choisies à partir des risques (F12 § 1, `ET-01`). L'objection du manque de moyens est réelle : elle justifie une démarche progressive, non l'inaction.
- **M. QUINTERAC : « nos disques sont du matériel de laboratoire »**. Les modèles 3D sont un patrimoine numérique, prévu pour le portail des collections ; leur perte est une atteinte à la **disponibilité** et à l'**intégrité** de l'information, qui relève de la sécurité du SI quel que soit le service qui achète les disques. Une copie jamais restaurée, rangée dans la même pièce que l'original, n'est pas une sauvegarde : le laboratoire entre dans le périmètre de la politique, avec le concours du service du numérique.

**Une démarche progressive en trois étapes** (a-4), pour un établissement de 172 agents doté d'un service du numérique de 7 personnes, d'ici à la fin de 2030 :

| Étape | Contenu | Application au Muséum |
|---|---|---|
| **1. Socle et gouvernance (second semestre 2029)** | engagement de la direction, référent, mesures d'hygiène urgentes | la directrice porte la démarche et désigne un **référent de la sécurité** (demandé par la métropole), avec un périmètre qui couvre tous les services, laboratoire et gestion technique des bâtiments compris ; mesures tirées du guide d'hygiène : **second facteur** sur la messagerie et les outils en ligne, **sauvegardes** des modèles 3D hors de la pièce avec restauration essayée chaque trimestre, **sensibilisation** de tous les agents, en priorité ceux de l'accueil et de la médiation, en contact quotidien avec les enseignants, **procédure de gestion des violations** |
| **2. Appréciation des risques et politique (2030)** | appréciation des risques, choix des mesures, politique alignée | appréciation des risques avec **EBIOS Risk Manager**, conduite à la mesure de l'établissement (ateliers courts, valeurs métier : collections et leur climat, données des publics, planétarium, modèles 3D) avec l'appui de la direction du numérique de la métropole ; mesures choisies dans **ISO/IEC 27002:2022** et le socle de la métropole ; **politique de sécurité** du Muséum alignée sur celle de la métropole |
| **3. Système de management et compte rendu (fin de 2030, puis chaque année)** | vérifier et améliorer | indicateurs, revue annuelle par la direction, exercices, retour d'expérience des incidents ; **compte rendu annuel au comité de sécurité de la métropole** ; amélioration continue selon **ISO/IEC 27001:2022**, sans certification, que la métropole ne demande pas |

**Ce que les principes du RGPD imposent après la compromission du compte** (a-5, a-6) (annexe 3.6, F15 § 6)
- **Une violation de données personnelles** : un tiers a accédé sans autorisation à une boîte qui contenait les noms, les adresses professionnelles, les établissements et les dates de visite d'environ 1 200 enseignants, et les a utilisés pour leur écrire au nom du Muséum : accès et divulgation non autorisés, atteinte à la confidentialité (a-5).
- **Notification à l'autorité de contrôle** : la violation présente un risque pour les personnes ; elle doit être notifiée dans les meilleurs délais et, si possible, 72 heures au plus tard après que l'établissement en a pris connaissance, soit le jeudi 15 mars, quand le service du numérique a constaté l'envoi des courriels ; le délai a expiré le dimanche 18 mars. Au 2 avril, la notification doit être faite sans attendre, en indiquant les motifs du retard, puis complétée (a-5).
- **Information des enseignants** : le risque est élevé (demande de paiement frauduleuse, six établissements ont payé) : les enseignants concernés sont informés dans les meilleurs délais, avec des conseils (le Muséum ne demande jamais de paiement par courriel ; vérifier par téléphone) (a-5).
- **Registre des violations** : l'incident y est inscrit (faits, personnes et données concernées, conséquences, mesures prises) (a-5).
- **Sécurité appropriée** : une messagerie sans second facteur, alors que l'éditeur le propose, n'offre pas une sécurité appropriée aux données qu'elle contient ; **minimisation et limitation de la conservation** : six ans d'échanges avec 1 200 enseignants conservés dans une boîte individuelle dépassent ce qui est nécessaire ; les réservations ont leur outil (a-6).
- **Organisation** : une procédure de gestion des violations fixe qui alerte, qui apprécie le risque (la personne chargée de la protection des données, avec le service du numérique), qui décide de notifier (la directrice), dans quels délais (a-6).
- **La perte des modèles 3D** ne relève pas des mêmes règles : les modèles ne contiennent aucune donnée personnelle, ce n'est donc pas une violation de données au sens du RGPD ; c'est un incident de sécurité (disponibilité, intégrité) à traiter par la politique de sécurité, le retour d'expérience et les sauvegardes (a-6).

**Réponses tolérées**
- ISO/IEC 27002:2022 présentée comme un « recueil de bonnes pratiques », si elle est distinguée de la norme d'exigences.
- Démarche en trois étapes découpée autrement (par exemple : diagnostic, plan de traitement, système de management), si elle commence par les mesures urgentes, passe par l'appréciation des risques et répond à la demande de la métropole.
- Prise de connaissance datée au 13 mars (premiers courriels) ou au 19 mars (personne chargée de la protection des données), si le candidat conclut à une notification immédiate avec les motifs du retard.
- Mention du guide d'hygiène comme socle des mesures de la métropole, présentée comme une hypothèse.

**Erreurs fréquentes**
- *Norme, guide, méthode, règlement et solution confondus* (« installer ISO 27001 », « EBIOS est un logiciel ») (`ET-01`, `JUR-S06`).
- *ISO/IEC 27001 présentée comme une liste de contrôles techniques* (`ET-11`).
- *Sécurité réduite à l'achat d'un outil* (`JUR-S06`).
- *Démarche calquée sur une certification*, ou application immédiate des 93 mesures sans appréciation des risques : hors de la demande et hors programme (F12 § 10).
- *Délai de notification inventé* (24 ou 48 heures) ; notification jugée inutile parce que le mot de passe a été changé (F15 § 9).
- *Perte des modèles 3D présentée comme une violation de données personnelles*.
- *Qualification pénale de l'hameçonnage, sanctions, droits des personnes ou bases légales développés* : hors sujet (UE 1, `JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Norme, guide, méthode, règlement, solution | distinction | F02 § 1 ; F12 § 2 | notion de cours |
| ISO/IEC 27001:2022 | exigences d'un système de management de la sécurité de l'information, amélioration continue, 93 mesures en annexe A | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27002:2022 | guide des 93 mesures en quatre thèmes | `iso_27002_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager, version 1.5 | méthode d'appréciation des risques en cinq ateliers | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| Guide d'hygiène informatique (ANSSI, 2017) | 42 mesures essentielles | `guide_hygiene_anssi_2017` ; F12 § 2 | en vigueur |
| RGPD | principes, sécurité, violation, notification dans les 72 heures, information des personnes, registre des violations | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – La politique de sécurité et les systèmes critiques du muséum (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » (définition et objectifs, systèmes critiques et priorités, responsabilités, mesures, pilotage, astreinte, mode dégradé, exercices, indicateur). Limites : aucune mise en œuvre technique ; aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification, aucune règle de conservation préventive ; l'indicateur ne reprend pas ceux du suivi du service du numérique (dossier 2).

**Annexes mobilisées** : annexe 3.4 (quatre systèmes : régulation du climat des réserves à 18 °C et 50 % d'humidité à plus ou moins 5 points, alarmes par SMS au téléphone d'astreinte, accès permanent du fournisseur avec le mot de passe d'origine, supervision sur le réseau des bureaux, alarmes jamais essayées ; détection incendie et intrusion, liste des personnes à prévenir datée de 2024 ; pilotage du planétarium, poste jamais mis à jour depuis 2022, accès du fournisseur quand il le souhaite ; billetterie sans engagement de disponibilité ; week-end du 20 et du 21 janvier 2029 : numéro d'astreinte changé, alarmes envoyées à l'ancien numéro, humidité à 72 %, découverte le lundi 22 à 8 h, 40 planches d'herbier à traiter ; positions de M. LANDREVOT, de M. DERSANVAL et de Mme BRISSAUDEL ; dimanche des vacances à 3 000 visiteurs et 8 séances complètes ; aucune politique de sécurité, aucun responsable, aucune procédure de fonctionnement en cas d'arrêt) et annexe 1.1 (deux sites ; réserves à climat régulé du centre de conservation ; environ 1 800 000 spécimens ; gestion technique des bâtiments relevant du service des bâtiments ; logiciel de pilotage du planétarium maintenu par son fournisseur ; billetterie souscrite par la direction des publics ; 30 agents dans les bâtiments, la sécurité et la technique).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe, à partir des risques, les objectifs, le périmètre, les principes, l'organisation et les règles, décliné en charte et en procédures) ; objectifs de disponibilité, d'intégrité, de confidentialité et de traçabilité ; intégration de la cybersécurité, de la résilience organisationnelle et des systèmes critiques, pilotée et revue ; périmètre étendu aux équipements techniques et aux fournisseurs | 0,5 |
| a-2 | Systèmes critiques classés et justifiés par la gravité et la réversibilité de l'impact, la durée d'arrêt supportable et la période : climat des réserves et détection incendie en premier (dommages irréversibles aux collections, sécurité des personnes), puis billetterie (accueil des publics, arrêt des ventes un dimanche d'affluence), puis planétarium (séances annulées, poste exposé) | 0,5 |
| a-3 | Partage des responsabilités : direction (approuve, arbitre), responsable de la sécurité des SI, service des bâtiments propriétaire de ses équipements, service du numérique responsable de leur raccordement, des accès et des mises à jour, direction des publics propriétaire de la billetterie et du planétarium, fournisseurs tenus par des exigences contractuelles, personne chargée de la protection des données | 0,5 |
| a-4 | Trois mesures organisationnelles appliquées : inventaire commun des systèmes et accès des fournisseurs encadrés (accès à la demande, nominatifs, tracés, mot de passe d'origine remplacé) ; poste du planétarium isolé du réseau du muséum et plan de mise à jour négocié avec le fournisseur ; chaîne d'alerte tenue à jour et essayée chaque mois (ou cloisonnement de la supervision, ou exigences de sécurité dans les contrats) | 0,5 |
| a-5 | Pilotage : politique approuvée par la directrice ; responsable de la sécurité des SI désigné, rattaché à la direction ; comité de sécurité réunissant bâtiments, numérique, publics, collections et protection des données ; revue annuelle ; compte rendu au conseil d'administration et à la métropole | 0,5 |
| a-6 | Résilience organisationnelle : astreinte commune ou coordonnée des bâtiments et du numérique, avec une chaîne d'alerte doublée ; fiche réflexe en cas de dérive du climat des réserves ; mode dégradé écrit de la billetterie un dimanche d'affluence (vente aux caisses sur billets numérotés, contrôle manuel, jauge du planétarium suivie à la main) ; mode dégradé distinct du retour à la normale ; exercices et retour d'expérience du week-end de janvier | 0,5 |
| a-7 | Un indicateur complet (formule, source, fréquence, cible datée, axe) relié au cas | 0,5 |

**Réponse attendue**

**Définition et pilotage d'une politique de sécurité qui intègre la cybersécurité, la résilience et les systèmes critiques** (a-1). La **politique de sécurité du système d'information** est le document de référence, approuvé par la direction, qui fixe, à partir de l'analyse des risques, les objectifs de sécurité, le périmètre, les principes, l'organisation et les responsabilités, et qui se décline en une charte opposable aux utilisateurs et en procédures (F12 § 1, `ET-27`). Elle vise la **disponibilité**, l'**intégrité**, la **confidentialité** et la **traçabilité** de l'information. Pour intégrer la **cybersécurité**, elle traite les menaces sur tous les systèmes reliés au réseau, y compris les équipements techniques ; pour la **résilience organisationnelle**, elle prévoit comment continuer à fonctionner et comment revenir à la normale quand un système s'arrête ; pour la **gouvernance des systèmes critiques**, elle les identifie, leur donne un propriétaire et des priorités. Elle est **pilotée** : un responsable, une instance, des indicateurs, une revue régulière. Au Muséum, elle n'existe pas : chaque service traite « sa » sécurité, et personne ne tient l'ensemble. Son périmètre couvre tout le SI, gestion technique des bâtiments, centrales d'alarme, poste du planétarium, billetterie et leurs fournisseurs compris ; la position de M. LANDREVOT (« c'est de la climatisation ») n'est plus tenable, puisque la supervision est reliée au réseau des bureaux et accessible à distance.

**Les systèmes critiques et leur ordre de priorité** (a-2). La criticité dépend de la gravité de l'impact, de sa réversibilité, de la durée d'arrêt supportable et du moment :

| Priorité | Système | Justification | Arrêt supportable |
|---|---|---|---|
| 1 | Régulation du climat des réserves | protège environ 1 800 000 spécimens ; une dérive non détectée cause des dommages irréversibles (40 planches d'herbier moisies après 53 heures sans alerte, du samedi 3 h au lundi 8 h) ; accès permanent du fournisseur avec le mot de passe d'origine | quelques heures, à toute heure, week-end compris |
| 1 | Détection incendie et intrusion | sécurité des personnes et des collections ; liste des personnes à prévenir périmée depuis 2024 | aucun |
| 2 | Billetterie en ligne et réservation des groupes | accueil des publics et recettes ; sans elle, ni vente ni contrôle à l'entrée, jusqu'à 3 000 visiteurs un dimanche des vacances | quelques minutes aux heures d'ouverture, avec un mode dégradé |
| 3 | Pilotage du planétarium | 8 séances complètes un dimanche ; poste jamais mis à jour depuis 2022 et relié au réseau du muséum : il expose aussi les autres systèmes | une séance, au plus une demi-journée |

Les mesures s'appliquent d'abord aux systèmes de priorité 1.

**Le partage des responsabilités** (a-3)

| Acteur | Responsabilité |
|---|---|
| Directrice | approuve la politique, arbitre entre les services, rend compte au conseil d'administration |
| Responsable de la sécurité des SI (à désigner, au besoin à temps partiel ou mutualisé avec la métropole) | pilote la politique, tient l'inventaire, suit les incidents et les exercices, conseille sans exploiter les systèmes |
| Service des bâtiments (M. LANDREVOT) | propriétaire de la gestion technique des bâtiments et des centrales d'alarme : fonctionnement, maintenance, relation avec leurs fournisseurs, astreinte technique |
| Service du numérique (M. DERSANVAL) | sécurité du raccordement au réseau, des comptes, des accès à distance et des mises à jour de tous les systèmes, y compris ceux des bâtiments et du planétarium ; avis obligatoire avant tout raccordement |
| Direction des publics (Mme BRISSAUDEL) | propriétaire de la billetterie et du planétarium : exigences de disponibilité, mode dégradé, relation avec l'éditeur et le fournisseur, avec l'appui du service du numérique |
| Fournisseurs | exigences de sécurité dans les contrats : accès encadrés, information avant intervention, mises à jour, signalement des incidents, engagement de disponibilité |
| Personne chargée de la protection des données (Mme HERVAUDIN) | données des visiteurs et des enseignants dans la billetterie, violations de données |

M. LANDREVOT n'a pas à devenir informaticien ni M. DERSANVAL technicien du bâtiment : la politique organise leur coopération.

**Trois mesures** (a-4)
1. **Un inventaire commun des systèmes critiques et des accès des fournisseurs**, tenu par le service du numérique et le service des bâtiments : aucun accès permanent, accès ouvert à la demande pour une intervention, nominatif, limité dans le temps et tracé ; mots de passe d'origine remplacés, à commencer par celui du boîtier de la gestion technique des bâtiments.
2. **Le poste du planétarium isolé** du réseau du muséum, avec un échange contrôlé des programmes, et un **plan de mise à jour négocié avec le fournisseur**, inscrit au contrat, pour sortir de l'alternative « pas de mise à jour ou pas de garantie ».
3. **Une chaîne d'alerte tenue à jour et essayée** : liste des numéros et des personnes à prévenir revue à chaque changement (téléphone d'astreinte, liste de 2024) ; alarme de la gestion technique des bâtiments envoyée à deux destinataires ; essai mensuel de bout en bout, jusqu'à l'acquittement par la personne d'astreinte.

**Le pilotage** (a-5) : politique approuvée par la directrice et présentée au conseil d'administration ; responsable de la sécurité des SI désigné et rattaché à la direction, pour éviter qu'il contrôle un service dont il dépend (`ET-15`) ; comité de sécurité trimestriel (responsable de la sécurité, bâtiments, numérique, publics, collections, protection des données) qui suit l'inventaire, les incidents, les exercices et l'indicateur ; revue annuelle de la politique et compte rendu au comité de sécurité de la métropole.

**La résilience organisationnelle** (a-6)
- **Astreinte** : une astreinte des bâtiments et une astreinte du numérique coordonnées le week-end, avec un numéro unique connu de la télésurveillance, une chaîne d'alerte doublée (deux destinataires pour chaque alarme du climat et des alarmes incendie et intrusion) et une liste des contacts des fournisseurs joignables le week-end.
- **Fiche réflexe des réserves** : au-delà du seuil de 55 % d'humidité, la personne d'astreinte se déplace, démarre un matériel d'appoint et prévient le régisseur de permanence, sans attendre le lundi.
- **Mode dégradé de la billetterie un dimanche d'affluence** : au-delà d'un délai fixé, vente aux caisses sur des billets numérotés préimprimés, contrôle à l'entrée sur liste, jauge des séances du planétarium tenue à la main, information des visiteurs ; les ventes sont saisies dans la billetterie au retour du service. Le mode dégradé maintient l'accueil ; le **retour à la normale** (saisie des ventes, contrôle des écarts) est une étape distincte (`ET-02`, `JUR-S02`).
- **Exercices et retour d'expérience** : deux exercices par an (dérive du climat un week-end, billetterie arrêtée un dimanche), retour d'expérience écrit du week-end de janvier 2029 et de chaque incident.

**Un indicateur** (a-7)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de réussite des essais de la chaîne d'alerte des systèmes critiques | nombre d'essais d'alarme (climat des réserves, incendie, intrusion) dont l'alerte est reçue et acquittée par la personne d'astreinte en moins de 15 minutes / nombre d'essais réalisés × 100 | registre des essais d'alarme du service des bâtiments, journal de la gestion technique des bâtiments et de la télésurveillance | mensuelle | 100 % à partir de septembre 2029, contre aucun essai réalisé à ce jour | processus |

**Réponses tolérées**
- Autre indicateur complet et relié au cas : part des accès à distance des fournisseurs ouverts à la demande et tracés (cible : 100 % à la fin de 2029) ; part des systèmes critiques dotés d'un mode dégradé écrit et exercé dans l'année (cible : 4 sur 4 en 2030).
- Billetterie placée au même rang que le climat des réserves, si le classement est justifié par la durée d'arrêt supportable un jour d'affluence.
- Responsable de la sécurité mutualisé avec la métropole, si son rattachement et son indépendance sont discutés.
- Mention de la démarche Zero Trust comme cadre d'architecture, et non comme un produit.

**Erreurs fréquentes**
- *Sécurité réduite à une liste d'outils techniques* (`JUR-S06`).
- *Politique de sécurité confondue avec la charte informatique* (`ET-27`).
- *Équipements des bâtiments et poste du planétarium laissés hors du périmètre*, ou responsabilité confiée à un seul service.
- *Systèmes critiques énumérés sans justification ni priorité*.
- *Mode dégradé et retour à la normale confondus* (`ET-02`, `JUR-S02`).
- *Responsable de la sécurité présenté comme un technicien* ou subordonné au service qu'il contrôle (`ET-15`).
- *Indicateur incomplet ou générique*, ou repris du suivi du service du numérique (`ET-18`, `JUR-A02`).
- *Test technique, paramétrage d'équipement ou règle de conservation préventive* : hors programme ou hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | définition, objectifs (CID et traçabilité), acteurs | F12 § 1 | notion de cours |
| Continuité et crise | mode dégradé, retour à la normale, exercices, retour d'expérience | F12 § 4 et § 5 | notion de cours |
| Accès et authentification | accès nominatifs, tracés, limités | F12 § 3 | notion de cours |

---

### 3.5 – Un numérique inclusif, éthique et sobre (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » (instance, règles d'inclusion, d'éthique de l'IA et de sobriété) ; `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » (écoconception du portail selon le RGESN, mutualisation du stockage, durée d'usage et reconditionnement des tablettes, réemploi et fin de vie des bornes). Limites : aucun calcul d'émissions ; aucun chiffre d'étude nationale ; aucune analyse juridique ; aucun assujettissement à un cadre ; l'identification automatique est ici une question d'éthique, non un défaut de qualité des données (dossier 2) ; les tablettes sont un sujet de durée d'usage, non d'appropriation (dossier 1).

**Annexes mobilisées** : annexe 3.5 (note de la directrice ; réservation à l'avance des séances du planétarium uniquement en ligne, par carte et sur smartphone depuis septembre 2028, vente sur place limitée aux places restantes du jour, une soixantaine de personnes renvoyées chaque mois, deux centres sociaux qui ont renoncé ; identification automatique : 92 % d'espèces communes reconnues, 40 % d'erreurs sur les espèces rares, validation automatique, réutilisation des photos localisées par l'entreprise sans information des observateurs ; portail : modèle 3D de 40 Mo et vidéo chargés d'office, sans version allégée, essayé sur un ordinateur récent ; disques achetés chaque année par le laboratoire, service mutualisé de l'université, images copiées des deux côtés ; 120 tablettes renouvelées toutes les trois ans, prochain renouvellement en 2030 ; deux expositions temporaires par an, 14 écrans et bornes en état de marche jetés en 2028), annexe 3.6 (AI Act, RGPD, RGESN) et annexe 1.1 (« Nature en partage 2033 » : portail des collections, publics éloignés des musées, 450 000 entrées en 2033, établissement exemplaire dans la transition écologique ; 7 000 observateurs volontaires ; application de sciences participatives hébergée par l'université).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI orientée RSE définie (inclusion, éthique, sobriété intégrées aux décisions sur le SI, dans la gouvernance globale et non en ajout marginal) ; Green IT défini (réduire l'empreinte du SI lui-même : écoconception, mutualisation, allongement du cycle de vie des équipements), distinct de la sobriété (questionner le besoin) et non réduit à l'électricité | 0,5 |
| a-2 | Instance appliquée au cas : comité du numérique responsable rattaché à la directrice, composition (publics, collections, numérique, bâtiments, communication, protection des données, un représentant des observateurs ou d'un centre social), missions (avis sur les projets, suivi des règles et de l'indicateur, compte rendu au conseil), lien avec « Nature en partage 2033 » | 0,5 |
| a-3 | Trois règles de gouvernance, chacune appliquée : inclusion (toute offre numérique garde une alternative sans smartphone ni carte : réservation à l'avance à l'accueil et par téléphone, paiement sur place, billet papier) ; éthique de l'IA (proposition et non validation : l'espèce reste « proposée », un validateur décide, surtout pour les espèces rares ; aucune réutilisation des photos et des localisations sans information des observateurs et accord contractuel ; transparence sur l'usage de l'IA) ; sobriété (tout projet numérique justifie son besoin et respecte des critères d'écoconception avant d'être lancé) | 1 |
| a-4 | Quatre bonnes pratiques de Green IT appliquées : portail écoconçu (modèle 3D chargé à la demande, version allégée, compatible avec des équipements anciens et des connexions de faible débit, RGESN) ; mutualisation du stockage avec l'université plutôt que des disques achetés chaque année et des copies en double ; durée d'usage des tablettes allongée au-delà de trois ans, remplacement au cas par cas, reconditionnement ou réemploi ; bornes et écrans réutilisés d'une exposition à l'autre, location ou mutualisation avec le réseau, fin de vie par une filière de collecte des équipements électroniques | 1 |
| a-5 | Un indicateur complet (formule, source, fréquence, cible datée, axe) relié au cas | 0,5 |

**Réponse attendue**

**Gouvernance orientée RSE et Green IT** (a-1). Une **gouvernance du SI orientée RSE** intègre les enjeux sociaux (**inclusion** : personne ne doit être écarté d'un service public par le numérique), **éthiques** (usage loyal des données et de l'IA) et environnementaux (**sobriété** : questionner le besoin avant de chercher l'efficacité) dans toutes les décisions sur le SI — projets, achats, usages —, au sein de la gouvernance globale de l'établissement et non comme un ajout marginal (F14 § 0 et § 8). Le **Green IT** vise à réduire l'empreinte du SI lui-même : **écoconception** des services (pages et contenus légers, compatibles avec des équipements anciens, RGESN), **mutualisation** des infrastructures (partager plutôt que multiplier les équipements), **allongement du cycle de vie** des équipements (durée d'usage, réparation, reconditionnement, réemploi, collecte en fin de vie) (F14 § 3). L'empreinte du numérique tient d'abord à la fabrication des équipements, et pas seulement à l'électricité consommée (`ET-38`).

**L'instance** (a-2). Un **comité du numérique responsable**, rattaché à la directrice et présidé par elle ou par l'administrateur (l'administratrice) général(e), trois fois par an : direction des publics, direction des collections et de la recherche (sciences participatives, numérisation), service du numérique, service des bâtiments, direction de la communication et du mécénat (portail, site), personne chargée de la protection des données, et, pour les questions d'inclusion, un représentant d'un centre social ou des observateurs volontaires. Il traduit en règles l'objectif d'exemplarité de « Nature en partage 2033 », rend un avis sur tout projet numérique avant son lancement (portail, identification automatique, renouvellement des tablettes), suit l'indicateur et rend compte chaque année au conseil d'administration. Il s'appuie sur les instances existantes plutôt que d'ajouter une couche de décision.

**Trois règles de gouvernance** (a-3)

| Règle | Énoncé | Application au constat de l'annexe 3.5 |
|---|---|---|
| **Inclusion** | toute offre numérique garde une alternative accessible sans smartphone, sans carte bancaire et sans compte | réservation à l'avance du planétarium rouverte à l'accueil et par téléphone, avec paiement sur place et billet papier ; contingent de places réservé aux centres sociaux ; la soixantaine de personnes renvoyées chaque mois et les deux centres sociaux sont précisément les publics éloignés que « Nature en partage 2033 » veut attirer |
| **Éthique de l'IA** | une IA propose, une personne décide ; les données des contributeurs ne sont réutilisées qu'avec leur information et dans un cadre contractuel maîtrisé ; l'usage de l'IA est signalé | l'espèce est affichée comme « proposée par l'IA », jamais « identifiée » ; toute observation d'espèce rare est examinée par un validateur (40 % d'erreurs) ; aucune validation automatique ; pas de réutilisation des photos localisées par l'entreprise pour un modèle vendu à d'autres sans information des observateurs, sans accord encadrant l'usage et sans protection des localisations sensibles ; les observateurs sont informés qu'une IA intervient ; les agents qui l'utilisent sont formés à ses limites, conformément à l'obligation de maîtrise de l'IA (annexe 3.6). Le prix réduit ne justifie pas de céder les contributions des volontaires |
| **Sobriété** | tout projet numérique justifie son besoin et intègre des critères d'écoconception dès sa conception | le portail, les dispositifs des expositions et l'identification automatique passent devant le comité avec leur besoin, leurs critères d'écoconception (RGESN) et leur durée d'usage prévue |

L'IA n'est pas infaillible : elle reconnaît bien les espèces communes, mais se trompe sur les espèces rares, qui sont justement les plus précieuses pour la recherche (`ET-19`, F13 § 3).

**Quatre bonnes pratiques de Green IT** (a-4)

| Bonne pratique | Constat | Application |
|---|---|---|
| **Écoconception du portail des collections** | modèle 3D de 40 Mo et vidéo chargés d'office, sans version allégée, essayés seulement sur un ordinateur récent avec une connexion très rapide | le modèle 3D et la vidéo ne se chargent qu'à la demande du visiteur ; une image et une version allégée s'affichent par défaut ; le portail est conçu pour des équipements anciens et des connexions de faible débit (critères du RGESN, annexe 3.6), ce qui sert aussi l'inclusion ; ces exigences sont écrites dans la commande à l'agence |
| **Mutualisation du stockage** | disques achetés chaque année par le laboratoire ; mêmes images copiées chez le laboratoire et chez l'université | recourir au service mutualisé de l'université, sauvegardé sur deux sites, plutôt qu'à des disques propres ; supprimer les doubles copies non justifiées ; une seule copie de travail et une sauvegarde décidées, qui répondent aussi à la perte des modèles 3D |
| **Durée d'usage des tablettes** | 120 tablettes renouvelées toutes ensemble tous les trois ans, qu'elles fonctionnent ou non ; tablettes retirées entreposées | ne pas renouveler d'un bloc en 2030 : remplacer au cas par cas les tablettes défaillantes, réparer (batteries), viser au moins cinq ans d'usage ; acheter des tablettes reconditionnées ; donner au réemploi les tablettes retirées (associations, écoles) ou les confier à une filière de collecte |
| **Fin de vie et réemploi des bornes** | deux expositions temporaires par an, écrans et bornes achetés pour chaque exposition et jetés ; 14 écrans et bornes en état de marche jetés en 2028 | concevoir des bornes réutilisables d'une exposition à l'autre (contenus changés, matériel conservé) ; louer ou mutualiser le matériel avec les muséums du réseau ; réparer ; en fin de vie, filière de collecte des équipements électroniques plutôt que la benne |

**Un indicateur** (a-5)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Durée d'usage moyenne des tablettes de médiation retirées du service | somme des durées d'usage, en années, des tablettes retirées dans l'année / nombre de tablettes retirées dans l'année | inventaire du parc tenu par le service du numérique (date de mise en service et date de retrait de chaque tablette) | annuelle | au moins 5 ans à partir de 2031, contre 3 ans aujourd'hui | environnement |

**Réponses tolérées**
- Autre indicateur complet et relié au cas : part des réservations du planétarium faites à l'accueil ou par téléphone (axe social) ; nombre d'écrans et de bornes jetés en état de marche (cible : aucun à partir de 2030, contre 14 en 2028) ; part des fiches du portail dont le modèle 3D se charge à la demande (cible : 100 % à l'ouverture en 2031).
- Refus du projet d'identification automatique, ou essai limité aux espèces communes, s'il est argumenté par l'éthique et la fiabilité.
- Instance confiée au comité de direction élargi, si ses missions et sa composition sont précisées.
- Autre bonne pratique de Green IT justifiée par l'annexe, si quatre sont appliquées au cas.

**Erreurs fréquentes**
- *Numérique responsable réduit à l'électricité* ou *sobriété confondue avec l'économie d'énergie* (`ET-12`, `ET-38`, F14 § 8).
- *IA présentée comme infaillible*, opportunités sans risques (`ET-19`, F13 § 7).
- *Inclusion oubliée* : règles uniquement environnementales.
- *Durabilité traitée en ajout marginal*, sans instance ni lien avec « Nature en partage 2033 » (F14 § 8).
- *Calcul d'émissions, chiffre d'étude nationale ou assujettissement à un cadre* : hors sujet (`JUR-T07`).
- *Indicateur générique ou incomplet* (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance orientée RSE | instance, inclusion, éthique, sobriété | F14 § 0 et § 8 | notion de cours |
| Green IT | écoconception, mutualisation, durée de vie, reconditionnement, fin de vie | F14 § 3 et § 5 | notion de cours |
| IA | typologie, risques, gouvernance, maîtrise de l'IA | F13 § 1, § 3 et § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026 | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée |
| RGPD | données des observateurs protégées, en principe | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| RGESN, version 2024 | écoconception, équipements anciens, connexions de faible débit | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
