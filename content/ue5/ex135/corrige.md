# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 135 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F02 gouvernance et référentiels (§ 1, norme, référentiel, méthode, solution ; § 3, COBIT 2019), F10 audit et fiabilisation (§ 1.1 et § 1.2, définition, types, démarche et livrables de l'audit du SI ; § 7, pièges), F11 registres distribués (§ 1, principes et distinction avec une base de données ; § 2.2 et § 2.3, grille d'opportunité et limites ; § 3.4, ISO 22739 ; § 6, pièges), F12 sécurité et résilience (§ 1, CID, politique de sécurité et acteurs ; § 2, référentiels ; § 4, continuité et mode dégradé ; § 5, incidents et cellule de crise ; § 10, pièges), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 4, gouvernance ; § 5, AI Act), F14 numérique responsable (§ 0, gouvernance orientée RSE ; § 3, sobriété et actions ; § 5, hébergement et centres de données ; § 8, pièges), F15 RGPD opérationnel (§ 6, violation de données ; § 7, transferts hors de l'Union en principe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 58 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La lettre de mission de l'audit du système d'information | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 2,5 |
| 3.2 Le registre distribué des avis | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) | 1 |
| 3.3 Après la fuite des fiches de clients : les référentiels et les règles | `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3 |
| 3.4 Une politique de sécurité qui intègre les équipements des domaines | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3 |
| 3.5 Un système d'information responsable | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **13** |

Répartition indicative : connaissances (audit du SI, fonctionnement d'un registre distribué, classement des références et système de management de la sécurité de l'information, principes du RGPD sur la violation de données, politique de sécurité du SI, gouvernance orientée RSE : items 3.1 a-1, 3.2 a-1, 3.3 a-1, a-3 et a-5, 3.4 a-1, 3.5 a-1, chacun en partie appliqué au cas) environ 3 points ; analyse des annexes et recommandations environ 10 points, soit environ 75 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 58 minutes.

---

### 3.1 – La lettre de mission de l'audit du système d'information (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » (mandat, objectifs, points de contrôle, périmètre, référentiel, choix de l'auditeur, livrables, suivi). Limites : aucun constat d'audit rédigé ; aucune exécution de test technique ; aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable.

**Annexes mobilisées** : annexe 3.1 (procès-verbal du conseil de surveillance, constats, moyens disponibles) et annexe 1.1 (troisième objectif d'« Horizon 2033 » : moderniser et fiabiliser le SI ; logiciel de réservation, site et application, équipements connectés ; dépenses du SI d'environ 4,6 M€ ; domaines ouverts d'avril à octobre).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique au regard d'un référentiel, à partir de preuves, débouchant sur des recommandations), distinct de l'audit légal ; mandant, destinataire et échéance (gérant, à la demande du conseil, rapport le jeudi 14 juin 2029) ; périmètre (tout le SI, y compris le logiciel de l'éditeur, le site de l'ESN, les équipements des domaines et un échantillon de domaines, saisons 2027 et 2028) ; référentiel COBIT 2019, avec le RGPD et ISO/IEC 27001:2022 en appui | 0,5 |
| a-2 | Objectif de performance et deux points de contrôle tirés des constats (tenue de la charge du site en juillet : 8 secondes contre 3 en mai, aucun engagement de délai ; interruptions du logiciel de réservation deux samedis d'arrivée et suivi des engagements de disponibilité) | 0,5 |
| a-3 | Objectif de conformité réglementaire et deux points de contrôle (durée de conservation des lectures des plaques fixée et appliquée, conservation sans limite constatée ; procédure de gestion des violations et registre des violations, registre des traitements à jour) | 0,5 |
| a-4 | Objectif de gouvernance et deux points de contrôle (instance et règles de décision des projets et de leur priorité ; suivi des 15 recommandations de 2024, dont 4 prétendument appliquées sans preuve) | 0,5 |
| a-5 | Choix justifié du cabinet (indépendance, compétences, calendrier compatible avec la séance du 14 juin et avant la pleine saison, 45 k€ soit environ 1 % des dépenses annuelles du SI), M. PELISSORT personne ressource et non auditeur ; livrables (programme de travail, constats validés contradictoirement, rapport et note de synthèse au conseil, plan d'action) et suivi des recommandations (responsable, échéance, point semestriel au conseil, audit de suivi) | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel fixé à l'avance (référentiel de gouvernance, norme, règles internes, contrats), la gouvernance, la performance, la sécurité et la conformité d'un SI, à partir de preuves, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). Il ne se confond pas avec l'audit légal des comptes : le conseil de surveillance ne demande pas une opinion sur les comptes, mais une réponse à ses trois questions sur le système d'information, qui portent sur le troisième objectif d'« Horizon 2033 ». La **lettre de mission** formalise ce mandat : mandant, objectifs, périmètre, référentiel, équipe, calendrier, livrables et suivi (F10 § 1.2) (a-1).

**Mandat** (a-1) : le gérant, M. Thibault VARENGEOL, mandate l'audit à la demande du conseil de surveillance ; le rapport est présenté au conseil lors de sa séance du jeudi 14 juin 2029 par l'auditeur, en présence du gérant.

**Trois objectifs et six points de contrôle**

| Objectif (question du conseil) | Point de contrôle | Constat de l'annexe 3.1 qui le justifie | Preuves recherchées |
|---|---|---|---|
| **Performance** : le SI tient-il la charge de l'été ? (a-2) | 1. Capacité du site et de l'application à absorber la pointe de juillet et d'août | une page du site met 8 secondes à s'afficher sur un téléphone en juillet, contre 3 en mai ; aucun engagement de délai n'est fixé à l'ESN qui héberge le site | mesures de temps d'affichage et de fréquentation par mois, contrat de l'ESN, prévisions de capacité avant la saison |
| | 2. Disponibilité du logiciel de réservation les jours de pointe et suivi des engagements de l'éditeur | deux interruptions des samedis d'arrivée en juillet 2028 | comptes rendus d'incident, causes, délais de rétablissement, engagements de disponibilité du contrat de l'éditeur et suivi qu'en fait la DSI |
| **Conformité réglementaire** : respectons-nous les règles sur les données des clients ? (a-3) | 3. Durée de conservation des lectures des plaques fixée, appliquée et contrôlée | lectures conservées sans limite sur les serveurs locaux depuis 2021 à 2024 | règle interne de conservation, réglage des barrières, échantillon de serveurs locaux de domaines |
| | 4. Dispositif de gestion des violations de données et registre des activités de traitement à jour | aucune procédure écrite en cas de violation | procédure, registre des violations, registre des traitements (barrières, avis, réservations), entretien avec la personne chargée de la protection des données |
| **Gouvernance** : qui décide des projets ? (a-4) | 5. Existence, composition et fonctionnement d'une instance qui décide des projets et de leur priorité | aucune instance ; chaque direction présente ses demandes au gérant, qui tranche au cas par cas | comptes rendus de décisions, critères de choix, lien des projets avec « Horizon 2033 » |
| | 6. Suivi des recommandations de l'audit de 2024 | 15 recommandations, aucun plan d'action, aucun responsable ; la DSI estime que 4 ont été appliquées sans pouvoir le démontrer | rapport de 2024, preuves de mise en œuvre de chaque recommandation, raisons de l'absence de suivi |

L'audit constate et apprécie ; il ne construit pas lui-même l'instance de décision des projets, qui relève de la gérance.

**Périmètre** (a-1) : tout le SI du groupe — logiciel de réservation (hébergé par l'éditeur), gestionnaire de canaux, site et application (hébergés par l'ESN), progiciel de gestion intégré, caisses, serveurs locaux et équipements connectés des domaines (barrières, bornes, gestion technique des piscines, compteurs) —, ainsi que l'organisation de la DSI, les directions qui demandent des projets et les deux prestataires principaux (éditeur et ESN), dont la coopération est demandée par le gérant ; un échantillon de quatre domaines (par exemple deux du littoral et deux de l'arrière-pays) visités autour de leur ouverture ; période examinée : saisons 2027 et 2028. Hors périmètre : les comptes et leur audit, tout test technique de sécurité.

**Référentiel** (a-1) : **COBIT 2019**, référentiel de gouvernance et de management de l'ISACA (annexe 3.6), qui couvre les trois objectifs : évaluer, diriger et surveiller (EDM) pour la décision des projets ; aligner, planifier et organiser (APO) pour le portefeuille et les fournisseurs ; délivrer, servir et soutenir (DSS) pour la disponibilité et les incidents ; surveiller, évaluer et apprécier (MEA) pour la conformité et le suivi des recommandations. En appui : le **RGPD** pour la conformité et **ISO/IEC 27001:2022** pour la sécurité, en principe ; les règles internes du groupe.

**Choix de l'auditeur** (a-5)

| Critère | M. Lucas PELISSORT, contrôleur de gestion volontaire | Cabinet spécialisé |
|---|---|---|
| Indépendance | faible : il dépend chaque jour de la DSI pour ses extractions et utilise le logiciel audité pour les tableaux de bord de la gérance | externe au groupe, sans lien avec la DSI ni avec les directions qui portent les projets |
| Compétences | connaît les données, mais n'a jamais conduit d'audit et n'a pas de formation aux SI ; la conformité au RGPD et la sécurité lui sont étrangères | auditeurs des SI, méthode éprouvée, connaissance des référentiels |
| Charge et calendrier | quinze jours entre février et avril, pour un périmètre large : insuffisant | 30 jours d'auditeur à partir de la mi-mars : travaux sur le terrain avant l'ouverture et avant la pleine saison, rapport début juin, avant le 14 juin |
| Coût | aucun coût externe, mais du temps soustrait au contrôle de gestion | 45 k€, soit environ 1 % des dépenses annuelles du SI (environ 4,6 M€) |

**Recommandation** : confier l'audit au cabinet ; M. PELISSORT est **personne ressource** (extractions de données, connaissance des tableaux de bord), non auditeur. Calendrier : lettre de mission signée début mars ; cadrage et prise de connaissance à la mi-mars ; visites des domaines de fin mars à mi-avril, autour de leur ouverture ; entretiens au siège et revue documentaire jusqu'à mi-mai ; constats validés contradictoirement fin mai ; rapport début juin.

**Livrables** (a-5) : lettre de mission signée par le gérant ; programme de travail ; constats validés contradictoirement avec les audités ; rapport détaillé avec des recommandations hiérarchisées (priorité, responsable, échéance) ; note de synthèse présentée au conseil le 14 juin 2029 ; projet de plan d'action.

**Suivi des recommandations** (a-5) : l'échec de 2024 (15 recommandations sans plan d'action, sans responsable ni échéance) ne doit pas se reproduire. Le gérant arrête un plan d'action dans le mois qui suit le rapport ; chaque recommandation a un responsable, une échéance et une preuve de réalisation attendue ; les recommandations de 2024 encore utiles y sont reprises ; un tableau de suivi est présenté au conseil de surveillance tous les six mois ; un audit de suivi est prévu au début de 2030.

**Réponses tolérées**
- Autres points de contrôle, s'ils découlent d'un constat de l'annexe 3.1 et répondent à l'objectif (par exemple, pour la performance, les engagements de l'ESN sur l'hébergement du site ; pour la gouvernance, le lien des projets avec « Horizon 2033 »).
- Mission mixte (cabinet pilote, M. PELISSORT intégré à l'équipe pour l'analyse des données), si l'indépendance est garantie : il n'apprécie pas les processus dont il dépend.
- Référentiel complémentaire justifié (ISO/IEC 27001:2022 pour la sécurité, ITIL 4 pour la disponibilité des services), si COBIT 2019 reste le cadre principal.
- Présentation en tableau ou en lettre rédigée.

**Erreurs fréquentes**
- *Audit du SI confondu avec l'audit légal des comptes*, ou recours à une norme d'audit (`ET-34`).
- *Objectifs énoncés sans points de contrôle tirés des constats* : morceau de cours (`JUR-T01`, `JUR-T08`).
- *Méthodologie incomplète* : périmètre, livrables ou calendrier oubliés (`JUR-A01`, F10 § 7).
- *Choix de l'auditeur non justifié par l'indépendance et les compétences*, ou volontaire retenu au seul motif qu'il ne coûte rien.
- *Suivi des recommandations oublié*, alors que l'annexe relate l'échec de l'audit de 2024 (`JUR-T08`).
- *Instance de décision des projets construite en détail* : la question demande de la contrôler, non de la concevoir (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, livrables, suivi | F10 § 1.1, § 1.2 et § 7 | notion de cours |
| COBIT 2019 | référentiel de gouvernance et de management, cinq domaines | `cobit_2019` ; F02 § 3 | en vigueur |
| RGPD | critère de conformité, en principe | `rgpd` ; F15 § 0 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | référence d'appui pour la sécurité | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Le registre distribué des avis (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » (registre partagé et synchronisé, consensus, horodatage, immuabilité, registres publics, privés et à permission ; distinction avec une base de données distribuée). Limites : aucun développement ; aucun jeton ni cryptoactif ; aucun droit de la consommation ; effets énergétiques intégrés à l'analyse.

**Annexes mobilisées** : annexe 3.2 (proposition de la fédération, note de Mme DESCARVILLE, questions du conseil), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (vente des séjours en direct et par des plateformes).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Fonctionnement expliqué et appliqué (copie complète du registre dans 15 nœuds synchronisés ; avis regroupés en blocs ; empreinte qui change si une donnée change, chaque bloc contenant l'empreinte du précédent ; bloc ajouté sur validation de la majorité des nœuds ; participants admis par la fédération) ; distinction avec une base de données distribuée ou commune, sous l'autorité d'un administrateur qui peut modifier ou supprimer, en réponse à Mme DESCARVILLE ; ISO 22739 présentée comme un vocabulaire | 0,5 |
| a-2 | Argument nuancé : inaltérabilité pratique et non absolue (8 nœuds sur 15 suffisent) ; le registre garantit l'enregistrement, pas la vérité de l'avis (camping qui inscrit de faux avis favorables, 300 faux avis) ; données personnelles (prénom, commentaire) dans un registre inaltérable, alors qu'une quarantaine de clients demandent chaque année le retrait de leur avis : n'inscrire que des empreintes ; gouvernance du consortium et coût | 0,5 |

**Réponse attendue**

**Le fonctionnement du registre proposé** (a-1). Un **registre distribué** est une base d'enregistrements **répliquée** entre plusieurs participants, les **nœuds**, et mise à jour selon une règle commune, le **consensus**, sans administrateur unique (F11 § 1). Appliqué à la proposition :
- **registre partagé et synchronisé** : la fédération, douze campings et deux plateformes tiennent chacun un nœud, soit 15 nœuds, qui détiennent tous une copie complète ; chaque ajout est recopié dans toutes les copies ;
- **blocs** : les avis sont regroupés par lots, les blocs, ajoutés les uns à la suite des autres et horodatés ;
- **empreintes** : une empreinte est une courte suite de caractères calculée à partir d'un contenu ; si une seule donnée change, l'empreinte change entièrement. Chaque bloc contient l'empreinte du bloc précédent : modifier un ancien avis changerait l'empreinte de son bloc et romprait la chaîne, ce que tous les nœuds verraient. L'empreinte du séjour, calculée à partir de la référence de la réservation et des dates, rattache l'avis à un séjour sans écrire la réservation elle-même ;
- **consensus** : un bloc n'est ajouté que si la majorité des nœuds, soit au moins 8 sur 15, l'a validé ;
- **permission** : seuls les participants admis par la fédération tiennent un nœud ; il s'agit d'un registre de consortium, et non d'un registre public ouvert à tous, ce qui limite aussi sa consommation d'énergie.

ISO 22739:2024 n'en est que le **vocabulaire** (bloc, nœud, consensus) : ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification (annexe 3.6).

**Réponse à Mme DESCARVILLE** (a-1). Une **base de données distribuée**, ou la base commune qu'elle propose, peut être répartie sur plusieurs serveurs et alimentée par plusieurs campings, mais elle reste placée sous l'autorité d'un **administrateur**, ici la fédération, qui peut modifier ou supprimer un avis : la confiance repose sur lui. Le registre distribué organise la confiance entre des acteurs qui ne se font pas confiance — des campings concurrents, des plateformes, la fédération — par le consensus et le chaînage des blocs, sans administrateur unique, au prix d'une plus grande complexité (F11 § 1, `ET-08`). Si tous les participants acceptent la fédération comme tiers de confiance, la base commune suffit, coûte moins et permet de retirer un avis (F11 § 2.2).

**Une promesse à nuancer : des avis « certifiés et indiscutables » ?** (a-2)
1. **Inaltérable en pratique, pas en absolu** : une majorité de nœuds (8 sur 15) qui s'entendraient pourrait réécrire le registre ; et c'est la fédération qui admet les nœuds.
2. **Le registre garantit l'enregistrement, pas la vérité** : un avis faux inscrit reste faux, pour toujours. Le camping qui inscrit les avis peut inscrire des avis favorables inventés ou écarter les avis négatifs ; l'empreinte prouve qu'une référence de séjour a été utilisée, non que l'avis a été écrit par le client (problème de l'« oracle », F11 § 2.3). Le registre ne réduirait les 300 faux avis relevés que si les plateformes n'acceptaient plus que des avis rattachés à un séjour réel.
3. **Indiscutable signifie aussi impossible à retirer** : le prénom et le commentaire sont des données personnelles protégées par le RGPD (annexe 3.6) ; une quarantaine de clients demandent chaque année le retrait de leur avis, ce qu'un registre inaltérable ne permet pas. Il faudrait n'inscrire que l'**empreinte** de l'avis et garder son texte hors du registre (F11 § 2.3).
4. **Gouvernance et coût** : qui admet les nœuds, qui fixe les règles de validation, qui arbitre une contestation ; 6 k€ par an pour tenir un nœud.

**Réponses tolérées**
- Explication du consensus sans calcul de la majorité, si le principe de la validation par plusieurs nœuds est exact.
- Recommandation de participer à un essai, ou au contraire de préférer la base commune, si elle découle de la nuance.
- Mention de la consommation d'énergie faible d'un registre à permission, par opposition aux registres publics à preuve de travail.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée ou distribuée* (`ET-08`).
- *Registre présenté comme garantissant la vérité des avis* ; « inaltérable » sans nuance (F11 § 6).
- *ISO 22739 présentée comme une norme certifiable* (F11 § 6, `JUR-S06`).
- *Jetons, cryptomonnaie, développement ou droit des avis en ligne abordés* : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués | nœuds, blocs, empreintes, consensus, permission ; distinction avec une base de données ; limites | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | données personnelles dans un registre inaltérable, en principe | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – Après la fuite des fiches de clients : les référentiels et les règles (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (ISO/IEC 27001:2022 : système de management de la sécurité de l'information et amélioration continue ; RGPD : sécurité, notification d'une violation ; NIS 2 avec son statut de transposition fourni ; distinction entre norme, référentiel et solution). Limites : aucune qualification pénale, aucune sanction, aucun assujettissement à NIS 2, aucune démarche de certification, aucune analyse juridique.

**Annexes mobilisées** : annexe 3.3 (chronologie de l'incident, comité de direction), annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27002:2022, RGPD, NIS 2, COBIT 2019) et annexe 1.1 (310 000 séjours vendus, un assistant de direction référent informatique par domaine, logiciel de réservation utilisé en ligne par tous les domaines).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Six références classées et caractérisées : ISO/IEC 27001:2022 norme d'exigences d'application volontaire ; ISO/IEC 27002:2022 norme guide des mesures ; RGPD règlement européen directement applicable ; NIS 2 directive à transposer, non transposée en France au 31/12/2026 ; COBIT 2019 référentiel de gouvernance ; PARVELIX Postes solution (produit) | 0,5 |
| a-2 | Réponse aux deux affirmations : la sécurité n'est pas un logiciel (faux courriel, droits d'export trop larges, accès sans second facteur, aucune procédure : un logiciel de protection des postes n'aurait empêché ni la saisie des identifiants ni l'export depuis le logiciel hébergé) ; les normes sont volontaires, mais le RGPD s'impose au groupe qui traite les données de ses clients ; aucun assujettissement à NIS 2 à déterminer | 0,5 |
| a-3 | Système de management de la sécurité de l'information défini (démarche organisée, portée par la direction, fondée sur l'appréciation des risques et l'amélioration continue) ; temps « planifier » et « mettre en œuvre » appliqués au cas (périmètre, engagement du gérant, appréciation des risques, mesures choisies avec ISO/IEC 27002 ; mesures mises en place) | 0,5 |
| a-4 | Temps « vérifier » et « améliorer » appliqués au cas (indicateurs, revue des droits, campagnes d'exercice, revue de direction ; retour d'expérience de janvier 2029, actions correctives) ; apport pour le groupe (approche globale par les risques, sans démarche de certification obligatoire) | 0,5 |
| a-5 | Principes du RGPD appliqués à l'incident : sécurité appropriée des données ; violation de données (divulgation et accès non autorisés à 18 000 fiches) ; notification à l'autorité de contrôle dans les meilleurs délais et si possible dans les 72 heures après en avoir pris connaissance (18 janvier : délai déjà écoulé, notification immédiate avec les motifs du retard) ; information des clients en raison du risque élevé (faux courriels demandant un acompte) ; registre des violations | 0,5 |
| a-6 | Trois mesures qui en découlent, appliquées au cas : procédure de gestion des violations avec rôles et délais ; second facteur d'authentification et droits d'export limités au domaine, revue des droits ; sensibilisation des assistants de direction et des saisonniers aux faux courriels (ou autre mesure justifiée) | 0,5 |

**Réponse attendue**

**Le classement des six références** (a-1) (F02 § 1, F12 § 2, annexe 3.6)

| Référence | Nature | Ce qu'elle est | Caractère pour le groupe |
|---|---|---|---|
| ISO/IEC 27001:2022 | **norme** internationale d'exigences | exigences d'un système de management de la sécurité de l'information ; annexe A de 93 mesures | volontaire |
| ISO/IEC 27002:2022 | **norme** guide (recueil de mesures) | guide de mise en œuvre des 93 mesures, en quatre thèmes ; ne fixe pas d'exigences | volontaire |
| RGPD | **règlement** européen | directement applicable dans tous les États membres ; protège les données personnelles | obligatoire pour tout organisme qui traite des données personnelles, donc pour le groupe |
| NIS 2 | **directive** européenne | fixe des objectifs de cybersécurité que chaque État transpose dans son droit ; non transposée en France au 31/12/2026 | aucun assujettissement n'est à déterminer (annexe 3.6) |
| COBIT 2019 | **référentiel** de bonnes pratiques de gouvernance (ISACA) | 40 objectifs de gouvernance et de management en cinq domaines, à adapter | volontaire ; ce n'est pas un référentiel de sécurité au sens strict |
| PARVELIX Postes | **solution** (produit logiciel) | logiciel de protection des postes de travail proposé par un éditeur | outil possible parmi d'autres mesures |

**Réponse aux deux affirmations** (a-2)
- **« Il suffit d'acheter un logiciel de sécurité » (M. ORNASSIER)** : l'incident ne vient pas d'un virus. Un faux courriel a trompé un assistant de direction, jamais sensibilisé depuis 2022 ; l'accès au logiciel de réservation ne demande qu'un identifiant et un mot de passe ; un compte de domaine peut exporter les fiches de tous les domaines ; aucune revue des droits n'a été faite ; l'attaque a été découverte au bout de neuf jours, par les clients, et personne ne savait quoi faire. PARVELIX Postes, installé sur les postes, n'aurait empêché ni la saisie des identifiants sur une fausse page ni l'export depuis un logiciel hébergé par l'éditeur. La sécurité combine des mesures organisationnelles, humaines, juridiques et techniques, choisies à partir des risques (F12 § 1, `ET-01`).
- **« Nous ne sommes pas concernés par ces normes » (Mme DESCARVILLE)** : il est vrai que les normes ISO/IEC et COBIT 2019 sont d'application volontaire ; elles offrent une méthode. Mais le RGPD n'est pas une norme : c'est un règlement qui s'impose à tout organisme qui traite des données personnelles, y compris un groupe de campings qui gère les fiches de centaines de milliers de clients (310 000 séjours par an). NIS 2 est une directive non transposée en France au 31/12/2026 : la question de son application au groupe n'est pas à trancher ici.

**Ce qu'apporterait un système de management de la sécurité de l'information** (a-3, a-4). Un **système de management de la sécurité de l'information** (SMSI) est un ensemble organisé de politiques, de rôles, de processus et de mesures, porté par la direction, qui permet de traiter la sécurité de façon continue à partir de l'appréciation des risques ; ISO/IEC 27001:2022 en fixe les exigences selon un cycle d'amélioration continue (annexe 3.6, F12 § 2) :

| Temps | Contenu | Application au groupe |
|---|---|---|
| **Planifier** (a-3) | contexte et périmètre, engagement de la direction, politique de sécurité, appréciation des risques, choix des mesures | périmètre : logiciel de réservation et ses accès, site et application, serveurs locaux et équipements des domaines, prestataires ; engagement du gérant, qui fait de la sécurité un sujet du comité de direction ; appréciation des risques à partir de l'incident (hameçonnage, droits trop larges, fuite de données des clients) ; choix des mesures avec le guide ISO/IEC 27002:2022 |
| **Mettre en œuvre** (a-3) | déploiement des mesures, ressources, compétences, sensibilisation | second facteur d'authentification, droits limités, procédure de violation, sensibilisation des 34 assistants de direction et des saisonniers, exigences de sécurité dans le contrat de l'éditeur |
| **Vérifier** (a-4) | mesure, contrôle, audit interne, revue de direction | indicateurs (part des comptes avec second facteur, délai de détection), revue semestrielle des droits, campagnes d'exercice de faux courriels, revue annuelle par le gérant |
| **Améliorer** (a-4) | traitement des écarts, actions correctives | retour d'expérience de l'incident de janvier 2029, mise à jour de l'appréciation des risques et des mesures |

**Apport** (a-4) : une approche globale et durable plutôt qu'un achat ponctuel ; une sécurité fondée sur les risques réels du groupe, portée par la direction et non par la seule DSI ; une amélioration continue après chaque incident. Le groupe peut s'en inspirer sans viser une reconnaissance formelle.

**Les principes du RGPD qui s'appliquent à l'incident** (a-5) (annexe 3.6, F15 § 6)
- **Sécurité** : le groupe doit protéger les données de ses clients par des mesures appropriées ; un accès sans second facteur et des droits d'export étendus à tout le groupe ne le sont pas.
- **Violation de données** : l'export de 18 000 fiches (identité, adresse, courriel, téléphone, séjours) par un tiers est un accès et une divulgation non autorisés, donc une violation de données personnelles, qui touche leur confidentialité.
- **Notification à l'autorité de contrôle** : la violation présente un risque pour les personnes, puisque des clients ont déjà reçu de faux courriels demandant un acompte ; elle doit être notifiée dans les meilleurs délais et, si possible, 72 heures au plus tard après que le groupe en a pris connaissance, soit le jeudi 18 janvier 2029, quand l'éditeur a retrouvé l'export. Le 22 janvier, ce délai est écoulé : la notification doit être faite sans attendre, en expliquant le retard, puis complétée.
- **Information des personnes** : le risque est élevé (hameçonnage ciblé, perte d'argent possible) : les 18 000 clients concernés sont informés dans les meilleurs délais, avec des conseils (ne régler aucun acompte sur un compte inconnu, se méfier des courriels citant leur séjour).
- **Registre des violations** : la violation y est inscrite (faits, personnes concernées, conséquences, mesures prises).

**Trois mesures qui en découlent** (a-6)
1. **Une procédure de gestion des violations de données**, écrite et connue : qui alerte (centre d'appels, DSI, domaines), qui apprécie le risque (Mme TRESSAGUE, personne chargée de la protection des données, avec la DSI), qui décide de notifier (le gérant), dans quels délais ; modèles d'information des clients ; concours de l'éditeur prévu au contrat ; registre des violations.
2. **Des accès protégés au logiciel de réservation** : second facteur d'authentification pour tous les comptes ; droits limités au domaine de l'utilisateur ; export massif réservé à quelques comptes du siège, tracé et signalé ; revue des droits avant chaque saison ; alertes de l'éditeur sur les exports inhabituels, pour ne plus découvrir une fuite au bout de neuf jours.
3. **La sensibilisation** des 34 assistants de direction, des équipes d'accueil et des saisonniers aux faux courriels, avant l'ouverture d'avril, puis des exercices réguliers ; un message aux clients rappelant que le groupe ne demande jamais de paiement par courriel.

**Réponses tolérées**
- ISO/IEC 27002:2022 présentée comme un « recueil de bonnes pratiques » ou un « code de bonnes pratiques », si elle est distinguée de la norme d'exigences.
- Prise de connaissance datée autrement (le 22 janvier pour la personne chargée de la protection des données), si le candidat souligne le retard et la nécessité de notifier immédiatement.
- Autre troisième mesure justifiée par l'annexe : clauses de sécurité et d'alerte dans le contrat de l'éditeur, désignation d'un responsable de la sécurité des SI.

**Erreurs fréquentes**
- *Norme, référentiel, règlement et solution confondus* (« installer ISO 27001 », « COBIT est un logiciel ») (`ET-01`, `JUR-S06`).
- *COBIT 2019 présenté comme un référentiel de sécurité* (`ET-11`, `JUR-G04`).
- *NIS 2 confondue avec le RGPD* (`ET-10`) ; statut de la directive affirmé sans renvoi aux repères datés de l'annexe 3.6, ou application au groupe tranchée (`ET-41`).
- *Sécurité réduite à un outil technique* (`JUR-S06`).
- *Délai de notification inventé* (24 ou 48 heures) ou confondu avec l'alerte précoce de NIS 2 (F15 § 9).
- *Qualification pénale de l'intrusion, sanctions, droits des personnes ou bases légales développés* : hors sujet (UE 1, `JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Norme, référentiel, solution | distinction | F02 § 1 ; F12 § 2 | notion de cours |
| ISO/IEC 27001:2022 | exigences d'un système de management de la sécurité de l'information, amélioration continue, 93 mesures en annexe A | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27002:2022 | guide des 93 mesures en quatre thèmes | `iso_27002_2022` ; F12 § 2 | en vigueur |
| RGPD | sécurité, violation, notification dans les 72 heures, information des personnes, registre des violations | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| NIS 2 | directive ; transposition en France non adoptée au 31/12/2026 | `nis2`, `nis2_transposition_fr` ; F12 § 6 | directive en vigueur ; non transposée |
| COBIT 2019 | référentiel de gouvernance | `cobit_2019` ; F02 § 3 | en vigueur |

---

### 3.4 – Une politique de sécurité qui intègre les équipements des domaines (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » (politique de sécurité, systèmes critiques, responsabilités, prestataires, pilotage, cellule de crise, mode dégradé, exercices). Limites : aucune mise en œuvre technique ; aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification ; aucune règle de sécurité des piscines.

**Annexes mobilisées** : annexe 3.4 (équipements, incident du samedi 12 août 2028, positions, organisation) et annexe 1.1 (34 domaines, équipements techniques connectés, un assistant de direction référent informatique par domaine, saisonniers en juillet et en août, troisième objectif d'« Horizon 2033 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe, à partir des risques, les objectifs, le périmètre, les principes, l'organisation et les règles, décliné en charte et en procédures) ; objectifs de disponibilité, d'intégrité, de confidentialité et de traçabilité appliqués au cas ; périmètre étendu aux équipements techniques des domaines et aux fabricants | 0,5 |
| a-2 | Inventaire commun des équipements (lieu, fabricant, propriétaire, criticité, accès, mots de passe, version) ; systèmes critiques identifiés et justifiés par l'accueil des clients, la durée d'arrêt supportable et la période (barrières d'entrée et logiciel de réservation le samedi en juillet et en août, gestion technique des piscines ; bornes et compteurs moins critiques) ; priorité de traitement avant l'ouverture d'avril 2029 | 0,5 |
| a-3 | Responsabilités entre le service technique (propriétaire des équipements, relation avec les fabricants) et la DSI (sécurité des raccordements, des comptes et des mises à jour ; aucun équipement relié sans son avis) ; accès des fabricants encadrés (fermés par défaut, ouverts à la demande, nominatifs, limités dans le temps, tracés ; mots de passe d'origine remplacés ; mises à jour annoncées et jamais le samedi en saison ; clauses de sécurité et assistance le samedi dans les contrats) ; cloisonnement des équipements par rapport aux postes de l'accueil, en principe | 0,5 |
| b-1 | Pilotage : politique approuvée par le gérant ; responsable de la sécurité des SI désigné, rattaché à la gérance ; comité de sécurité (gérant ou son délégué, DSI, service technique, exploitation, personne chargée de la protection des données, un directeur de domaine) ; sécurité à l'ordre du jour du comité de direction ; revue annuelle et compte rendu au conseil de surveillance | 0,5 |
| b-2 | Résilience organisationnelle pour la pleine saison : cellule de crise et astreinte commune DSI – service technique les samedis de juillet et d'août ; modes dégradés écrits (ouverture manuelle de la barrière au-delà d'un délai fixé, décidée par le directeur, entrées notées à partir de la liste des arrivées imprimée la veille ; accueil sans logiciel de réservation) ; exercices avant l'ouverture et avant juillet ; retour d'expérience de l'incident du 12 août | 0,5 |
| b-3 | Un indicateur complet (formule, source, fréquence, cible datée, axe) relié au cas | 0,5 |

**Réponse attendue**

*a) Les principes de la politique de sécurité*

**Définition et objectifs** (a-1). La **politique de sécurité du système d'information** est le document de référence, approuvé par la direction, qui fixe, à partir de l'analyse des risques, les objectifs de sécurité, le périmètre, les principes, l'organisation et les responsabilités, et qui se décline en une charte opposable aux utilisateurs et en procédures (F12 § 1, `ET-27`). Le groupe n'en a pas : la DSI s'occupe de la sécurité en plus de ses missions, sans responsable désigné, et le comité de direction n'en avait jamais traité avant la fuite de janvier 2029. Objectifs appliqués au cas :
- **disponibilité** des systèmes qui permettent d'accueillir les clients, surtout le samedi en juillet et en août ;
- **intégrité** des équipements et de leurs réglages, que des mises à jour à distance non annoncées peuvent dérégler ;
- **confidentialité** des données des clients, dont les lectures des plaques ;
- **traçabilité** des accès à distance des fabricants et des interventions.

**Périmètre** : tout le système d'information, y compris les **équipements techniques des domaines** (barrières, bornes, gestion technique des piscines, compteurs), les serveurs locaux et les réseaux des domaines, ainsi que les prestataires et les fabricants qui y accèdent. La position de M. VELMONTAIS (« ces équipements ne sont pas de l'informatique ») n'est plus tenable : ils sont reliés au réseau des domaines, le même que celui des postes de l'accueil, et pilotés par le serveur local.

**Inventaire et systèmes critiques** (a-2). Premier principe : un **inventaire unique**, tenu conjointement par le service technique et la DSI, de chaque équipement (domaine, type, fabricant, propriétaire, criticité, accès à distance, mot de passe changé ou non, version). La criticité dépend de l'effet d'un arrêt sur l'accueil des clients, de la durée d'arrêt supportable et de la période :

| Système | Criticité | Justification |
|---|---|---|
| Barrières d'entrée (70) | **critique** | sans barrière, les clients n'entrent pas : 300 arrivées attendues l'après-midi du samedi 12 août 2028, entrée bloquée deux heures ; arrêt supportable de quelques minutes un samedi de juillet ou d'août |
| Logiciel de réservation | **critique** | accueil, attribution des hébergements, arrivées et départs ; deux interruptions des samedis d'arrivée en juillet 2028 |
| Gestion technique des piscines (34) | **critique** en saison | arrêt de la filtration ou du traitement de l'eau : piscine fermée, service attendu par les clients ; mots de passe d'origine sur 30 domaines sur 34 |
| Bornes électriques (5 500) | importante | une panne gêne un emplacement à la fois ; une attaque sur l'ensemble des bornes d'un domaine serait plus grave |
| Compteurs connectés (9 domaines) | moindre | relevés de consommation, sans effet immédiat sur les clients |

Les mesures sont appliquées en priorité aux systèmes critiques, avant l'ouverture des domaines en avril 2029.

**Responsabilités et accès des fabricants** (a-3)
- **Le service technique** est propriétaire des équipements : il en assure le fonctionnement, la maintenance et la relation avec les fabricants ; **la DSI** est responsable de leur sécurité : raccordement au réseau, comptes et mots de passe, validation des mises à jour, surveillance. Règle : aucun équipement n'est relié au réseau d'un domaine sans avis de la DSI ; tout nouveau contrat de fabricant est signé après son avis. M. POURCHERAN n'a pas à devenir informaticien ni M. VELMONTAIS technicien : la politique organise leur coopération.
- **Les accès des fabricants** : aucun accès permanent ; un accès fermé par défaut, ouvert à la demande pour une intervention, nominatif, limité dans le temps et tracé ; les **mots de passe d'origine** sont remplacés partout, à commencer par celui, commun, des 70 barrières ; les **mises à jour** sont annoncées, planifiées avec le domaine, jamais le samedi en juillet et en août, et réversibles.
- **Les contrats** des trois fabricants comportent des exigences de sécurité (accès encadrés, information avant intervention, signalement des incidents) et une assistance joignable le samedi en saison.
- **Le cloisonnement**, en principe, des équipements techniques par rapport aux postes de l'accueil, pour qu'un incident sur l'un ne se propage pas à l'autre, sans paramétrage d'équipement à décrire.

*b) Le pilotage et la résilience organisationnelle*

**Pilotage** (b-1)
- La politique est **approuvée par le gérant** et présentée au comité de direction ; la sécurité devient un point régulier de son ordre du jour.
- Un **responsable de la sécurité des SI** est désigné, rattaché à la gérance plutôt qu'au DSI, pour piloter la politique, l'inventaire, les incidents et la sensibilisation avec la DSI et le service technique.
- Un **comité de sécurité**, avant la saison, en juillet et après la saison : gérant ou son délégué, DSI, responsable de la sécurité, service technique, direction de l'exploitation, Mme TRESSAGUE pour les données personnelles, un directeur de domaine.
- Une **revue annuelle** de la politique et un compte rendu au conseil de surveillance, qui s'inquiète de la tenue du SI en été.

**Résilience organisationnelle pour la pleine saison** (b-2)
- **Cellule de crise** : composition fixée à l'avance (directeur de l'exploitation ou gérant, DSI, service technique, direction commerciale pour la communication aux clients, personne chargée de la protection des données si des données sont touchées) ; **astreinte commune** de la DSI et du service technique les samedis de juillet et d'août ; un numéro unique et une liste des contacts des fabricants.
- **Modes dégradés écrits** pour chaque système critique : au-delà d'un délai fixé (par exemple 15 minutes un samedi), le directeur du domaine, ou son adjoint, fait ouvrir la barrière à la main ; les entrées sont notées à partir de la liste des arrivées du jour, imprimée la veille, puis saisies ; l'accueil fonctionne sans le logiciel de réservation à partir de cette liste et du plan des hébergements. Le mode dégradé maintient l'activité ; le retour à la normale est une étape distincte.
- **Exercices** : avant l'ouverture d'avril et avant juillet, simulation d'une barrière bloquée un samedi et d'une indisponibilité du logiciel de réservation, avec les directeurs, les assistants de direction et les saisonniers d'accueil.
- **Retour d'expérience** de l'incident du 12 août 2028 (mise à jour non annoncée, assistance fermée, personne habilitée à décider) et après chaque incident.

**Un indicateur** (b-3)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des équipements techniques connectés sécurisés | nombre d'équipements inventoriés dont le mot de passe d'origine a été remplacé et dont l'accès à distance du fabricant est fermé par défaut / nombre d'équipements techniques connectés inventoriés × 100 | inventaire commun de la DSI et du service technique, journal des accès à distance | mensuelle jusqu'à l'été 2029, puis trimestrielle | 100 % des barrières et des gestions techniques des piscines avant l'ouverture d'avril 2029 ; 100 % de tous les équipements avant le 1er juillet 2029 | processus |

**Réponses tolérées**
- Autre indicateur complet et relié au cas : délai entre le blocage d'une barrière et son ouverture manuelle (cible : 15 minutes au plus) ; part des domaines ayant réalisé un exercice de mode dégradé avant juillet (cible : 34 sur 34) ; nombre de mises à jour de fabricants installées sans annonce (cible : zéro).
- Responsable de la sécurité des SI rattaché au DSI, si le candidat discute le risque de conflit d'intérêts et prévoit un accès direct au gérant.
- Gestion technique des piscines classée « importante » plutôt que critique, si le classement est justifié.
- Mention de la démarche Zero Trust comme cadre d'architecture (vérifier chaque accès), et non comme un produit.

**Erreurs fréquentes**
- *Sécurité réduite à une liste d'outils techniques* ou à des réglages (`JUR-S06`).
- *Politique de sécurité confondue avec la charte informatique* (`ET-27`).
- *Équipements techniques laissés hors du périmètre*, ou responsabilité attribuée à un seul service sans coopération.
- *Systèmes critiques non justifiés* par l'effet de leur arrêt sur l'activité et la période.
- *Mode dégradé et retour à la normale confondus* (`ET-02`, `JUR-S02`).
- *Responsable de la sécurité présenté comme un technicien* (`ET-15`).
- *Indicateur incomplet ou générique* (`ET-18`, `JUR-A02`).
- *Test technique, paramétrage d'équipement ou règle de sécurité des piscines* : hors programme (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | définition, objectifs (CID et traçabilité), acteurs | F12 § 1 | notion de cours |
| Continuité et crise | mode dégradé, cellule de crise, exercices, retour d'expérience | F12 § 4 et § 5 | notion de cours |
| ISO/IEC 27001:2022 | rôles définis, implication de la direction, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.5 – Un système d'information responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » (instance, charte, accessibilité, éthique de l'IA) ; `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » (écoconception des pages et des médias selon le RGESN, mutualisation, durée de vie et réemploi des serveurs) ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (choix d'hébergement, modèles frugaux, tension entre IA et sobriété, grille de maturité). Limites : aucune obligation légale d'accessibilité à analyser ; aucun calcul d'émissions ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre.

**Annexes mobilisées** : annexe 3.5 (retour de l'association, projet d'assistant, constats de la DSI), annexe 3.6 (AI Act, RGPD, RGESN) et annexe 1.1 (quatrième objectif d'« Horizon 2033 » : rendre les séjours accessibles aux personnes en situation de handicap, réduire les consommations ; 58 % de ventes directes à porter à 70 % ; domaines ouverts d'avril à octobre, saison à allonger de mars à novembre).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI orientée RSE définie (enjeux environnementaux, sociaux et éthiques intégrés aux décisions sur le SI, dans la gouvernance globale et non en ajout marginal) ; instance (comité du numérique responsable rattaché au gérant, composition, missions, compte rendu au conseil) et charte du numérique responsable appliquées au cas | 0,5 |
| a-2 | Mesure pour l'accessibilité appliquée au cas (corriger les défauts relevés : boutons sans texte, calendrier, vérification par images, filtre « hébergement adapté » ; exigence d'accessibilité dans le contrat de l'ESN et recette avec des utilisateurs de l'association avant chaque version ; lien avec l'objectif d'« Horizon 2033 » et les ventes directes : 40 % des réservations d'hébergements adaptés par téléphone) | 0,5 |
| a-3 | Règles éthiques de l'assistant : informer le client qu'il échange avec une IA ; ne pas l'orienter à son insu vers les offres les plus chères ; IA générative qui produit un contenu plausible mais non garanti, distincte de l'apprentissage automatique : disponibilités et prix lus dans le logiciel de réservation, passage à un conseiller ; données des conversations (hébergement hors de l'Union, réutilisation refusée) ; accessibilité de l'assistant | 0,5 |
| b-1 | Hébergement (localisation dans l'Union, énergie, données environnementales et réversibilité exigées de l'hébergeur) et choix d'un modèle d'IA frugal adapté à la tâche, plutôt que « le plus puissant », avec un périmètre limité et une mesure de sa consommation ; tension entre IA et sobriété | 0,5 |
| b-2 | Stockage des photos et vidéos (24 To contre 6 en 2025 : purge des photos des hébergements remplacés, deux formats au lieu de cinq, vidéo non lancée automatiquement, compatibilité avec les liaisons de faible débit des 12 domaines de l'arrière-pays, RGESN) ; équipements des domaines (34 serveurs utilisés à 15 % hors été : dimensionner au besoin, mutualiser, mettre en veille hors saison, allonger la durée de vie plutôt que tout remplacer en 2030 par des serveurs plus puissants, réemploi) | 0,5 |
| c-1 | Grille de maturité à quatre niveaux, chacun caractérisé ; groupe situé au premier niveau, avec quelques amorces du deuxième, justifié par l'annexe ; niveau visé | 0,5 |
| c-2 | Un indicateur complet (formule, source, fréquence, cible datée, axe) relié au cas | 0,5 |

**Réponse attendue**

*a) Une gouvernance du SI orientée RSE*

**Définition, instance et charte** (a-1). Une **gouvernance du SI orientée RSE** intègre les enjeux **environnementaux** (sobriété), **sociaux** (inclusion, accessibilité) et **éthiques** (usage des données et de l'IA) dans les décisions sur le système d'information — projets, achats, usages —, au sein de la gouvernance globale du groupe et non comme un ajout confié à une seule personne (F14 § 0 et § 8). Le groupe n'a aucune instance pour ces enjeux ; l'eau et l'énergie sont suivies par la direction de l'exploitation, sans la DSI ; aucune charte n'existe.
- **Un comité du numérique responsable**, rattaché au gérant et présidé par lui ou par son délégué, trois fois par an : DSI, direction commerciale, direction de l'exploitation, service technique, Mme TRESSAGUE pour les données personnelles, un directeur de domaine ; l'association de personnes aveugles et malvoyantes est consultée sur l'accessibilité. Il fixe les engagements numériques du quatrième objectif d'« Horizon 2033 », donne son avis sur tout projet qui touche l'accessibilité, l'IA ou l'empreinte du SI (dont l'assistant), suit les indicateurs et rend compte chaque année au conseil de surveillance.
- **Une charte du numérique responsable**, approuvée par le gérant : principes (accessibilité, sobriété, éthique des données et de l'IA, durée de vie des équipements) ; règles pour les projets (critères d'accessibilité et d'écoconception dans tout cahier des charges, avis du comité pour tout usage de l'IA) ; règles d'usage pour les salariés et les saisonniers.

**L'accessibilité numérique** (a-2). Le test de février 2029 montre un site et une application inutilisables avec un lecteur d'écran (cinq testeurs sur six bloqués sur le site, tous sur l'application) et un filtre « hébergement adapté » introuvable ; 40 % des réservations des hébergements adaptés passent par le téléphone, contre 10 % pour les autres : l'inaccessibilité contredit à la fois l'objectif d'accessibilité et celui des ventes directes d'« Horizon 2033 ». Mesure : corriger en priorité les défauts relevés (textes associés aux boutons, calendrier utilisable au clavier, vérification « je ne suis pas un robot » non visuelle, filtre visible dans la recherche) ; inscrire une exigence d'accessibilité dans le contrat de l'ESN, avec une recette par des utilisateurs de l'association avant chaque nouvelle version ; tant que les corrections ne sont pas faites, une ligne téléphonique sans attente pour les réservations d'hébergements adaptés. Aucune donnée sur le handicap n'est collectée : l'hébergement adapté reste un type d'hébergement.

**Les règles éthiques de l'assistant conversationnel** (a-3)
1. **Transparence** : le client est informé qu'il échange avec un système d'IA (obligation applicable depuis le 02/08/2026, annexe 3.6).
2. **Loyauté** : l'assistant répond au besoin exprimé par le client ; il n'est pas réglé pour présenter d'abord les offres les plus chères à son insu. Ce réglage, que la direction commerciale envisage pour le panier moyen, pose d'abord une question de loyauté envers le client : le comité l'écarte, ou exige au moins que le client en soit informé. L'annexe 3.6 rappelle que l'AI Act interdit les techniques manipulatrices ; un simple classement des offres n'en relève pas nécessairement, mais un assistant réglé pour orienter le client à son insu s'en approcherait. Aucune analyse juridique n'est attendue.
3. **Fiabilité et contrôle humain** : un grand modèle d'IA générative **produit** des réponses plausibles mais non garanties exactes ; il ne se confond pas avec l'apprentissage automatique, qui prédit ou classe à partir de données (F13 § 1). L'affirmation de l'ESN (« il ne se trompe jamais sur les disponibilités ») est fausse par nature : les disponibilités et les prix doivent être lus dans le logiciel de réservation, jamais rédigés par le modèle ; le client peut à tout moment passer à un conseiller.
4. **Données** : les conversations contiennent des données personnelles ; leur hébergement hors de l'Union européenne est un transfert encadré par le RGPD, et leur réutilisation pour améliorer les modèles du fournisseur est refusée ; la durée de conservation est réduite au strict nécessaire ; la personne chargée de la protection des données est associée au projet.
5. **Inclusion et maîtrise de l'IA** : l'assistant est lui-même accessible avec un lecteur d'écran ; les équipes commerciales sont formées à son usage et à ses limites.

*b) Une stratégie de transition numérique responsable* (b-1, b-2)

| Levier | Constats de l'annexe 3.5 | Stratégie proposée |
|---|---|---|
| **Hébergement** (b-1) | site et application hébergés par l'ESN ; assistant prévu chez un fournisseur hors de l'Union européenne | choisir, au renouvellement des contrats, un hébergement situé dans l'Union, alimenté par une énergie peu carbonée, dont l'exploitant communique ses données environnementales (énergie, efficacité de son centre de données) et garantit la réversibilité ; dimensionner les capacités à la pointe réelle de l'été et les réduire hors saison |
| **Modèle d'IA de l'assistant** (b-1) | « le plus puissant du marché », hors de l'Union | questionner d'abord le besoin : un site accessible et rapide répond à une partie des questions ; puis retenir un modèle plus petit, suffisant pour des questions sur les séjours et les disponibilités, hébergé dans l'Union, sur un périmètre limité (questions fréquentes, recherche de séjour, passage à un conseiller), avec une mesure de sa consommation avant toute extension : l'IA générative accroît l'empreinte du SI, ce qui doit être arbitré au regard de la valeur apportée |
| **Stockage des photos et vidéos** (b-2) | 24 To en 2028 contre 6 To en 2025 ; cinq formats par photo ; photos des hébergements remplacés jamais supprimées ; vidéo en haute définition lancée automatiquement | supprimer les photos des hébergements remplacés ; garder deux formats au plus ; ne plus lancer la vidéo automatiquement ; alléger les pages selon les critères du RGESN, en particulier la compatibilité avec les connexions de faible débit, au bénéfice des clients des 12 domaines de l'arrière-pays reliés par radio et des téléphones anciens |
| **Équipements des domaines** (b-2) | 34 serveurs de 2019 et 2020, en marche toute l'année, utilisés à 15 % hors de juillet et d'août ; remplacement de tous prévu en 2030 par des serveurs plus puissants | dimensionner au besoin réel plutôt qu'à la puissance ; regrouper ce qui peut l'être ; mettre en veille ou arrêter les serveurs des domaines fermés, en tenant compte de l'allongement de la saison de mars à novembre ; garder ceux qui fonctionnent plutôt que tout remplacer ; réemployer ou reconditionner les équipements retirés ; critères environnementaux dans les achats (durée de garantie, réparabilité, reprise) |

La sobriété consiste ici à questionner le besoin (une vidéo qui se lance seule, cinq formats, le modèle « le plus puissant », des serveurs plus puissants), et pas seulement à consommer moins d'énergie pour le même usage (`ET-12`).

*c) Une grille de maturité et un indicateur*

**Grille de maturité du numérique responsable** (c-1)

| Niveau | Caractéristiques |
|---|---|
| 1 – Initial | actions isolées et à l'initiative de quelques personnes ; aucune instance ni charte ; aucune mesure ; les choix du SI se font sans critère d'accessibilité, d'éthique ou d'environnement |
| 2 – Engagé | diagnostic réalisé ; charte adoptée ; référent désigné ; premières mesures (stockage, accessibilité) ; quelques critères dans les nouveaux projets |
| 3 – Intégré | comité actif rattaché à la direction ; critères d'accessibilité, d'éthique de l'IA et d'écoconception dans tous les projets et tous les achats du SI ; indicateurs suivis au tableau de bord du SI ; trajectoire datée |
| 4 – Exemplaire | amélioration continue ; résultats publiés auprès des clients ; usagers associés aux choix ; numérique mis au service des objectifs d'eau et d'énergie du groupe |

**Situation du groupe** : niveau 1, avec quelques amorces du niveau 2. Niveau 1 : aucune instance ni charte, aucune mesure de l'empreinte du SI, un projet d'assistant choisi sur la seule puissance et sur le panier moyen, un stockage multiplié par quatre sans règle, des serveurs à remplacer par plus puissant sans examen du besoin. Amorces du niveau 2 : l'accessibilité figure dans « Horizon 2033 » et la direction commerciale a fait tester le site par une association. Cible proposée : niveau 3 en 2031, à mi-parcours d'« Horizon 2033 ».

**Un indicateur** (c-2)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des parcours clés du site et de l'application réalisables avec un lecteur d'écran | nombre de parcours clés que tous les testeurs mènent à leur terme / nombre de parcours clés testés × 100 (parcours : rechercher un séjour avec le filtre « hébergement adapté », réserver, payer, consulter sa réservation) | tests conduits avec l'association de personnes aveugles et malvoyantes, compte rendu de recette de l'ESN | semestrielle (avant la saison et à l'automne) | 100 % avant l'ouverture de la saison 2030, contre aucun parcours clé de réservation réalisable par tous les testeurs, ni sur le site ni sur l'application, en février 2029 | social |

**Réponses tolérées**
- Autre indicateur complet et relié au cas : volume stocké des photos et vidéos des domaines (cible : 12 To au plus à la fin de 2030, contre 24 To en 2028, axe environnement) ; part des réservations d'hébergements adaptés faites en ligne ; taux d'utilisation moyen des serveurs locaux hors de juillet et d'août.
- Rapprochement du réglage de l'assistant avec les pratiques interdites par l'AI Act, présenté avec prudence et sans analyse juridique.
- Instance confiée au comité de direction élargi, si elle a des missions et un rattachement précis.
- Grille à quatre niveaux nommés autrement, si chaque niveau est caractérisé et si le groupe y est situé avec des preuves.
- Renoncement à l'assistant, ou report après la mise en accessibilité du site, s'il est argumenté.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* ; stratégie réduite à des gestes (`ET-12`, F14 § 8).
- *IA présentée comme infaillible* ou *IA générative confondue avec l'apprentissage automatique* (`ET-09`, F13 § 7).
- *Opportunités de l'assistant sans risques*, ou éthique réduite à un slogan (`ET-19`).
- *Durabilité traitée en ajout marginal*, sans instance ni lien avec « Horizon 2033 » (F14 § 8).
- *Obligation légale d'accessibilité, calcul d'émissions ou chiffre d'étude nationale* : hors sujet (`JUR-T07`).
- *Hébergement « souverain » réduit à un hébergement en France* (`ET-37`).
- *Indicateur générique ou incomplet* (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance orientée RSE | instance, charte, inclusion, éthique, sobriété | F14 § 0 et § 8 | notion de cours |
| Numérique responsable | sobriété, hébergement, centres de données, durée de vie, achats | F14 § 3 et § 5 | notion de cours |
| IA générative | typologie, risques, gouvernance | F13 § 1, § 3 et § 4 | notion de cours |
| AI Act | maîtrise de l'IA et pratiques interdites depuis le 02/02/2025 ; information des personnes depuis le 02/08/2026 | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée |
| RGPD | transferts hors de l'Union encadrés, en principe | `rgpd` ; F15 § 7 | applicable depuis le 25/05/2018 |
| RGESN, version 2024 | écoconception, compatibilité avec les connexions de faible débit | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
