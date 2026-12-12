# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 87 — Dossier 3 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1, définition de l'audit du SI ; § 1.2, démarche ; § 2, contrôle interne du SI ; § 3.1 et § 3.2, habilitations, séparation des tâches et traçabilité), F12 sécurité et résilience (§ 1, CID et traçabilité, PSSI et acteurs ; § 2, référentiels ; § 3, shadow IT et gestion des accès ; § 4, continuité et ISO 22301 ; § 5, menaces et gestion d'incident), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2 à § 4, usages en cybersécurité, risques, gouvernance et charte ; § 5, AI Act en principe), F14 numérique responsable (§ 1, empreinte ; § 2, loi REEN et RGESN ; § 3, sobriété et actions par domaine), F15 RGPD opérationnel (§ 4, protection dès la conception ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 54 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la saisie des temps et de la facturation | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 Les risques du système d'information et l'outil d'IA de SENTIVÉA | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.3 La politique de sécurité du système d'information et son pilotage | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3,5 |
| 3.4 La stratégie du système d'information responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale | 3 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information** |  | **12** |

Répartition indicative : connaissances (audit du SI, apprentissage automatique et IA générative, politique de sécurité et résilience organisationnelle, sobriété numérique et durabilité du SI : items 3.1 a-1, 3.2 b-1, 3.3 a-1 et 3.4 a-1, chacun en partie appliqué au cas) environ 2 points ; analyse des annexes et recommandations environ 10 points, soit environ 83 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 3.1 – L'audit de la saisie des temps et de la facturation (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ». Limites : les étapes de la conduite de la mission, les critères d'audit et la note de synthèse ne sont pas demandés ; aucune écriture, aucune règle comptable, aucun audit légal ; aucun essai technique de sécurité ; l'analyse des dépassements d'heures n'est pas l'objet de l'audit, qui porte sur la fiabilité des heures et des factures.

**Annexes mobilisées** : annexe 3.1 (demande du conseil d'administration, processus en six étapes, constats préalables, convention d'évaluation) et annexe 1.1 (GESTARC commun depuis 2016 pour les temps passés, les budgets d'heures, la facturation et la liaison avec la comptabilité ; logiciel de comptabilité ; tableurs d'agence ; 620 000 heures produites ; plan « ARCAVÈNE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations) et appliqué : audit interne demandé par le conseil d'administration, objectif (fiabilité des heures et des factures produites par GESTARC et ses prolongements) et périmètre (siège et neuf agences, GESTARC, tableurs des agences n° 6 et n° 9, liaison avec la comptabilité) | 0,5 |
| a-2 | Cartographie du processus en six étapes, avec les acteurs, les applications et le point de risque de chaque étape | 0,5 |
| a-3 | Évaluation des risques de chaque étape, qualifiés de forts, moyens ou faibles et justifiés par les constats de l'annexe, qui oriente les travaux | 0,5 |
| a-4 | Trois contrôles internes à tester, chacun rattaché à une étape, avec sa nature (préventif ou détectif, automatisé ou manuel) et la façon de le tester | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (règles internes, bonnes pratiques, référentiel), la gouvernance, la performance, la sécurité et la conformité d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne** demandé par le conseil d'administration et conduit par l'auditrice rattachée à la présidente-directrice générale. Son **objectif** est d'apprécier si les heures saisies et les factures produites par GESTARC sont fiables (exactes, complètes, imputées à la bonne affaire, autorisées et traçables) ; son **périmètre** couvre le siège et les neuf agences, GESTARC, les tableurs de facturation des agences n° 6 et n° 9 et la liaison avec le logiciel de comptabilité (a-1). L'enjeu est double : facturer justement les clients, et donner au plan « ARCAVÈNE 2032 » une mesure fiable des dépassements, qu'on ne peut pas réduire de moitié si on ne les mesure pas correctement. L'audit ne porte ni sur les comptes ni sur l'analyse des dépassements eux-mêmes.

**Cartographie du processus et évaluation des risques** (a-2, a-3) :

| Étape | Acteurs | Application | Risque principal (annexe 3.1 C) | Niveau |
|---|---|---|---|---|
| 1. Ouverture de l'affaire et budget d'heures | chef de projet ; en fait, environ 120 autres salariés peuvent modifier les budgets | GESTARC | budget modifié sans autorisation ni accord du client, sans trace : les heures sont comparées à un budget faux et les dépassements sont masqués | **fort** : droits très larges, aucune validation, seul le dernier budget est conservé |
| 2. Saisie des temps | chaque salarié | GESTARC | heures inexactes (saisies de mémoire en fin de mois) ou saisies sur une autre affaire que celle travaillée | **fort** : environ 40 % des heures de mars saisies dans les trois derniers jours ouvrés, un salarié sur deux en fin de mois ; 9 affaires sur 60 ont reçu des heures d'une autre affaire, soit environ une sur sept |
| 3. Validation des temps | chef de projet ; en fait, l'assistante dans deux agences | GESTARC | validation sans examen réel, ou faite par une autre personne sous le compte du chef de projet : le contrôle censé corriger l'étape 2 ne fonctionne pas, et il n'est pas imputable | **fort** dans les deux agences où le compte est partagé ; **moyen** ailleurs (un chef de projet sur trois valide en bloc la veille de la clôture) |
| 4. Clôture mensuelle | service comptable du siège | GESTARC | heures modifiées après coup | **faible** : la clôture verrouille le mois ; la faiblesse est en amont, puisque la saisie d'une semaine passée reste ouverte jusqu'à la clôture sans alerte |
| 5. Facturation à l'avancement | chef de projet, directeur d'agence | GESTARC ; tableur et ressaisie dans les agences n° 6 et n° 9 | facture erronée ou en double : avancement déclaratif non vérifié ; calcul hors de GESTARC puis ressaisie | **fort** dans les agences n° 6 et n° 9 (double facturation en 2027) ; **moyen** ailleurs (avancement validé par le directeur d'agence) |
| 6. Liaison avec la comptabilité | automatique, service comptable | GESTARC, logiciel de comptabilité | factures non transmises ou transmises deux fois, sans que personne le voie | **moyen** : 14 factures non transmises en janvier 2028, découvertes un mois plus tard ; transmission automatique, mais aucun rapprochement |

Cette évaluation **oriente les travaux** : l'auditrice concentre ses sondages sur la gestion des budgets d'heures (étape 1), la saisie et la validation (étapes 2 et 3) et la facturation des agences n° 6 et n° 9 (étape 5), puis vérifie la liaison avec la comptabilité ; la clôture est revue légèrement.

**Trois contrôles internes à tester** (a-4) :

| Contrôle attendu | Étape | Nature | Comment le tester |
|---|---|---|---|
| Droit de modifier un budget d'heures réservé au chef de projet de l'affaire, toute hausse étant validée par le directeur d'agence au vu de l'accord du client, et historique des budgets conservé (qui, quand, pourquoi) | 1 | préventif ; automatisé (droits et circuit de validation dans GESTARC) et manuel (validation) | rapprocher la liste des comptes autorisés à modifier les budgets de la liste des chefs de projet ; sur un échantillon d'affaires dont le budget a augmenté en 2027 et 2028, rechercher l'accord du client et la validation ; vérifier qu'un historique existe |
| Saisie hebdomadaire contrôlée et validation nominative : relance automatique des saisies manquantes le lundi midi, saisie d'une semaine passée limitée et signalée, validation chaque semaine par le chef de projet avec son propre compte | 2 et 3 | préventif et détectif ; semi-automatisé | analyser, dans les journaux de GESTARC, l'écart entre la semaine travaillée et la date de saisie, et la date des validations (validations en bloc la veille de la clôture) ; observer qui valide dans les deux agences concernées ; sur un échantillon d'affaires, rapprocher les heures saisies des livrables et des comptes rendus de réunion pour repérer les heures saisies sur une autre affaire |
| Rapprochement, avant chaque clôture, du nombre et du montant des factures validées dans GESTARC et de celles reçues par le logiciel de comptabilité, avec traitement des écarts ; factures établies uniquement dans GESTARC, qui refuse deux factures pour la même situation d'une affaire | 5 et 6 | détectif (rapprochement), manuel ou automatisé ; préventif (contrôle d'unicité) | refaire le rapprochement sur plusieurs mois, dont janvier 2028 ; dans les agences n° 6 et n° 9, comparer les factures du tableur et celles de GESTARC et rechercher les doublons ; vérifier la preuve des rapprochements (qui, quand, écarts traités) |

Aujourd'hui, ces contrôles n'existent pas ou ne fonctionnent pas : l'auditrice en constate d'abord l'absence ou la faiblesse de conception, puis mesure par sondage l'étendue des écarts. Elle recommande ; elle ne corrige pas elle-même les droits ni les factures.

**Réponses tolérées**
- Cartographie sous forme de schéma ou de diagramme de flux ; étapes 3 et 4 réunies, si le risque de la validation reste identifié.
- Autres qualifications justifiées par les constats : risque de l'étape 3 fort partout (le contrôle clé ne fonctionne pas), risque de l'étape 6 fort (factures perdues sans détection), risque de l'étape 5 moyen dans les agences n° 6 et n° 9 si la double facturation est vue comme un cas isolé.
- Autres contrôles justes : revue semestrielle des droits de GESTARC par les directeurs d'agence ; vérification de la vraisemblance de l'avancement par le directeur d'agence au vu des heures consommées et des livrables ; interdiction des comptes partagés et mot de passe personnel ; contrôle des heures saisies sur une affaire close ou épuisée.
- Un seul contrôle par ligne du tableau, avec sa nature et la façon de le tester, suffit pour l'item a-4.

**Erreurs fréquentes**
- *Conduite de la mission développée* (lettre de mission, calendrier, restitution) alors qu'elle n'est pas demandée, au détriment de la cartographie et des contrôles (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers les écritures et les règles comptables (`ET-34`).
- *Analyse des dépassements d'heures* (causes, activités, agences) au lieu de la fiabilité de la saisie — hors de la question.
- *Risques non qualifiés*, ou qualifiés sans s'appuyer sur les constats de l'annexe (`JUR-T08`).
- *Contrôles cités sans nature ni façon de les tester*, ou sans lien avec une étape du processus (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, objectif, périmètre, analyse des risques qui oriente le programme de travail | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles applicatifs (saisie, interfaces), préventifs et détectifs, manuels et automatisés | F10 § 2 | notion de cours |
| Habilitations et traçabilité | moindre privilège, revue des droits, séparation des tâches, piste d'audit | F10 § 3.1 et § 3.2 | notion de cours |

---

### 3.2 – Les risques du système d'information et l'outil d'IA de SENTIVÉA (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : RGPD et AI Act en principe, sans analyse juridique ni classement de l'outil ; aucun essai technique de sécurité, aucun paramétrage ; aucune analyse d'impact chiffrée ; aucun droit du travail ni de la propriété intellectuelle.

**Annexes mobilisées** : annexe 3.2 (quatre situations, proposition et essai de SENTIVÉA), annexe 3.3 (attaque de l'agence n° 4, pour le maître d'ouvrage et pour les limites de l'outil), annexe 3.5 (RGPD, AI Act) et annexe 1.1 (messagerie et bureautique en nuage, GESTARC, serveurs de fichiers des agences, logiciels achetés par les agences, 480 salariés).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Risque du SI défini (événement redouté, causes, conséquences) ; deux risques formulés comme des événements redoutés, appuyés sur l'annexe, avec leurs dimensions réglementaire, éthique et technologique | 0,5 |
| a-2 | Deux autres risques, formulés et analysés de la même façon | 0,5 |
| a-3 | Un traitement concret et proportionné pour chacun des quatre risques, relié à ses causes | 1 |
| b-1 | Outil relevant de l'apprentissage automatique (et non de l'IA générative) ; apports pour détecter et prévenir les risques, appuyés sur l'essai (compte compromis, copie massive, opérations sensibles liées à la fraude et aux budgets) | 0,5 |
| b-2 | Limites : faux positifs (environ 600 alertes en quatre semaines, une vingtaine utiles), rythmes de travail atypiques, moyens de traitement, explicabilité et dépendance, outil qui ne remplace pas les mesures de base ; IA non infaillible | 0,5 |
| b-3 | Dimension éthique au regard des données des salariés (score individuel affiché aux directeurs d'agence, blocage automatique, conservation de cinq ans et réutilisation par l'éditeur, information des salariés, RGPD et AI Act en principe) et conditions pour retenir l'outil | 0,5 |

**Réponse attendue**

*3.2 a) – Quatre risques et leur traitement*

Un **risque du SI** est un événement redouté, dont la survenue est incertaine, qui affecterait les objectifs de l'organisation ; on le décrit par ses causes, l'événement et ses conséquences, puis on l'évalue et on le traite (réduire, transférer, éviter, accepter). Le programme demande d'en intégrer trois **dimensions** : **réglementaire** (obligations légales et contractuelles), **éthique** (responsabilité envers les clients, les usagers des ouvrages et les salariés, au-delà de la règle), **technologique** (vulnérabilités, comportement des outils) (a-1).

| Événement redouté | Dimension réglementaire | Dimension éthique | Dimension technologique |
|---|---|---|---|
| **R1. Des données de clients collées dans un outil d'IA générative public sont réutilisées ou divulguées, ou une formule fausse produite par l'outil passe dans une note de calcul** (environ 150 utilisateurs en une semaine) | confidentialité des plans et des données confiés par les clients ; RGPD en principe si des noms ou des contacts sont saisis ; AI Act en principe : ARCAVÈNE doit assurer un niveau suffisant de maîtrise de l'IA de son personnel depuis le 2 février 2025, or personne n'est formé (annexe 3.5) | l'ingénieur qui signe une note de calcul répond de la sécurité d'un ouvrage public et de ses usagers ; utiliser les données d'un client à son insu manque de loyauté envers lui | l'IA générative produit un contenu plausible mais non garanti exact (la formule fausse « très bien présentée ») ; les textes saisis peuvent servir à améliorer le service ; outils hors du SI, sans contrat ni trace |
| **R2. Un logiciel installé sans validation ou non mis à jour sert de porte d'entrée à un attaquant, qui se propage sur le réseau** (environ 90 logiciels non validés, 25 sans mises à jour de sécurité) | obligation de protéger les données personnelles par des mesures de sécurité appropriées (RGPD en principe) et les données confiées par les clients | dimension plus faible : chacun engage l'entreprise et ses collègues par ses installations ; la réactivité des agences ne peut pas se payer de la sécurité de tous | droits d'administrateur pour tous les salariés ; logiciels sans mises à jour ; aucun inventaire tenu par le siège avant mars 2028 ; propagation possible d'un rançongiciel, comme à l'agence n° 4 |
| **R3. Une fraude à l'usurpation d'un fournisseur fait partir un virement vers un compte frauduleux** (trois tentatives, une réussie : 40 k€, la moitié perdue) | dimension plus faible : l'annexe ne donne aucune obligation particulière ; les coordonnées bancaires des fournisseurs sont des données dont l'intégrité doit être protégée ; ARCAVÈNE, victime d'une escroquerie, peut porter plainte dans le cadre de la gestion de l'incident | ne pas faire porter la faute à la seule comptable, que l'organisation laisse seule face au risque ; loyauté envers le vrai sous-traitant, qui attend son paiement | courriels qui imitent la signature et le ton, rendus plus crédibles par l'IA générative ; une seule personne modifie les coordonnées et prépare les virements, sans vérification par un autre canal |
| **R4. Un maître d'ouvrage cesse de confier ses ouvrages à ARCAVÈNE, faute de garanties sur la protection de ses données, ou ARCAVÈNE ne peut pas tenir l'engagement de le prévenir d'un incident dans les 24 heures** | engagements de confidentialité et, demain, questionnaire de sécurité et engagement de prévenir sous 24 heures dans les contrats ; contacts du client protégés par le RGPD en principe | transparence envers un client de vingt ans, qui a appris l'attaque par la presse locale alors que ses plans étaient sur le serveur attaqué | plans dispersés sur dix serveurs, accès larges, aucune détection ni procédure d'incident : ARCAVÈNE ne sait aujourd'hui répondre à aucune de ses questions |

(a-1 pour deux risques, a-2 pour les deux autres.)

**Traitements** (a-3) :
- *R1* — **réduire** : une charte d'usage de l'IA, courte, qui interdit de saisir des données de clients ou des données personnelles dans un outil public et rend obligatoire la vérification humaine de tout calcul ou texte produit par une IA (la note de calcul reste vérifiée et signée par un ingénieur) ; un outil d'IA générative sous contrat, dont les données ne sont pas réutilisées, pour les usages utiles (rédaction, traduction) ; une formation à la maîtrise de l'IA de tous les utilisateurs ; un suivi des usages.
- *R2* — **réduire** : retirer les droits d'administrateur des postes ; un catalogue de logiciels validés, installés par la DSI ou en libre-service, avec une procédure de demande rapide pour garder la réactivité des agences ; désinstaller ou remplacer les 25 logiciels sans mises à jour ; un inventaire tenu à jour.
- *R3* — **réduire** et **transférer en partie** : toute demande de changement de coordonnées bancaires vérifiée par un appel au numéro déjà connu du fournisseur, jamais à celui du courriel ; séparer la modification des coordonnées et la préparation des virements entre deux personnes ; sensibiliser le service comptable aux courriels d'usurpation ; une cyberassurance peut couvrir une partie de la perte, en principe, sans dispenser des mesures.
- *R4* — **réduire** : répondre sans attendre au maître d'ouvrage, avec transparence (ce qui s'est passé, les mesures prises, où sont ses données et qui y accède) ; recenser les données des clients et limiter leur accès aux salariés de l'affaire ; une procédure de gestion des incidents qui prévoit l'information des clients concernés ; ne prendre dans les contrats que des engagements qu'ARCAVÈNE peut tenir, appuyés sur la politique de sécurité (question 3.3).

*3.2 b) – L'outil d'IA de SENTIVÉA*

L'outil relève de l'**apprentissage automatique**, et non de l'IA générative : il apprend, à partir des journaux, le comportement habituel de chaque compte, puis attribue un degré d'anomalie aux nouvelles connexions et opérations ; il ne produit pas de contenu (F13 § 1).

**Apports** (b-1) :
- Il détecte ce que personne ne voyait : pendant l'essai, une connexion à la messagerie depuis l'étranger avec le compte d'une assistante dont le mot de passe avait été volé, et la copie de 15 000 fichiers de plans sur une clé USB la veille d'un départ.
- Il surveille les **opérations sensibles** liées aux autres risques : un changement de coordonnées bancaires (R3), une modification de budget d'heures (question 3.1), une copie massive de fichiers (R4).
- Il travaille en continu, sur tous les comptes, ce qu'un informaticien à mi-temps ne peut pas faire ; il aurait pu signaler la connexion nocturne avec le compte du stagiaire parti, avant le chiffrement du serveur de l'agence n° 4.

**Limites** (b-2) :
- *Trop d'alertes* : environ 600 en quatre semaines, soit environ 150 par semaine, pour une vingtaine d'utiles, environ une sur trente ; l'alerte utile se perd dans le bruit.
- *Un « habituel » mal adapté au métier* : les calculs lancés la nuit, les connexions des inspecteurs depuis les chantiers et le travail du service comptable les jours de clôture sont normaux chez ARCAVÈNE ; l'outil les signale.
- *Personne pour répondre* : M. ESCALDAS, seul, à mi-temps et aux heures de bureau ; l'attaque de l'agence n° 4 a commencé un vendredi à 22 h 40. Une détection sans réponse ne protège pas.
- *Un complément, pas un remède* : l'IA n'est pas infaillible ; elle ne remplace ni la fermeture des comptes des partants, ni la double authentification des accès à distance, ni les sauvegardes hors ligne ; ses alertes sont difficiles à expliquer, et ARCAVÈNE dépendrait de l'éditeur.

**Dimension éthique au regard des données des salariés** (b-3) :
- *Le score de risque de chaque salarié*, recalculé chaque jour et affiché aux directeurs d'agence, transforme un outil de sécurité en outil de surveillance et d'appréciation des personnes ; il stigmatiserait d'abord ceux dont le travail est atypique (ingénieurs qui calculent la nuit, inspecteurs), ce qui est un biais ; dans une SCOP dont les salariés sont associés, il ruinerait la confiance.
- *Le blocage automatique* d'un compte décide sans humain : un inspecteur bloqué sur un chantier ou le service comptable bloqué un jour de clôture ; toute mesure lourde doit rester une décision humaine.
- *Les données* : les journaux de connexion sont des données personnelles des salariés. En principe (RGPD, annexe 3.5), ils ne sont traités que pour la finalité de sécurité, limités au nécessaire, conservés pendant une durée limitée fixée par ARCAVÈNE, protégés, et les salariés sont informés ; une conservation de cinq ans et une réutilisation par l'éditeur pour ses propres besoins vont à l'encontre de ces principes.
- *L'AI Act*, en principe : ARCAVÈNE, qui utiliserait l'outil, doit assurer un niveau suffisant de maîtrise de l'IA des personnes qui l'exploitent ; aucun classement de l'outil n'est attendu.

**Conditions pour le retenir** (b-3) : d'abord les mesures de base (comptes fermés au départ, double authentification des accès à distance, sauvegardes hors ligne) ; un usage limité à la sécurité, sans score individuel affiché aux managers ; pas de blocage automatique, ou seulement une mesure légère et réversible (nouvelle authentification demandée) dans des cas sans ambiguïté, toute autre décision restant humaine ; une durée de conservation courte fixée par ARCAVÈNE et l'interdiction contractuelle de réutiliser les journaux ; l'information des salariés ; un traitement des alertes organisé, y compris la nuit et le week-end (astreinte ou prestataire de surveillance) ; un second essai qui intègre les rythmes du métier, avec un objectif de part d'alertes utiles ; la formation de ceux qui exploitent l'outil.

**Réponses tolérées**
- Autres risques justes tirés de l'annexe 3.2 A, si chacun est formulé comme un événement et analysé dans les trois dimensions : erreur dans un ouvrage due à un calcul vérifié par une IA (R1 scindé en deux), arrêt d'activité d'une agence par un rançongiciel entré par un logiciel non validé.
- Une dimension présentée comme faible ou sans objet pour un risque, si cela est justifié.
- Refus argumenté de l'outil à ce stade (aucun moyen de traiter les alertes), si les apports sont reconnus et les conditions d'une adoption ultérieure indiquées.
- Mention d'une analyse comportementale des utilisateurs ou d'une surveillance des événements de sécurité, citées en principe.
- Remarque que le score individuel affiché aux managers rapprocherait l'outil des usages d'évaluation des salariés, soumis à des obligations plus fortes puisque les obligations dépendent du niveau de risque (annexe 3.5), à condition que l'outil ne soit pas classé.

**Erreurs fréquentes**
- *Risque formulé comme un manque* (« pas de charte ») et non comme un événement redouté ; *dimensions juxtaposées sans faits de l'annexe* (`JUR-T01`).
- *Traitements techniques détaillés* (paramétrage, outils nommés) — non attendus (`JUR-T12`).
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`) ; *IA présentée comme infaillible*, ou *apports sans limites*, ou l'inverse (`ET-19`).
- *Analyse juridique* (bases légales, droits des personnes, sanctions) ou *classement de l'outil au regard de l'AI Act* — non attendus.
- *Surveillance des salariés acceptée sans discussion*, au motif de la sécurité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du SI et traitements | événement redouté, dimensions, réduire, transférer, éviter, accepter ; shadow IT ; usurpation et changement de coordonnées bancaires | F12 § 0, § 3 et § 5 | notion de cours |
| IA de détection et IA générative | apprentissage automatique, hallucination, confidentialité, faux positifs, biais, explicabilité, charte d'usage | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA du personnel | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | en vigueur ; application générale depuis le 02/08/2026 |
| RGPD | finalité, minimisation, durée de conservation limitée, sécurité, information des personnes | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – La politique de sécurité du système d'information et son pilotage (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ». Limites : aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme ; l'organisation de la DSI n'est pas à traiter ; aucune analyse juridique ; NIS 2 n'est pas un thème.

**Annexes mobilisées** : annexe 3.3 (chronologie du rançongiciel, note de la présidente-directrice générale), annexe 3.2 (pour les risques à couvrir), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (siège et neuf agences, conseil d'administration de 12 membres, comité de direction, douze informaticiens dont quatre en agence, référents informatiques, SI).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs, périmètre, principes, organisation, règles, contrôle ; distincte de la charte) et résilience organisationnelle définie, appliquées à ARCAVÈNE | 0,5 |
| a-2 | Principes (CID et traçabilité appliqués, socle commun à tous les sites, approche par les risques, moindre privilège, règles courtes) et périmètre (siège, neuf agences, toutes les applications, les données des clients et des salariés, les personnes), justifiés par l'annexe | 0,5 |
| a-3 | Engagements du siège (sauvegardes avec copie hors ligne et restauration éprouvée, comptes, accès à distance, logiciels validés, incidents, sensibilisation), chacun relié à un fait | 0,5 |
| a-4 | Engagements des agences (application du socle sous la responsabilité du directeur d'agence, départs signalés, achats et installations validés, référent relais, signalement des incidents, exercices) | 0,5 |
| a-5 | Résilience organisationnelle : objectifs de deux jours ouvrés et d'une journée de travail traduits en exigences, chaîne de décision et cellule de crise, fonctionnement dégradé, exercices, signalement de la violation de données en principe | 0,5 |
| b-1 | Instances et leur rôle (conseil d'administration, comité de direction, comité de sécurité, responsable de la sécurité, référents) et revue annuelle de la politique, présentée au conseil d'administration | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux faiblesses de l'annexe | 0,5 |

**Réponse attendue**

*3.3 a) – La politique de sécurité du système d'information d'ARCAVÈNE*

La **politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité de l'organisation, son périmètre, ses principes, l'organisation des responsabilités, les règles à respecter et le dispositif de contrôle ; elle est déclinée en une charte opposable aux utilisateurs et en procédures. Elle ne se confond pas avec la charte informatique, qui n'en est qu'une déclinaison (F12 § 1). La **résilience organisationnelle** est la capacité de l'organisation à anticiper une crise, à l'absorber en maintenant ses activités essentielles, puis à revenir à la normale et à en tirer les leçons ; elle tient autant aux décisions, aux rôles et aux procédures qu'à la technique (a-1). Chez ARCAVÈNE, qui n'a jamais écrit de PSSI et dont la charte de 2014 ignore le nuage et l'IA, la politique doit être soumise au conseil d'administration de septembre 2028.

**Principes** (a-2) :
1. **Confidentialité, intégrité, disponibilité et traçabilité**, appliquées au métier : confidentialité des plans confiés par les clients (maître d'ouvrage de l'annexe 3.2) ; intégrité des notes de calcul et des heures ; disponibilité des plans et des notes de calcul, sans lesquels une agence s'arrête (deux semaines à l'agence n° 4) ; traçabilité de chaque action par un compte nominatif (compte du stagiaire, comptes partagés).
2. **Un socle commun obligatoire** pour le siège et les neuf agences, que chaque agence peut renforcer mais jamais alléger : il remplace les règles propres à chaque agence (sauvegardes faites « quand il y pense », accès à distance par simple mot de passe dans trois agences).
3. **Une approche par les risques et proportionnée** : les priorités découlent de l'analyse des risques (question 3.2) et sont revues chaque année ; ISO/IEC 27001:2022 sert de cadre de référence, en principe, sans démarche de reconnaissance formelle.
4. **Le moindre privilège** : chacun n'a que les droits utiles à son travail (droits d'administrateur généralisés, accès de tous à tout le serveur de l'agence).
5. **Des règles courtes, connues et appliquées** par tous, salariés, stagiaires et prestataires, comme le demandent les associés (« pas de classeur que personne ne lit »).

**Périmètre** (a-2) : le siège et les neuf agences ; toutes les applications, communes ou achetées par les agences (GESTARC, logiciels de calcul et de maquette, application d'inspection et tablettes, serveurs de fichiers et de calcul, messagerie et bureautique en nuage, tableurs, outils d'IA) ; les données des clients (plans, notes de calcul, rapports) et les données personnelles des salariés et des contacts ; toutes les personnes qui accèdent au SI, y compris à distance et depuis les chantiers.

**Engagements du siège** (a-3), portés par la DSI :
- sauvegarder chaque jour tous les serveurs, avec une copie déconnectée du réseau, et tester la restauration de chaque serveur au moins une fois par an (disque relié au serveur chiffré lui aussi, dernière copie hors ligne de trois mois) ;
- gérer les comptes de façon centralisée : création et fermeture liées aux arrivées et aux départs, y compris des stagiaires, signalés par la direction des ressources humaines (compte du stagiaire parti en septembre 2027) ;
- protéger tout accès à distance et la messagerie par une double authentification, en principe et sans paramétrage détaillé ;
- tenir le catalogue des logiciels validés et leurs mises à jour ;
- organiser la détection et la gestion des incidents, avec un numéro unique et une astreinte (le directeur de l'agence n° 4 ne savait pas qui prévenir) ;
- refondre la charte, intégrant le nuage et l'IA, et sensibiliser chaque année tous les salariés.

**Engagements des agences** (a-4), sous la responsabilité de chaque directeur d'agence :
- appliquer le socle commun et en rendre compte lors de la revue annuelle ;
- signaler sans délai les arrivées et les départs, stagiaires compris ;
- ne plus acheter ni installer de logiciel sans validation, par une procédure rapide qui garde leur réactivité ;
- désigner le référent informatique comme relais de la sécurité, avec un temps prévu ;
- faire signer la charte et suivre la sensibilisation à tous leurs salariés ;
- signaler immédiatement tout incident et participer aux exercices ;
- limiter l'accès aux données des clients aux salariés de l'affaire.

**Résilience organisationnelle** (a-5) :
- *Des objectifs fixés par le métier* : une agence ne doit pas rester plus de deux jours ouvrés sans ses plans et ses notes de calcul (durée maximale d'interruption) ni perdre plus d'une journée de travail (perte de données maximale admissible) ; d'où une sauvegarde au moins quotidienne, une copie hors ligne et une restauration éprouvée en moins de deux jours, contre deux semaines d'arrêt et trois mois de travail perdus en février 2028.
- *Une chaîne de décision écrite et une cellule de crise* (présidente-directrice générale, DSI, responsable de la sécurité, directeur d'agence concerné, directrice technique, direction administrative et financière) : qui isole le serveur (le référent ou l'informaticien, immédiatement), qui prévient les clients, qui décide face à une rançon (la présidente-directrice générale ; le principe est de ne pas payer), qui signale l'incident.
- *Le signalement* : la copie des comptes rendus d'entretien des salariés et du fichier des contacts des clients est une violation de données ; en principe, elle est consignée dans le registre des violations et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes (annexe 3.5) ; les clients concernés sont informés selon leurs contrats.
- *Un fonctionnement dégradé préparé* : comment poursuivre les affaires urgentes sans le serveur de l'agence (copie de secours consultable depuis une autre agence, priorités entre affaires).
- *Des exercices annuels* : perte simulée du serveur d'une agence, restauration réelle, retour d'expérience. ISO 22301:2019 peut servir de cadre de référence, en principe.

*3.3 b) – Le pilotage de la politique*

**Instances et rôles** (b-1) :

| Instance ou acteur | Rôle dans la politique |
|---|---|
| Conseil d'administration | approuve la PSSI en septembre 2028, reçoit chaque année le bilan de la sécurité et les indicateurs ; en rend compte aux associés |
| Comité de direction | porte la politique, arbitre les moyens et les dérogations importantes, suit les indicateurs chaque trimestre |
| Comité de sécurité du SI (DSI, responsable de la sécurité, directeur des agences, directrice technique, directrice administrative et financière, directeur des ressources humaines, un représentant des référents) | chaque mois au début, puis chaque trimestre : suit les incidents, le plan d'action et l'application du socle dans les agences, prépare la revue annuelle |
| Responsable de la sécurité du SI | pilote la politique au quotidien, conduit l'analyse des risques, la gestion des incidents, la sensibilisation et les exercices ; son temps à mi-temps est à revoir |
| Directeurs d'agence et référents | appliquent le socle dans leur agence et font remonter les incidents et les difficultés |

**Revue** (b-1) : une revue annuelle, conduite par le responsable de la sécurité à partir des indicateurs, des incidents, des exercices et, le cas échéant, d'un audit interne ; présentée au comité de direction, puis au conseil d'administration ; une revue anticipée après tout incident grave ou tout changement important (passage au nuage, nouvel outil d'IA) ; la politique est versionnée et améliorée à chaque cycle, dans l'esprit de l'amélioration continue d'ISO/IEC 27001:2022.

**Deux indicateurs** (b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de restaurations réussies dans les délais | restaurations de serveurs réussies en moins de deux jours ouvrés avec moins d'une journée de données perdues / restaurations testées | registre des tests de restauration tenu par la DSI | trimestrielle | 100 %, chacun des dix serveurs de fichiers étant testé au moins une fois par an | processus |
| Taux de sites conformes au socle commun | sites (siège et agences) dont la revue annuelle constate le respect de toutes les règles du socle / 10 sites | revue annuelle de sécurité (auto-évaluation des agences vérifiée par le responsable de la sécurité) | annuelle | 10 sur 10 fin 2029 | gouvernance |

**Réponses tolérées**
- Autres indicateurs complets et reliés à l'annexe : part des salariés sensibilisés dans l'année (axe apprentissage) ; délai moyen de fermeture du compte d'un salarié ou d'un stagiaire parti (cible : le jour du départ) ; part des accès à distance protégés par une double authentification (cible 100 %) ; part des logiciels installés figurant au catalogue.
- Responsable de la sécurité rattaché à la présidente-directrice générale ou à la DSI, si son rôle et ses moyens sont précisés.
- Politique présentée en axes ou en chapitres, si les principes, le périmètre, les engagements du siège et des agences et la résilience y figurent.
- Mention des notions de plan de continuité et de plan de reprise pour présenter la résilience, si elles ne sont pas confondues.
- Recommandation de consigner dès maintenant l'incident de février dans le registre des violations et d'apprécier, en principe, s'il faut encore le notifier, sans analyse juridique.
- Effacement sécurisé des données des clients avant toute sortie d'une station ou d'un disque (reprise, don, mise au rebut), présenté comme un engagement du siège.

**Erreurs fréquentes**
- *PSSI confondue avec la charte informatique* (`ET-27`) ; *politique réduite à des mesures techniques* (`JUR-T12`).
- *Engagements génériques*, sans lien avec le rançongiciel de l'agence n° 4, les sauvegardes et le compte du stagiaire (`JUR-T08`).
- *Indicateurs incomplets* (sans source, fréquence ou cible) ou *génériques* (`ET-18`).
- *Plan de continuité et plan de reprise confondus*, ou objectifs de reprise inversés (`ET-02`, `ET-03`).
- *Démarche de reconnaissance formelle d'une norme* ou *organisation de la DSI* développées — non attendues.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| PSSI | objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle ; charte ; acteurs | F12 § 1 | notion de cours |
| Continuité et résilience | durée maximale d'interruption, perte de données maximale, sauvegardes hors ligne, exercices, gestion de crise | F12 § 4 et § 5 | notion de cours |
| ISO/IEC 27001:2022 | norme d'exigences d'un système de management de la sécurité de l'information, approche par les risques, amélioration continue | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | norme d'exigences d'un système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | violation de données, registre, notification en 72 heures | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – La stratégie du système d'information responsable (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun chiffrage ; aucun cadre de durabilité appliqué à ARCAVÈNE ; normes environnementales techniques seulement illustratives.

**Annexes mobilisées** : annexe 3.4 (serveurs de calcul, stations graphiques, maquettes, absence de mesure, attentes des associés et des clients publics), annexe 3.5 (loi REEN, RGESN) et annexe 1.1 (deux serveurs de calcul au siège, stations graphiques, serveurs de fichiers dans chaque agence, objectifs 3 et 4 d'« ARCAVÈNE 2032 », 310 associés, clients pour moitié des collectivités).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Sobriété numérique (questionner le besoin avant l'efficacité, pas seulement l'énergie) et durabilité du SI (impact réduit sur tout le cycle de vie, fabrication comprise, et effets sociaux) définies ; stratégie reliée au quatrième objectif d'« ARCAVÈNE 2032 » et intégrée à la gouvernance du SI | 0,5 |
| a-2 | Principe appliqué au calcul (capacité existante mieux utilisée, variantes au juste besoin avant tout troisième serveur), justifié par l'annexe | 0,5 |
| a-3 | Principe appliqué aux stations graphiques (durée de vie allongée, équipement adapté à l'usage, réemploi tracé), justifié par l'annexe | 0,5 |
| a-4 | Principe appliqué aux maquettes (ne conserver que l'utile : versions, doublons, règle de deux ans appliquée), justifié par l'annexe | 0,5 |
| b-1 | Réponse aux associés (charte des valeurs, association aux décisions, conditions de travail des projeteurs, réemploi solidaire) et aux clients publics (politique écrite, engagements et indicateurs mesurés, sans affichage non vérifié) | 0,5 |
| b-2 | Exigences mobilisables en principe : loi REEN (sensibilisation, limitation du renouvellement, écoconception, centres de données) et stratégie des collectivités de plus de 50 000 habitants, RGESN pour le futur suivi numérique des ouvrages ; RSE intégrée à la gouvernance | 0,5 |

**Réponse attendue**

*3.4 a) – Trois principes de durabilité et de sobriété*

La **sobriété numérique** consiste à questionner le besoin avant de chercher l'efficacité : renoncer à un usage, à un équipement ou à une donnée inutiles, dimensionner au juste besoin ; elle ne se réduit pas aux économies d'énergie. La **durabilité du SI** vise à réduire son impact environnemental sur tout son cycle de vie, de la fabrication des équipements, souvent le premier poste, à leur fin de vie, en passant par l'usage, et à en assumer les effets sociaux (F14 § 1 et § 3) (a-1). La stratégie répond au quatrième objectif d'« ARCAVÈNE 2032 » ; elle est intégrée aux décisions du SI (achats, projets, règles de conservation), et non ajoutée à côté. Elle commence par mesurer : ARCAVÈNE ne dispose aujourd'hui d'aucun chiffre.

**Trois principes** :

| Principe | Domaine | Faits de l'annexe 3.4 | Application |
|---|---|---|---|
| **Calculer au juste besoin avant d'ajouter de la capacité** (sobriété) (a-2) | calcul | serveurs occupés à environ 90 % la nuit et à environ 10 % le jour ; une dizaine de variantes complètes pour en retenir une ; calcul complet relancé à chaque petite modification ; troisième serveur demandé pour 2029 | utiliser la capacité libre le jour (calculs planifiés et étalés), dégrossir les variantes par des modèles simplifiés avant le calcul complet, recalculer seulement ce qui change ; le troisième serveur n'est décidé qu'après ces mesures, si le besoin demeure |
| **Allonger la durée de vie et adapter l'équipement à l'usage** (durabilité) (a-3) | stations graphiques | 240 stations renouvelées tous les trois ans, soit environ 80 par an, quel que soit leur état ; 90 ne servent qu'à la bureautique et à la consultation ; logiciels compatibles avec des stations de cinq ans ; reprise opaque | renouveler selon l'état et le besoin, avec une durée cible de cinq ans, soit environ 50 achats par an au lieu de 80, environ 40 % de moins ; à leur renouvellement, remplacer les 90 stations peu sollicitées par des postes ordinaires ; mettre à niveau plutôt que remplacer ; donner une seconde vie tracée aux stations réformées (réemploi après effacement sécurisé des données des clients, puis recyclage contrôlé) |
| **Ne conserver que ce qui est utile** (sobriété des données) (a-4) | maquettes | environ 20 To de maquettes sur 30 To ; 25 versions complètes par ouvrage, sur la station et sur le serveur ; règle de destruction à deux ans jamais appliquée ; copies complètes chaque semaine ; disques achetés par six agences | une version de référence par étape clé au lieu d'une copie complète à chaque enregistrement, sans double copie station et serveur ; appliquer la règle de deux ans déjà fixée ; ne copier chaque semaine que ce qui a changé ; arrêter les achats de disques |

*3.4 b) – Les attentes des associés et des clients, et les exigences mobilisables*

**Les associés** (b-1) : la stratégie traduit leur charte des valeurs (« ouvrages durables et sobres en matériaux ») dans leur propre outil de travail : « des ponts pour cent ans » appellent des stations gardées plus longtemps. Elle est présentée en réunions d'associés et approuvée par le conseil d'administration, avec un bilan annuel, et des associés volontaires participent à un groupe du numérique responsable. Son volet social répond au projeteur : allonger la durée de vie ne doit pas ralentir le travail ; les stations les plus récentes vont aux usages de calcul et de maquette les plus lourds. Le don des stations réformées à des lycées professionnels de la métropole, proposé par deux associés, donne une seconde vie aux équipements et une dimension solidaire à la stratégie.

**Les clients publics** (b-1) : ARCAVÈNE rédige une politique de numérique responsable courte, qu'elle joint à ses offres : ses engagements (durée de vie des stations, sobriété du calcul et des données, réemploi), ses premières actions et des indicateurs qu'elle mesure réellement (durée de vie moyenne des stations, volume de données stocké, part des équipements réemployés). Elle n'affiche aucun chiffre d'empreinte qu'elle n'a pas mesuré : un engagement non vérifiable affaiblirait sa crédibilité auprès de la métropole.

**Les exigences mobilisables, en principe** (b-2) :
- *La loi REEN* : ses axes donnent la trame de la stratégie : sensibiliser les salariés au numérique responsable ; limiter le renouvellement des terminaux, ici les stations ; écoconcevoir les services numériques ; rendre les centres de données moins énergivores, ici les serveurs de calcul et la salle du siège. Elle impose aussi aux communes et à leurs groupements de plus de 50 000 habitants une stratégie numérique responsable depuis le 1er janvier 2025, ce qui explique la demande de la métropole de Brécéval et des deux autres collectivités ; cette obligation vise ces collectivités, non ARCAVÈNE.
- *Le RGESN, version 2 (2024)* : il s'applique au futur service de suivi numérique promis aux maîtres d'ouvrage par le troisième objectif d'« ARCAVÈNE 2032 », à écoconcevoir dès sa conception, notamment pour qu'il reste utilisable sur des équipements anciens.
- *La RSE* : la stratégie relève de la responsabilité sociétale de la SCOP ; elle est intégrée à la gouvernance du SI (décisions d'achat, projets, indicateurs suivis par le comité de direction), sans qu'un cadre de durabilité soit à appliquer.

**Réponses tolérées**
- Autres principes justes, si les trois domaines sont couverts et chaque principe justifié : mutualiser les serveurs de calcul entre agences et projets ; acheter selon des critères de durabilité, de réparabilité et de reprise ; mesurer avant d'agir.
- Durée de vie cible de quatre ans, ou renouvellement seulement selon l'état, si l'effet sur les achats est expliqué.
- Distinction du Green IT et de l'IT for green présentée en complément, si la sobriété reste définie comme le questionnement du besoin.
- Mention de l'EcoIndex pour apprécier plus tard la sobriété du futur service de suivi numérique, sans indicateur détaillé.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* (éteindre les serveurs la nuit, alors qu'ils y sont pleinement utilisés) (`ET-12`).
- *Empreinte du SI réduite à l'électricité*, sans la fabrication et la durée de vie des stations (`ET-38`).
- *Chiffres de l'empreinte du numérique cités de mémoire*, ou *calcul d'empreinte* — non attendus.
- *Stockage et archivage confondus* : déplacer les maquettes sur un autre support ne remplace pas la suppression des versions inutiles.
- *Durabilité traitée comme un ajout marginal*, hors des achats, des projets et de la gouvernance du SI (`JUR-T11`) ; *principes génériques*, sans les faits de l'annexe (`JUR-T01`).
- *Cadre de durabilité appliqué à ARCAVÈNE* — non attendu.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Sobriété numérique et durabilité | questionner le besoin, cycle de vie, actions par domaine (matériel, hébergement, logiciels, usages) | F14 § 1 et § 3 | notion de cours |
| Loi REEN | sensibilisation, limitation du renouvellement des terminaux, écoconception, centres de données, stratégie des collectivités de plus de 50 000 habitants | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
