# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 99 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0 et § 1.1, définition de l'audit du SI et critères de performance et de conformité ; § 3.2, piste d'audit), F11 blockchain et cryptoactifs (§ 1, consensus et énergie ; § 2.3, limites ; § 3.1, ce que MiCA régit ; § 3.4, ISO 22739), la fiche commune `commun/fiches/sapin2_lcbft_mica.md` (§ 3.3, agrément des prestataires ou notification pour les établissements de crédit ; § 3.4, fin de la période transitoire), F12 sécurité et résilience (§ 1, CID et traçabilité ; § 2, ISO/IEC 27001:2022 ; § 4, PCA, PRA, durée d'interruption et perte de données admissibles, ISO 22301 ; § 5, gestion d'incident et notifications ; § 7, DORA), F14 numérique responsable (§ 2, loi REEN et RGESN ; § 3, Green IT, sobriété et actions par domaine ; § 5, cloud et centres de données), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre ; § 5, prestataires qui traitent des données pour le compte de la banque ; § 6, violation de données ; § 7, transferts hors de l'Union en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1,5 point, environ 7 minutes), une copie peut évaluer chaque option en deux ou trois lignes.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les critères de l'audit du centre de relation client | `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2,5 |
| 3.2 Des cryptoactifs dans l'offre de la banque ? | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1,5 |
| 3.3 Après la panne du 14 septembre 2028 : ce que les textes et la norme apportent | `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3 |
| 3.4 Surveiller les outils de la banque et préparer la reprise | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3,5 |
| 3.5 Un système d'information sobre, fidèle aux valeurs coopératives | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (critère d'audit, apports et limites des cryptoactifs, MiCA et ISO 22739, règlement et norme, DORA, ISO/IEC 27001:2022, violation de données au sens du RGPD, journalisation et centre de supervision, PCA et PRA, durée d'interruption et perte de données admissibles, sobriété et Green IT) environ 2,5 points (la moitié des items 3.1-1, 3.2-2, 3.3-1, 3.3-2, 3.3-4, 3.3-5, 3.4 a-1, 3.4 a-2, 3.4 b-1 et 3.5-1) ; analyse des annexes et recommandations environ 11,5 points, soit environ 82 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Les critères de l'audit du centre de relation client (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. » (critères d'audit, points de contrôle, preuves ; conformité au RGPD : registre, délégué à la protection des données, prestataires ; piste d'audit). Limites : ni démarche complète de la mission, ni facteurs de succès de l'audit, ni constat ou diagnostic rédigé, ni note de synthèse ; aucun audit légal ; aucun test technique de sécurité.

**Annexes mobilisées** : annexe 3.1 (lettre de mission, note de la responsable du centre, avis de la déléguée à la protection des données), annexe 3.6 (RGPD) et annexe 1.1 (centre de relation client de 60 conseillers, téléphonie et outil de suivi des demandes loués en ligne, nombreux tableurs, premier et deuxième objectifs de « Proches et engagés 2032 »).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critère d'audit défini (référence fixée à l'avance, au regard de laquelle l'auditeur apprécie une situation : objectif de service, règle interne, norme ou texte) et distingué du point de contrôle (ce que l'on vérifie) et de la preuve (l'élément vérifiable qui fonde la conclusion) ; critères rattachés aux quatre attentes de la lettre de mission | 0,5 |
| 2 | Efficacité : point de contrôle tiré de l'annexe (82 % des appels décrochés pour un objectif de 90 %, attente de plus de dix minutes le lundi matin, rappel promis sous 24 heures et jamais mesuré) et preuve à rechercher (statistiques horodatées de la téléphonie sur une période, rapprochement des messages laissés et des rappels faits) | 0,5 |
| 3 | Fiabilité : point de contrôle (le taux de « 95 % des demandes traitées en 48 heures » n'est calculé que sur deux tiers des demandes ; un tiers suivi dans des tableurs à numérotation propre) et preuve (taux recalculé sur l'ensemble des demandes, outil et tableurs, rapprochement des volumes de contacts et de demandes, règle de calcul écrite) | 0,5 |
| 4 | Sécurité : point de contrôle (identification des appelants par le seul nom et la date de naissance, 14 fraudes par modification du numéro de téléphone, faux conseillers bien renseignés, tableurs et enregistrements largement accessibles) et preuve (procédure d'identification écrite, examen des 14 dossiers, échantillon de modifications de coordonnées, droits d'accès au disque partagé et aux enregistrements, traces d'accès) | 0,5 |
| 5 | Conformité au RGPD : point de contrôle (registre incomplet, enregistrements conservés sans limite, contrat de l'éditeur jamais examiné, hébergement « en Europe » et assistance hors de l'Union) et preuve (registre, durées de conservation fixées et purges effectives, contrat de l'éditeur et ses clauses sur les données, pays d'hébergement et accès de l'assistance attestés) | 0,5 |

Les items 2 à 5 rémunèrent chacun un critère appliqué (point de contrôle tiré de l'annexe et preuve). Un critère sans fait de l'annexe ou sans preuve vérifiable vaut au plus la moitié de l'item.

**Réponse attendue**

Un **critère d'audit** est la référence, fixée avant les travaux, au regard de laquelle l'auditeur apprécie une situation : un objectif de service, une règle interne, une norme, un texte. Il doit être explicite et mesurable, et accepté par l'audité. Pour chaque critère, l'auditeur retient des **points de contrôle**, c'est-à-dire ce qu'il vérifie, et recherche des **preuves**, c'est-à-dire des éléments vérifiables (données, documents, traces, échantillons) qui fondent sa conclusion (F10 § 0 et § 1.1). La lettre de mission du conseil d'administration fixe quatre attentes : le service promis aux clients, la fiabilité des chiffres présentés au comité de direction, la protection contre la fraude et la protection des données personnelles. Elles correspondent aux quatre critères demandés (item 1).

| Critère | Ce que le critère exige au centre | Point de contrôle tiré de l'annexe 3.1 | Preuve à rechercher |
|---|---|---|---|
| **Efficacité** (item 2) | le centre tient la promesse de service faite aux clients et l'objectif qu'il s'est fixé | **taux d'appels décrochés** : 82 % de janvier à septembre 2028, pour un objectif de 90 % ; attente moyenne de trois minutes, mais plus de dix minutes le lundi matin ; **rappel sous 24 heures** promis sur le site, jamais mesuré, noté sur papier ou dans un tableur | statistiques horodatées de la téléphonie (appels reçus, décrochés, abandonnés, par jour et par tranche horaire) sur une période significative ; rapprochement d'un échantillon de messages laissés et des rappels effectivement passés, avec leurs dates et heures ; comparaison avec les effectifs présents par tranche horaire |
| **Fiabilité** (item 3) | les chiffres produits sont exhaustifs, exacts et vérifiables | le **taux de « 95 % des demandes traitées en 48 heures »** du rapport mensuel n'est calculé que sur les demandes de l'outil, soit environ deux tiers des 150 000 demandes annuelles ; le dernier tiers, souvent le plus complexe, est suivi dans des tableurs tenus par chaque équipe, avec leur propre numérotation | taux recalculé par l'auditeur sur l'ensemble des demandes (outil et tableurs) d'un mois donné ; rapprochement entre les contacts traités et les demandes ouvertes ; règle de calcul écrite de l'indicateur (début, fin, exclusions) ; piste d'audit d'une demande, de son ouverture à sa clôture (F10 § 3.2) |
| **Sécurité** (item 4) | l'identité de l'appelant est vérifiée avant toute opération sensible et les informations des clients sont protégées (confidentialité, intégrité, traçabilité) | **identification par le seul nom et la date de naissance**, que les fraudeurs trouvent sur les réseaux sociaux : 14 modifications frauduleuses du numéro de téléphone suivies de virements, environ 0,3 M€ de pertes ; une soixantaine de clients appelés par de **faux conseillers** qui connaissaient leurs dernières demandes ; **tableurs** sur un disque partagé accessible à tout le siège ; **enregistrements** fournis à un conseiller sur simple demande orale | procédure écrite d'identification et de modification des coordonnées (contre-appel, question supplémentaire, confirmation par la banque en ligne) ; examen des 14 dossiers de fraude ; échantillon de modifications de numéros de téléphone ; liste des personnes qui accèdent au disque partagé et aux enregistrements ; traces des consultations et des extractions, pour rechercher l'origine des informations des faux conseillers |
| **Conformité au RGPD** (item 5) | les traitements sont inscrits au registre, limités à leur finalité, conservés pour une durée définie et confiés à des prestataires encadrés par contrat (annexe 3.6) | le **registre** ignore l'enregistrement des appels et les tableurs ; **aucune durée de conservation** : environ quatre millions d'enregistrements gardés sans limite ; le **contrat de l'éditeur** n'a jamais été vu par la déléguée à la protection des données ; l'éditeur annonce un hébergement « en Europe » et une assistance installée **hors de l'Union**, sans que le contrat précise le pays d'hébergement ni les accès de l'assistance | fiches du registre (finalité, données, destinataires, durée de conservation, mesures de sécurité) ; règle de conservation adoptée et preuve des suppressions effectives ; contrat de l'éditeur et ses clauses relatives aux données (instructions, sécurité, sort des données en fin de contrat, accès depuis l'étranger) ; attestation du pays d'hébergement ; avis écrit de la déléguée à la protection des données |

Les quatre critères se recoupent : la fraude au faux conseiller est un risque de sécurité, mais aussi, si les informations venaient des tableurs, une violation de données ; un indicateur fiable est la condition pour juger l'efficacité. L'audit portera sur le centre et ses outils, sans test technique de sécurité ; les constats seront rédigés après les travaux.

**Réponses tolérées**
- Autres points de contrôle tirés de l'annexe, s'ils sont reliés au bon critère : attente du lundi matin (efficacité) ; numérotations multiples des tableurs (fiabilité) ; écoute des enregistrements par les superviseurs sans règle d'accès (sécurité ou RGPD) ; usage des enregistrements au-delà de la formation et de la preuve (RGPD).
- Efficience mentionnée en plus des quatre critères (moyens mis en œuvre au regard du service rendu), sans être exigée.
- Preuves formulées comme des diligences (entretien, observation d'appels, revue documentaire, analyse de données sur un échantillon), si chacune est rattachée à un point de contrôle.
- Critère de conformité au RGPD illustré par le rôle de la déléguée à la protection des données (associée, informée, avis écrit).

**Erreurs fréquentes**
- *Critères récités sans application* au centre de relation client (« l'audit vérifiera l'efficacité ») ou points de contrôle sans preuve vérifiable (`JUR-T01`, `ET-39`).
- *Démarche complète de la mission*, facteurs de succès de l'audit ou constats rédigés à la place des critères demandés (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Test technique de sécurité proposé comme preuve* — hors programme.
- *Dérive vers le droit des données personnelles* (droits des personnes, base légale, pouvoirs de l'autorité de contrôle) — non attendue.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, critères de performance et de conformité | critère, point de contrôle, preuve ; efficacité, fiabilité, sécurité, conformité ; piste d'audit | F10 § 0, § 1.1 et § 3.2 | notion de cours |
| RGPD | registre des traitements, durée de conservation, prestataires, délégué à la protection des données, transferts hors de l'Union en principe | `rgpd` ; F15 § 1, § 2, § 5 et § 7 | applicable depuis le 25/05/2018 |

---

### 3.2 – Des cryptoactifs dans l'offre de la banque ? (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO ». Limites : aucun cryptoactif à classer dans une catégorie juridique ; aucune analyse juridique ; aucune obligation de vigilance sur l'origine des fonds ; aucun développement de chaîne de blocs ; ni typologie des applications, ni comparaison avec une base centralisée.

**Annexes mobilisées** : annexe 3.2 (note de la directrice du marché des particuliers, trois options, positions), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (deuxième et quatrième objectifs de « Proches et engagés 2032 », banque coopérative et sociétaires, NOVELLAN qui fournit l'application).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Opportunités et risques des trois options, pour les clients et pour la banque, appréciés à partir de l'annexe (35 M€ virés par environ 7 000 clients, une quarantaine de fraudes ; volatilité ; conservation des clés ; dépendance envers KRYVALE et NOVELLAN ; compétences absentes et deux ans de projet pour l'offre propre ; valeurs coopératives), y compris l'empreinte énergétique (preuve de travail très consommatrice, preuve d'enjeu bien plus sobre) | 0,5 |
| 2 | MiCA en principe : ce qu'il encadre (offre au public, jetons stables, agrément et règles des prestataires) appliqué aux options (KRYVALE agréé ; vérification de l'agrément comme message de prévention ; ancien statut français clos depuis le 01/07/2026 ; banque qui peut fournir ces services après notification) et ce qu'il ne fait pas (il ne supprime ni la volatilité ni les pertes) ; ISO 22739 : vocabulaire commun, non norme d'exigences | 0,5 |
| 3 | Recommandation motivée (par exemple l'option 2 encadrée et complétée par la prévention de l'option 1 : plafond par client, information sur les risques, choix des cryptoactifs proposés en écartant ceux validés par preuve de travail, conditions posées à KRYVALE ; option 3 écartée) | 0,5 |

**Réponse attendue**

*Les trois options* (item 1)

| Option | Opportunités | Risques et limites |
|---|---|---|
| **1. Refuser et prévenir** | cohérente avec la prudence d'une banque coopérative et avec la question de la présidente sur les placements spéculatifs ; aucun risque de conservation ni de dépendance ; coût faible ; la prévention protège les clients contre les fausses plateformes (une quarantaine de fraudes, environ 1 M€ perdus en 2027) ; aucune énergie consommée du fait de la banque | les 7 000 clients et les 35 M€ virés en 2027, deux fois plus qu'en 2025, continuent de partir vers d'autres plateformes, parfois frauduleuses ; la banque n'accompagne pas les « nouveaux usages » comme le veut le deuxième objectif ; risque de perdre la relation avec les clients de moins de 40 ans (70 % de ces clients) ; l'empreinte énergétique n'est pas évitée, seulement déplacée hors de la banque |
| **2. Offre de KRYVALE en marque blanche** | les clients achètent depuis l'application de leur banque, auprès d'un prestataire agréé, plutôt que sur des plateformes inconnues ; la banque peut plafonner le montant par client et garde la relation ; mise en service rapide (six mois après l'adaptation de l'application) ; revenu tiré des frais ; NOVELLAN peut mutualiser l'adaptation avec deux autres banques | les clients restent exposés à la **volatilité** et peuvent perdre leur mise ; **KRYVALE conserve les clés** : la banque dépend de la sécurité et de la solidité d'un prestataire qu'elle ne maîtrise pas (« celui qui garde les clés garde le risque »), alors que les clients verront l'offre sous les couleurs d'ESCAVELLE : en cas d'incident, c'est sa réputation qui est atteinte ; dépendance envers NOVELLAN pour l'application ; plusieurs cryptoactifs proposés reposent sur la **preuve de travail**, très consommatrice d'énergie, en contradiction avec le quatrième objectif ; question des valeurs coopératives posée par le conseil |
| **3. Offre propre avec NOVELLAN** | maîtrise du choix des cryptoactifs (par exemple les seuls cryptoactifs validés par **preuve d'enjeu**, bien plus sobre en énergie) et de toute la relation ; aucune dépendance envers un prestataire de cryptoactifs ; offre éventuellement partagée avec les autres banques du groupement | **deux ans de projet**, **aucune compétence** ni à la DSI ni chez NOVELLAN (« un métier que personne ne connaît ») ; la banque porterait elle-même le risque de **conservation des clés** et de cyberattaque sur un métier nouveau ; coût et charge pour une DSI déjà sollicitée ; risque de lancer trop tard une offre moins bonne que celle d'un spécialiste |

L'empreinte énergétique d'un cryptoactif dépend de son mécanisme de validation : la preuve de travail repose sur des calculs très coûteux en énergie, la preuve d'enjeu consomme beaucoup moins (F11 § 1 et § 2.3). C'est une réponse à la présidente : une offre peut se limiter aux cryptoactifs les plus sobres.

*Ce que MiCA encadre et ce qu'apporte ISO 22739, en principe* (item 2)

- Le **règlement MiCA**, applicable depuis le 30 décembre 2024, encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les **prestataires de services sur cryptoactifs** (conservation, échange, plateforme de négociation), qui doivent être **agréés** et respecter des règles de conduite, de gouvernance et de protection des avoirs de leurs clients (annexe 3.6 ; F11 § 3.1). Appliqué aux options :
  - **option 2** : l'agrément de KRYVALE dans un État membre de l'Union apporte des garanties sur sa gouvernance et sur la protection des avoirs des clients ; la banque doit néanmoins vérifier cet agrément et en suivre le maintien, et exiger de KRYVALE des engagements de sécurité et d'information en cas d'incident ;
  - **option 1** : vérifier qu'un prestataire est agréé selon le règlement devient un message de prévention simple, puisque l'ancien statut français n'existe plus depuis le 1er juillet 2026 : une plateforme qui s'en réclame n'est pas autorisée à exercer ;
  - **option 3** : ESCAVELLE, établissement de crédit, pourrait fournir ces services après une simple notification à son autorité de surveillance (annexe 3.6), sans agrément distinct ; cette facilité ne lui donne ni les compétences ni la maîtrise des risques de conservation qui lui manquent.
- Le règlement ne garantit pas la valeur des cryptoactifs : il protège contre les prestataires non autorisés et organise la transparence, pas contre la volatilité ni contre une fausse plateforme qui exerce sans agrément. Il ne dit pas non plus si une banque coopérative doit proposer ces placements : c'est une décision de la banque.
- La **norme ISO 22739:2024** n'impose rien : c'est un **vocabulaire** commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, jeton). Elle aide la banque à parler le même langage que KRYVALE et NOVELLAN, à rédiger ses demandes et à former les conseillers ; elle ne permet aucune reconnaissance formelle d'une offre.

*Recommandation* (item 3)

Je recommande l'**option 2, encadrée**, et associée à la **prévention de l'option 1** :
- l'offre répond à un usage réel (35 M€ virés en 2027) et protège mieux les clients que leur départ vers des plateformes parfois frauduleuses, ce qui sert le deuxième objectif (« accompagner… en les protégeant ») ;
- conditions : un **plafond** par client et une information claire sur les risques avant tout achat ; une offre limitée aux cryptoactifs les moins consommateurs d'énergie, en demandant à KRYVALE d'écarter ceux validés par preuve de travail, pour répondre à la présidente et au quatrième objectif ; vérification de l'agrément et engagements écrits de KRYVALE sur la sécurité des clés, l'information en cas d'incident et la sortie de l'offre ; formation des conseillers ; décision présentée au conseil d'administration au regard des valeurs coopératives ;
- l'**option 3** est écartée à ce stade : deux ans de projet et des compétences absentes pour porter soi-même le risque des clés.

**Réponses tolérées**
- Option 1 recommandée, si le candidat la justifie par les valeurs coopératives, le refus de proposer un placement spéculatif et l'absence de maîtrise des clés, et s'il en indique la limite (les clients partent quand même).
- Option 3 envisagée à terme, après un essai de l'option 2 et la constitution de compétences, avec le groupement.
- Mention du règlement DORA pour KRYVALE, prestataire de services sur cryptoactifs également soumis à ses exigences de résilience, ou comme prestataire informatique de la banque, sans développement.
- Opportunités et risques présentés par partie prenante (clients, banque, sociétaires) plutôt que par option, si les trois options sont évaluées.

**Erreurs fréquentes**
- *Opportunités sans risques* ou l'inverse ; énergie oubliée alors que la présidente la demande (`ET-19`).
- *Règlement sur les cryptoactifs présenté comme régissant les règles des comptes et les impôts* sur ces actifs, ou comme garantissant leur valeur (`ET-35`).
- *Ancien statut français des prestataires présenté comme en vigueur* après le 01/07/2026.
- *ISO 22739 présentée comme une norme d'exigences ou permettant une reconnaissance formelle* : c'est un vocabulaire.
- *Classement d'un cryptoactif dans une catégorie juridique*, *analyse juridique de l'agrément* ou *fonctionnement technique d'une chaîne de blocs développé* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| MiCA | offre au public, jetons stables, agrément et règles des prestataires ; notification pour un établissement de crédit ; fin de la période transitoire des anciens prestataires français le 01/07/2026 | `mica` ; F11 § 3.1 ; `commun/fiches/sapin2_lcbft_mica.md` § 3.3 et § 3.4 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| Limites des cryptoactifs | volatilité, conservation des clés, énergie selon le mécanisme de validation | F11 § 1 et § 2.3 | notion de cours |

---

### 3.3 – Après la panne du 14 septembre 2028 : ce que les textes et la norme apportent (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (ISO/IEC 27001:2022 et son système de management, RGPD : sécurité et notification d'une violation, DORA ; distinction norme, référentiel et solution). Limites : aucun assujettissement à déterminer ; aucune démarche de reconnaissance formelle d'une norme ; aucune sanction ; aucun délai de déclaration autre que ceux de l'annexe 3.6 ; aucune analyse juridique ; ni analyse d'impact, ni Cyber Resilience Act.

**Annexes mobilisées** : annexe 3.3 (chronologie, conséquences, note du responsable de la sécurité du SI), annexe 3.6 (DORA, ISO/IEC 27001:2022, RGPD) et annexe 1.1 (établissement de crédit, NOVELLAN qui fournit le socle bancaire, la banque en ligne et l'application aux cinq banques, troisième objectif de « Proches et engagés 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Règlement et norme distingués (DORA et le RGPD : règlements européens obligatoires, d'application directe ; ISO/IEC 27001:2022 : norme volontaire qui propose un cadre de management) ; risques révélés par la panne identifiés (incident non géré ni déclaré, dépendance envers NOVELLAN mal encadrée, sécurité non pilotée, données de clients exposées) | 0,5 |
| 2 | DORA en principe, appliqué : gestion du risque informatique, gestion, classification et notification des incidents majeurs à l'autorité compétente, gestion des risques liés aux prestataires tiers (registre, exigences dans les contrats), tests de résilience ; la banque reste responsable même quand l'incident vient de NOVELLAN | 0,5 |
| 3 | Action au titre de DORA (procédure interne de gestion et de déclaration des incidents ; registre complet des prestataires informatiques avec les fonctions qui en dépendent ; exigences à négocier avec NOVELLAN et les quatre autres banques : information sans délai, participation aux essais des mises à jour) | 0,5 |
| 4 | ISO/IEC 27001:2022 en principe, appliquée (système de management : engagement de la direction, appréciation et traitement des risques, responsabilités, amélioration continue ; mesures de l'annexe A sur les fournisseurs, les incidents, la journalisation) et action (relancer le projet de 2026, porté par le comité de direction, sans démarche de reconnaissance formelle) | 0,5 |
| 5 | RGPD en principe, appliqué : l'exposition des soldes et des opérations d'environ 1 500 clients à d'autres clients est une violation de données personnelles (atteinte à la confidentialité) ; notification à l'autorité de contrôle dans les 72 heures si elle présente un risque, information des clients si le risque est élevé, registre des violations ; le directeur général informé le lendemain soir et la déléguée quatre jours après : délai compromis | 0,5 |
| 6 | Action au titre du RGPD (procédure de violation intégrée à la procédure d'incident : déléguée alertée dès la détection, appréciation du risque, notification, information des clients, registre ; obligation pour NOVELLAN d'informer la banque sans délai) et articulation des trois cadres (une seule procédure d'incident, plusieurs destinataires) | 0,5 |

**Réponse attendue**

*Règlement et norme, et risques révélés par la panne* (item 1)

Un **règlement européen** s'impose de plein droit, sans transposition, à ceux qu'il vise : c'est le cas de **DORA**, dont relève ESCAVELLE en tant qu'établissement de crédit (annexe 3.6), et du **RGPD**, qui protège les données des clients, des sociétaires et des salariés. Une **norme**, comme **ISO/IEC 27001:2022**, est un document volontaire, élaboré par consensus, qui propose une méthode reconnue : elle ne s'impose que si l'organisation choisit de l'appliquer, mais elle aide à satisfaire les exigences des règlements (F12 § 2 ; erreurs types ET-01). La panne du 14 septembre révèle quatre risques :
- un **incident non géré** : personne n'était chargé d'apprécier sa gravité, d'alerter la direction, de prévenir la déléguée ni d'informer l'autorité de surveillance ; la banque a appris la panne par les réseaux sociaux ;
- une **dépendance mal encadrée** envers NOVELLAN : mise à jour installée en même temps dans les deux centres de données, premier message aux banques trois heures et demie après le début de la panne, convention de 2015 muette sur l'information des banques et sur les essais, liste des prestataires incomplète ;
- une **sécurité non pilotée** : projet de système de management resté à l'ébauche ;
- des **données de clients exposées** pendant une heure.

*DORA* (items 2 et 3)

**Ce que le règlement impose, en principe** (item 2) : DORA, applicable depuis le 17 janvier 2025, impose aux entités financières cinq ensembles d'exigences (annexe 3.6 ; F12 § 7) : un cadre de **gestion du risque lié aux technologies de l'information** ; la **gestion, la classification et la notification** à l'autorité compétente des **incidents majeurs** liés à ces technologies ; des **tests de résilience opérationnelle numérique** ; la **gestion des risques liés aux prestataires tiers** de services informatiques, avec un registre de ces prestataires et des exigences dans les contrats ; le **partage d'informations**. Appliqué au cas : une indisponibilité de neuf heures de la banque en ligne et des virements, qui touche les clients des cinq banques et s'accompagne d'une exposition de données, doit être classée selon les critères prévus par le règlement et, si elle est majeure, notifiée à l'autorité compétente ; or rien n'était prévu. Le recours à NOVELLAN ne transfère pas la responsabilité : ESCAVELLE reste responsable de la maîtrise de ses risques, y compris de ceux qui naissent chez son prestataire, d'où l'importance du registre et des contrats.

**Action proposée** (item 3) :
- une **procédure interne de gestion et de déclaration des incidents**, approuvée par le comité de direction : détection (y compris par les réseaux sociaux et le centre de relation client), critères de classification, personnes à alerter et dans quel ordre (direction générale, responsable de la sécurité, déléguée à la protection des données, communication), décision de notifier l'autorité compétente, retour d'expérience ;
- un **registre complet des prestataires informatiques**, qui ajoute l'éditeur de la téléphonie et de l'outil de suivi des demandes, le prestataire de maintenance de la gestion électronique des documents et celui des automates, et indique pour chacun les fonctions de la banque qui en dépendent ;
- des **exigences à porter avec les quatre autres banques** dans la convention avec NOVELLAN : information des banques sans délai en cas d'incident, déploiement progressif et essais des mises à jour auxquels les banques participent, tests communs (question 3.4).

*ISO/IEC 27001:2022* (item 4)

**Ce que la norme apporte** : un **système de management de la sécurité de l'information** fondé sur l'engagement de la direction, un périmètre, l'**appréciation et le traitement des risques**, des responsabilités définies, la mesure des résultats et l'**amélioration continue** ; son annexe A propose 93 mesures, dont des mesures relatives aux **fournisseurs**, à la **gestion des incidents** et à la **journalisation** (annexe 3.6 ; F12 § 2). Le projet de 2026 n'en a gardé que la forme : une politique et un périmètre, sans appréciation des risques, sans plan de traitement, sans responsable, sans présentation au comité de direction. La norme aurait conduit à identifier la dépendance envers NOVELLAN comme un risque majeur et à prévoir la gestion des incidents.

**Action proposée** : relancer le système de management, **porté par le comité de direction** : désigner son responsable, conduire l'appréciation des risques en y intégrant NOVELLAN, l'éditeur des outils du centre et les autres prestataires, adopter un plan de traitement priorisé (gestion des incidents, journalisation, exigences envers les fournisseurs), faire chaque année une revue de direction et tirer le retour d'expérience de la panne. La norme sert de cadre, sans démarche de reconnaissance formelle ; elle structure aussi la réponse aux exigences de DORA.

*RGPD* (items 5 et 6)

**Ce que le règlement impose, en principe** (item 5) : pendant une heure, environ 1 500 clients ont vu les soldes et les dernières opérations d'autres clients de la banque : c'est une **violation de données personnelles**, une atteinte à leur confidentialité (F15 § 6). ESCAVELLE, qui décide de ces traitements, doit la **notifier à l'autorité de contrôle dans les 72 heures** si elle présente un risque pour les personnes, **informer les clients concernés** si le risque est élevé, ce que la nature des données (soldes, opérations) rend plausible, et la consigner dans le **registre des violations**, même sans notification (annexe 3.6). NOVELLAN, qui traite ces données pour son compte, doit l'en informer sans tarder. Or le directeur général a appris l'exposition le vendredi 15 au soir, par un client, et la déléguée à la protection des données le lundi 18 septembre, soit quatre jours après : le délai de 72 heures était compromis faute d'organisation.

**Action proposée** (item 6) : intégrer à la procédure d'incident une **procédure de violation de données** : alerte immédiate de la déléguée à la protection des données dès qu'un incident peut toucher des données personnelles, appréciation du risque avec elle, décision de notifier, message aux clients concernés, tenue du registre des violations ; prévoir dans la convention avec NOVELLAN son obligation d'informer la banque sans délai de toute violation. Un même incident peut ainsi relever de **DORA** (incident majeur) et du **RGPD** (violation de données) : une seule procédure de gestion d'incident, avec plusieurs destinataires, évite de traiter deux fois le même événement ou d'en oublier un volet (F15 § 6).

**Réponses tolérées**
- Mention d'ISO 22301:2019 pour la continuité, ou du lien avec la question 3.4 (tests), sans développement.
- Action au titre de DORA centrée sur un seul des volets (incidents ou prestataires), si elle est précise et justifiée par l'annexe.
- Appréciation argumentée du risque de la violation (par exemple information des clients jugée nécessaire, ou non, selon les données vues), si la notification à l'autorité de contrôle est discutée au regard du risque.
- Présentation en tableau (cadre, nature, apport ou exigence, application, action).

**Erreurs fréquentes**
- *Norme, règlement et solution confondus* : « appliquer la norme DORA », « ISO 27001 obligatoire pour les banques », « installer ISO 27001 » (`ET-01`, `JUR-S06`).
- *Nature du règlement sur la résilience opérationnelle mal énoncée* : présenté comme un texte qui attendrait une loi française, alors qu'il s'applique directement ; ou assujettissement de la banque discuté alors que l'annexe le donne.
- *RGPD confondu avec un texte de cybersécurité* : la violation de données n'est pas l'incident majeur, même si un événement peut relever des deux (`ET-10`, par analogie).
- *Délai de notification au titre de DORA inventé*, sanction citée ou démarche de reconnaissance formelle de la norme décrite — non attendus.
- *Responsabilité reportée sur NOVELLAN* : la banque reste responsable de la maîtrise de ses risques et de la notification de la violation (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| DORA | règlement d'application directe ; cinq ensembles d'exigences : risque informatique, incidents, tests, prestataires tiers, partage d'informations | `dora` ; F12 § 7 et § 5 | applicable depuis le 17/01/2025 |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD | violation de données, notification dans les 72 heures si risque, information des personnes si risque élevé, registre des violations, prestataire qui traite pour le compte de la banque | `rgpd` ; F15 § 5 et § 6 | applicable depuis le 25/05/2018 |
| Gestion d'incident | détection, qualification, alerte, retour d'expérience ; notifications à distinguer | F12 § 5 | notion de cours |

---

### 3.4 – Surveiller les outils de la banque et préparer la reprise (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) » (journalisation et centre de supervision en principe ; PCA distinct du PRA ; durée maximale d'interruption et perte de données maximale admissibles ; tests). Limites : aucun paramétrage d'équipement, aucune mise en œuvre technique ni expertise des infrastructures ; aucun test technique de sécurité ; ni gestion des identités et des accès, ni plan complet de continuité ou de reprise à rédiger, ni politique de sécurité ou rôles des acteurs, ni architecture de confiance.

**Annexes mobilisées** : annexe 3.4 (note du responsable de la sécurité du SI, extrait du plan de continuité de 2019), annexe 3.3 (panne du 14 septembre, rôle du centre de relation client ce jour-là), annexe 3.6 (DORA, ISO 22301:2019) et annexe 1.1 (outils exploités par ESCAVELLE, petite salle informatique du siège, NOVELLAN et ses deux centres de données, DSI de 45 personnes, troisième objectif de « Proches et engagés 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Journalisation définie (enregistrement horodaté des connexions, consultations, modifications et actions d'administration) et appliquée aux outils propres : consultations de la gestion électronique des documents enregistrées, durée de conservation des journaux fixée, journaux de la téléphonie et de l'outil de suivi obtenus de l'éditeur ; examen régulier et alertes sur des événements anormaux (connexion nocturne du prestataire de maintenance, extraction massive, écoute d'enregistrements) | 0,5 |
| a-2 | Centre de supervision de la sécurité défini (organisation, équipe, processus et outils qui surveillent en continu, détectent, qualifient et traitent les alertes : une solution, non une norme) ; option réaliste pour ESCAVELLE, qui ne peut pas ouvrir le sien : extension du centre de NOVELLAN aux outils propres en service mutualisé, ou prestataire spécialisé, avec ses conditions | 0,5 |
| a-3 | Partage de la surveillance avec NOVELLAN : répartition écrite de qui surveille quoi, alertes concernant ESCAVELLE transmises en temps réel à un correspondant désigné et à une astreinte, rapport mensuel remplacé par une synthèse utile, échange d'informations sur les menaces (faux conseillers, fausses plateformes) | 0,5 |
| b-1 | PCA et PRA distingués en une phrase (maintenir les activités essentielles pendant la crise, éventuellement en mode dégradé ; rétablir le SI et revenir à la normale) ; durée maximale d'interruption admissible et perte de données maximale admissible définies et distinguées | 0,5 |
| b-2 | Valeurs fixées et justifiées pour la téléphonie (interruption d'une heure au plus pendant les heures d'ouverture ; perte de quelques heures d'historique acceptable) et pour l'outil d'instruction des crédits (interruption d'un jour ouvré ; perte d'une journée, couverte par la sauvegarde de la nuit, à condition de l'avoir restaurée pour essai) | 0,5 |
| b-3 | Valeurs fixées et justifiées pour la gestion électronique des documents (interruption d'un jour ouvré au plus ; perte de données quasi nulle, au plus une heure, car les pièces sont rendues aux clients après numérisation : la sauvegarde hebdomadaire expose plusieurs jours de documents) ; durée et perte présentées comme indépendantes l'une de l'autre | 0,5 |
| b-4 | Deux exercices ou tests à mener avec NOVELLAN, justifiés par l'annexe : exercice de crise commun sur le scénario du 14 septembre ; essai de bascule ou de retour à la version précédente d'une mise à jour, auquel la banque participe en vérifiant ses parcours | 0,5 |

**Réponse attendue**

*3.4 a) – Les dispositifs de surveillance*

**Journalisation et examen des journaux des outils propres** (a-1). La **journalisation** consiste à enregistrer, de façon horodatée et protégée contre la modification, les événements d'un système : connexions, consultations, modifications de données, actions d'administration. Elle sert la **traçabilité**, quatrième critère de la sécurité avec la disponibilité, l'intégrité et la confidentialité (F12 § 1), mais elle ne protège que si les journaux sont **examinés**. Chez ESCAVELLE, les journaux de l'outil d'instruction des crédits et de la gestion électronique des documents sont conservés trente jours et jamais lus ; la gestion électronique des documents n'enregistre même pas les consultations ; les journaux des outils loués ne sont disponibles que sur demande. Je propose :
- de **compléter la journalisation** : enregistrer les consultations de documents dans la gestion électronique des documents ; obtenir de l'éditeur de la téléphonie et de l'outil de suivi un accès régulier aux journaux (connexions, exports, écoutes d'enregistrements) ; fixer une durée de conservation des journaux proportionnée, plus longue que trente jours pour permettre l'analyse d'un incident découvert tard ;
- de les **examiner** : rassembler ces journaux et définir des événements qui déclenchent une alerte, par exemple une connexion d'un prestataire en dehors de toute intervention prévue (le compte de maintenance de la gestion électronique des documents s'est connecté la nuit pendant trois mois sans que personne le voie), une extraction massive de demandes ou d'enregistrements (une piste pour les faux conseillers bien renseignés de l'annexe 3.1), un nombre anormal de modifications de coordonnées ; prévoir une revue mensuelle des événements par le responsable de la sécurité.

**Centre de supervision de la sécurité** (a-2). Un **centre de supervision de la sécurité** est une organisation (une équipe, des processus et des outils de collecte et de corrélation des journaux) qui surveille en continu le SI, détecte les événements suspects, les qualifie et déclenche la réponse ; c'est une **solution**, non une norme ni un référentiel. ESCAVELLE ne peut pas ouvrir seule un centre ouvert jour et nuit et personne, à la DSI, n'est chargé de la surveillance. Deux voies réalistes :
- **étendre le centre de NOVELLAN aux outils propres** des banques, en service mutualisé : il connaît déjà le socle et le poste de travail, verrait l'ensemble du parcours d'un client et répartirait le coût entre les cinq banques ; condition : un périmètre et des engagements écrits (outils surveillés, délais de traitement des alertes, destinataires) ;
- ou confier la surveillance des outils propres à un prestataire spécialisé, au prix d'une coordination avec NOVELLAN.
Dans les deux cas, ESCAVELLE désigne en interne la personne qui reçoit les alertes et décide, et une astreinte en dehors des heures ouvrées.

**Partage de la surveillance avec NOVELLAN** (a-3). La surveillance est aujourd'hui coupée en deux : NOVELLAN voit le socle, personne ne voit le reste, et la banque ne reçoit qu'un rapport mensuel de quarante pages que personne ne lit. Je propose :
- une **répartition écrite** de qui surveille quoi, entre NOVELLAN, ESCAVELLE et l'éditeur des outils loués ;
- la **transmission en temps réel** des alertes qui concernent ESCAVELLE à un correspondant désigné et à l'astreinte, avec des contacts tenus à jour ;
- le remplacement du rapport mensuel par une **synthèse courte** (alertes, incidents, actions en cours) examinée par le responsable de la sécurité ;
- l'**échange d'informations sur les menaces** observées par les cinq banques (faux conseillers, fausses plateformes, tentatives de fraude au centre), dans l'esprit du partage d'informations prévu par DORA (annexe 3.6).

*3.4 b) – Les dispositifs de résilience*

**PCA et PRA** (b-1). Le **plan de continuité d'activité** (PCA) organise le maintien des activités essentielles pendant la crise, éventuellement en mode dégradé, tandis que le **plan de reprise d'activité** (PRA) organise le rétablissement du système d'information et le retour à la normale après l'incident (F12 § 4). La **durée maximale d'interruption admissible** est le temps au-delà duquel l'arrêt d'un service devient inacceptable pour l'activité ; la **perte de données maximale admissible** est la quantité de données, exprimée en durée depuis la dernière sauvegarde exploitable, que l'on accepte de perdre. Les deux se fixent séparément, à partir des conséquences de l'arrêt sur l'activité, et dimensionnent les moyens de secours et de sauvegarde.

**Valeurs proposées** (b-2 et b-3) :

| Service | Durée maximale d'interruption admissible | Perte de données maximale admissible | Justification tirée des annexes |
|---|---|---|---|
| **Téléphonie du centre de relation client** (b-2) | **1 heure** au plus pendant les heures d'ouverture | **quelques heures** (par exemple 4 heures) pour l'historique des appels et les enregistrements ; la configuration de l'accueil téléphonique doit être restaurable | environ 3 000 appels par jour d'ouverture, dont des clients qui signalent une fraude ou la perte de leur carte ; le 14 septembre, le centre a été le canal de secours de la banque en ligne (environ 12 000 appels) ; un arrêt coupe les clients de toute aide à distance ; en revanche, perdre quelques heures d'historique n'empêche pas de servir les clients ; le plan de 2019 ne prévoit rien, la téléphonie étant louée depuis 2021 : mode dégradé à prévoir avec l'éditeur (renvoi vers un numéro de secours ou vers les agences, message d'information) |
| **Outil d'instruction des crédits immobiliers** (b-2) | **1 jour ouvré** | **1 jour** : la sauvegarde de chaque nuit suffit, à condition d'être restaurée pour essai | environ 9 000 dossiers par an, soit environ 35 par jour ouvré ; clients et courtiers attendent une réponse rapide : un arrêt d'une journée retarde quelques dizaines de dossiers sans compromettre les engagements, au-delà de deux jours les offres prennent du retard ; une journée de saisie perdue se ressaisit à partir des pièces conservées dans la gestion électronique des documents ; mais la sauvegarde n'a jamais été restaurée pour essai et le serveur de secours de 2019 n'a jamais été éprouvé |
| **Gestion électronique des documents** (b-3) | **1 jour ouvré** au plus (pas plus que l'outil d'instruction des crédits, qui en dépend) | **quasi nulle : 1 heure au plus** | environ 5 000 documents numérisés chaque jour en agence ; les pièces remises par les clients leur sont rendues après numérisation : un document perdu ne peut être reconstitué qu'en le redemandant au client ; avec une sauvegarde chaque semaine, une panne peut faire perdre plusieurs jours de documents, soit des dizaines de milliers ; il faut une sauvegarde au fil de l'eau ou une copie sur un second site ; la consultation peut, elle, attendre quelques heures |

La gestion électronique des documents montre que les deux valeurs sont indépendantes : une interruption d'une journée est tolérable, mais presque aucune perte de données ne l'est. Les valeurs proposées doivent être validées par les directions concernées (centre de relation client, crédits), puis éprouvées par des tests.

**Deux exercices ou tests à mener avec NOVELLAN** (b-4) :
1. **Un exercice de crise commun**, chaque année, sur le scénario du 14 septembre : indisponibilité de la banque en ligne et de l'application à la suite d'une mise à jour, avec exposition de données. Il réunit les cellules de crise de NOVELLAN et d'ESCAVELLE, dont la liste des membres est à refaire (six des neuf personnes de 2019 sont parties ; aucun exercice depuis 2021), et met à l'épreuve la chaîne d'alerte, la décision de notifier (question 3.3), la communication aux clients et sur les réseaux sociaux, le renfort du centre de relation client et des agences, puis le retour d'expérience.
2. **Un essai de reprise auquel la banque participe** : lors de la bascule annuelle d'un centre de données vers l'autre, des utilisateurs d'ESCAVELLE vérifient leurs propres parcours (connexion à la banque en ligne, virement, poste de travail des conseillers) et mesurent le temps réel de reprise ; l'essai comprend aussi le **retour à la version précédente** d'une mise à jour et son **déploiement progressif**, un centre puis l'autre, puisque la bascule n'aurait servi à rien le 14 septembre. Ces essais s'inscrivent dans les tests de résilience opérationnelle numérique demandés par DORA (annexe 3.6) et dans la logique des exercices réguliers d'ISO 22301:2019.

**Réponses tolérées**
- Autres valeurs, si elles sont justifiées par les faits de l'annexe et cohérentes entre elles (par exemple une perte admissible de quelques heures pour l'outil d'instruction des crédits ; une interruption de quelques heures pour la gestion électronique des documents ; une perte d'une heure pour la téléphonie). Une perte admissible d'une semaine pour la gestion électronique des documents n'est pas acceptée.
- Sigles RTO et RPO employés, s'ils sont définis sans inversion.
- Deuxième exercice remplacé par un essai de restauration des sauvegardes ou de mode dégradé des agences sans réseau, conduit avec NOVELLAN (le poste de travail des conseillers dépend de ses centres de données).
- Centre de supervision propre à ESCAVELLE, s'il est justifié et si sa limite (coût, personnel jour et nuit) est discutée.

**Erreurs fréquentes**
- *PCA et PRA confondus*, ou PRA réduit à « la partie informatique » du PCA (`ET-02`, `JUR-S02`).
- *Durée d'interruption et perte de données inversées* ou fixées sans justification par l'activité (`ET-03`).
- *Résilience réduite aux sauvegardes*, sans exercices ni organisation de crise (`JUR-S08`).
- *Centre de supervision présenté comme une norme* ou comme un produit qui suffit à lui seul (`ET-01`).
- *Paramétrage d'équipement, test technique de sécurité ou gestion détaillée des identités proposés* — hors du champ de la question (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Surveillance | traçabilité, journalisation, centre de supervision en principe, gestion d'incident | F12 § 1, § 5 et § 0 (4.2.d) | notion de cours |
| PCA, PRA, durée maximale d'interruption et perte de données admissibles | définitions, tests, sauvegardes restaurées | F12 § 4 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité, exercices réguliers | `iso_22301_2019` ; F12 § 4 | en vigueur |
| DORA | tests de résilience opérationnelle numérique, partage d'informations | `dora` ; F12 § 7 | applicable depuis le 17/01/2025 |

---

### 3.5 – Un système d'information sobre, fidèle aux valeurs coopératives (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » (sobriété numérique distincte du Green IT et de la simple économie d'énergie ; durée de vie, réemploi, virtualisation, écoconception, usages ; cinq actions sur trois domaines au moins). Limites : aucun calcul d'empreinte ; aucun chiffre d'étude nationale sur l'empreinte du numérique ; aucune norme environnementale exigée pour elle-même ; ni gouvernance de la responsabilité sociétale, ni mesure d'impact, ni état de durabilité.

**Annexes mobilisées** : annexe 3.5 (note du responsable de la responsabilité sociétale, positions, inventaire), annexe 3.6 (RGESN, loi REEN) et annexe 1.1 (820 salariés, 58 agences, 65 % des clients particuliers actifs sur l'application chaque mois, petite salle informatique du siège, NOVELLAN et ses deux centres de données, quatrième objectif de « Proches et engagés 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Sobriété numérique (questionner le besoin : renoncer, dimensionner au juste besoin) et Green IT (réduire l'empreinte du SI lui-même sur tout le cycle de vie : équipements, hébergement, logiciels, usages) distingués, et distingués de la seule économie d'énergie ; application aux positions de l'annexe (« éteindre les écrans », équipements changés tous les quatre ans) | 0,5 |
| 2 | Bonne pratique « équipements et cycle de vie » (allonger la durée de vie des postes et des portables, réemploi ou reconditionnement au lieu de la collecte, un seul écran quand le second n'est pas utile) avec effet (moins de fabrication, premier poste de l'empreinte des terminaux ; cohérence avec le conseil donné aux sociétaires) et limite | 0,5 |
| 3 | Deuxième bonne pratique, par exemple les automates (veille et écran éteint hors service, remplacement de 2029 limité aux appareils en fin de vie, critères de durabilité et de réparabilité) avec effet et limite (service jour et nuit dans les communes sans agence, contrat de maintenance) | 0,5 |
| 4 | Bonne pratique « écoconception de l'application » d'après le RGESN (application allégée, vidéo supprimée, mises à jour regroupées, compatibilité avec les téléphones anciens) avec effet (données et énergie, téléphones des clients gardés plus longtemps, clients âgés qui ne reviennent pas au guichet) et limite (décision partagée avec les quatre autres banques, sécurité des téléphones anciens) | 0,5 |
| 5 | Bonne pratique « mutualisation et hébergement » (consolider et virtualiser les serveurs de la salle du siège, retirer le tiers peu ou pas utilisé, ou héberger les outils propres dans les centres de données mutualisés de NOVELLAN) avec effet et limite (dépendance accrue envers NOVELLAN, migration de l'outil de 2012, empreinte déplacée) | 0,5 |
| 6 | Bonne pratique « impressions » (relevé électronique proposé à chaque client, papier maintenu pour qui le souhaite, signature électronique des contrats en agence, imprimantes partagées au lieu de 400 imprimantes individuelles) avec effet et limite (clients éloignés du numérique, liberté de choix, empreinte non nulle du numérique) | 0,5 |
| 7 | Au moins trois domaines couverts ; pratique par laquelle commencer désignée et justifiée (par exemple la durée de vie des équipements : premier poste de l'empreinte, décision qui ne dépend que de la banque, cohérence avec les valeurs coopératives), en lien avec le RGESN et la loi REEN cités en principe | 0,5 |

Les items 2 à 6 rémunèrent cinq bonnes pratiques appliquées, dans n'importe quel ordre, chacune avec son effet attendu et une limite ; deux pratiques d'un même domaine sont acceptées si trois domaines au moins sont couverts au total.

**Réponse attendue**

*Sobriété numérique et Green IT* (item 1)

La **sobriété numérique** consiste à questionner d'abord le **besoin** : renoncer à un équipement, à une fonctionnalité ou à un usage qui n'apporte pas assez, et dimensionner au juste besoin. Le **Green IT** vise à **réduire l'empreinte du système d'information lui-même**, sur tout le cycle de vie des équipements et des services (fabrication, usage, fin de vie) : achats, durée de vie, hébergement, écoconception des logiciels, usages. Ni l'une ni l'autre ne se réduisent à une **économie d'énergie** : la fabrication des équipements pèse le plus dans l'empreinte des terminaux (F14 § 1 et § 3). L'administrateur a raison de douter : « éteindre les écrans la nuit » réduit un peu la consommation d'électricité, mais ne touche ni au nombre d'écrans (deux par poste), ni au renouvellement de tous les postes tous les quatre ans, que relève la présidente. Une sobriété « fidèle aux valeurs coopératives » commence par faire durer, mutualiser et ne garder que l'utile, sans exclure les clients.

*Cinq bonnes pratiques Green IT* (items 2 à 6)

| Domaine | Bonne pratique | Effet attendu | Limite |
|---|---|---|---|
| **Équipements des agences et cycle de vie** (item 2) | allonger la durée de vie des quelque 800 postes fixes et 300 portables, par exemple de quatre à six ans, en renouvelant au cas par cas plutôt que par lots complets ; confier les postes retirés à une filière de réemploi ou de reconditionnement (dons à des associations du territoire, revente) plutôt qu'à un collecteur de déchets ; un seul écran là où le second n'est pas utile | environ un tiers de postes achetés en moins chaque année, donc moins d'émissions et de ressources liées à leur fabrication ; la banque applique à elle-même le conseil qu'elle donne à ses sociétaires ; le poste de travail étant fourni depuis les centres de données de NOVELLAN, un poste ancien suffit souvent | pannes plus fréquentes et maintenance à prévoir ; compatibilité avec les évolutions du poste de travail fourni par NOVELLAN et avec les mises à jour de sécurité ; certains métiers ont besoin de deux écrans |
| **Équipements : les automates** (item 3) | mettre les automates en veille hors des heures de service quand c'est possible et éteindre l'écran d'accueil animé ; limiter le remplacement de 2029 aux automates en fin de vie, en exigeant du nouveau modèle des critères de durabilité, de réparabilité et de consommation | moins d'électricité consommée jour et nuit ; surtout, une centaine d'appareils lourds qui ne sont pas tous fabriqués à nouveau | les automates des communes sans agence rendent un service de proximité, parfois la nuit (premier objectif) ; le contrat de maintenance et la sécurité des appareils anciens peuvent imposer certains remplacements |
| **Écoconception de l'application** (item 4) | demander à NOVELLAN, avec les quatre autres banques, une application allégée selon le RGESN (annexe 3.6) : supprimer la vidéo de la page d'accueil, réduire les 300 Mo à télécharger, regrouper les mises à jour hebdomadaires, garder l'application utilisable sur des téléphones anciens | moins de données transférées et stockées ; les clients gardent leur téléphone plus longtemps, ce qui réduit la fabrication de nouveaux appareils ; les clients âgés ne reviennent plus au guichet pour un simple virement (inclusion, premier objectif) | ESCAVELLE ne décide pas seule : toute évolution se décide entre les cinq banques ; un téléphone très ancien n'a plus de mises à jour de sécurité, ce qui fixe une limite ; la refonte a un coût |
| **Mutualisation et hébergement** (item 5) | consolider la salle informatique du siège : virtualiser les serveurs, retirer le tiers de serveurs peu ou pas utilisés, puis étudier l'hébergement de l'outil d'instruction des crédits, de la gestion électronique des documents et de l'intranet dans les centres de données mutualisés de NOVELLAN, plus efficaces qu'une petite salle à la climatisation d'origine | moins de serveurs à fabriquer, alimenter et refroidir ; meilleur taux d'utilisation des équipements ; la consolidation facilite aussi la sauvegarde et la reprise (question 3.4) | dépendance accrue envers NOVELLAN, alors que le troisième objectif veut reprendre la maîtrise du SI ; migration délicate de l'outil développé en 2012 ; l'empreinte est déplacée chez NOVELLAN, pas supprimée, et doit être connue |
| **Impressions** (item 6) | proposer le relevé électronique à chaque client concerné, en maintenant le papier pour qui le souhaite, plutôt que de l'envoyer à environ 40 % des clients qui ne l'ont pas choisi ; signature électronique des contrats en agence ; imprimantes partagées par agence à la place d'environ 400 imprimantes individuelles ; impression recto verso | une part importante des quelque 6 millions de pages par an évitée, avec le papier, l'encre, l'acheminement des relevés et des centaines d'imprimantes en moins à fabriquer et à entretenir | des clients éloignés du numérique ou attachés au papier doivent garder ce choix (valeurs coopératives) ; la signature électronique suppose un outil fiable et des agents formés ; un document électronique a aussi une empreinte, plus faible |

*Par quoi commencer* (item 7)

Je commencerais par **l'allongement de la durée de vie des équipements** : la fabrication est le premier poste de l'empreinte des terminaux ; la décision ne dépend que d'ESCAVELLE et peut s'appliquer dès le prochain renouvellement ; elle répond directement à la présidente, qui relève la contradiction entre le conseil donné aux sociétaires et la pratique de la banque. L'écoconception de l'application, qui dépend des cinq banques, se prépare en parallèle, et la sobriété des impressions se fait en préservant le choix des clients. Ces pratiques reprennent les axes de la loi REEN (limiter le renouvellement des équipements, écoconcevoir les services numériques, des centres de données moins énergivores) et les critères du RGESN, cités en principe (annexe 3.6).

**Réponses tolérées**
- Autres bonnes pratiques justifiées par l'annexe : achats responsables (critères de durabilité et de réparabilité dans les achats de postes et d'automates) ; sensibilisation des salariés ; purge des données et des documents inutiles ; extinction automatique des postes la nuit, présentée comme un geste d'efficacité et non comme toute la sobriété.
- Durée de vie cible de cinq ans ou plus, si elle est justifiée ; ordre de grandeur des achats évités exprimé qualitativement.
- Première pratique différente (impressions ou consolidation de la salle du siège), si le choix est justifié par l'annexe et par la facilité de mise en œuvre.
- Distinction complétée par l'IT for green (le numérique au service de la réduction de l'empreinte de la banque), sans être exigée.

**Erreurs fréquentes**
- *Sobriété confondue avec la seule économie d'énergie* ou avec le Green IT (`ET-12`).
- *Empreinte réduite à l'électricité*, fabrication des équipements oubliée (`ET-38`).
- *Gestes des utilisateurs seuls*, sans leviers sur les équipements, l'hébergement ou l'application ; pratiques sans effet ni limite (`JUR-T01`).
- *Chiffre d'étude nationale ou calcul d'empreinte introduits* sans source dans l'énoncé — non attendus.
- *Dématérialisation imposée à tous les clients*, sans égard pour l'inclusion et les valeurs coopératives.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété | distinction, actions par domaine, fabrication dominante pour les terminaux | F14 § 1 et § 3 | notion de cours |
| RGESN | écoconception des services numériques, compatibilité avec des équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur (version 2, 17/05/2024) |
| Loi REEN | limiter le renouvellement des terminaux, écoconception, centres de données | `loi_reen` ; F14 § 2 | en vigueur |
| Cloud et centres de données | mutualisation, empreinte déplacée vers le fournisseur | F14 § 5 | notion de cours |
