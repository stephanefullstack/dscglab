# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 141 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0, facteurs de succès de l'audit et impact sur les états financiers ; § 1.1 et § 1.2, définition, types et démarche de l'audit du SI ; § 2, contrôle interne du SI et COSO ; § 4, impact des risques SI sur les états financiers ; § 7, pièges), F11 registres distribués (§ 1, principes et distinction avec une base de données ; § 2, usages, grille d'opportunité et limites ; § 3.4, ISO 22739 ; § 6, pièges), F12 sécurité et résilience (§ 1, acteurs ; § 2, référentiels ; § 4, analyse d'impact sur l'activité, plans de continuité et de reprise, ISO 22301 ; § 10, pièges), F14 numérique responsable (§ 2, RGESN ; § 3, Green IT, sobriété et actions ; § 4, indicateurs et EcoIndex ; § 5, achats responsables ; § 8, pièges), F15 RGPD opérationnel (§ 1, personne chargée de la protection des données ; § 6, violation de données), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 5, ITIL), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, ordres de grandeur, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 59 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les conditions de réussite de l'audit de la chaîne des médicaments | `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2,5 |
| 3.2 Les trois usages proposés par CERTAVÈLE | `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT | 1 |
| 3.3 L'analyse d'impact sur les processus | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers | 3 |
| 3.4 Les rôles et les responsabilités autour des systèmes critiques | `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3 |
| 3.5 Une stratégie SI responsable pour le réseau | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale | 3,5 |
| **Dossier 3 – Auditer, protéger et rendre responsable le système d'information** |  | **13** |

Répartition indicative : connaissances (facteurs de succès et points de vigilance de l'audit du SI, typologie des applications des registres distribués et distinction avec une base de données partagée, méthode de l'analyse d'impact, durée maximale d'interruption admissible et perte de données maximale admissible, rôles de la direction, du responsable de la sécurité des SI et de la personne chargée de la protection des données, sobriété numérique et stratégie SI responsable : items 3.1 a-1, 3.2 a-1, 3.3 a-1, 3.4 a-1, 3.5 a-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 59 minutes.

Aucune norme d'audit, aucun audit légal, aucune écriture ni règle comptable, aucune règle de la pharmacie vétérinaire au-delà des faits donnés, aucune fiscalité, aucun développement de registre, aucune qualification pénale, aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification, aucun calcul d'émissions et aucun assujettissement à un cadre de durabilité ne sont demandés.

---

### 3.1 – Les conditions de réussite de l'audit de la chaîne des médicaments (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI » (indépendance, accès aux données, compétences pluridisciplinaires, adhésion des audités, suites données aux recommandations). Limites : aucune démarche complète de la mission, aucune lettre de mission ; aucun constat d'audit ; aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable ; aucune règle de la pharmacie vétérinaire au-delà des faits.

**Annexes mobilisées** : annexe 3.1 (chaîne des médicaments, premiers éléments, décision de l'assemblée du samedi 24 mars 2029, préparation, propos recueillis), annexe 3.6 (COBIT 2019, COSO 2013) et annexe 1.1 (140 vétérinaires associés propriétaires du réseau, trois logiciels utilisés par 34, 18 et 10 cliniques, centrale d'achat, troisième objectif de « Réseau 2032 » : usage raisonné des antibiotiques).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard d'un référentiel, à partir de preuves, qui débouche sur des recommandations), distinct de l'audit légal ; facteurs de succès et points de vigilance usuels énoncés (mandat et indépendance, compétences pluridisciplinaires, accès aux données, adhésion des audités, périmètre et calendrier réalistes, suites des recommandations) | 0,5 |
| a-2 | Premier facteur de succès appliqué : un mandat clair et l'indépendance des auditeurs (mandat de l'assemblée, objectifs et périmètre écrits, rapport à l'assemblée du 28 juin) ; réponse aux deux offres qui menacent l'indépendance (ingénieur qui a paramétré le module de pharmacie, tableaux des écarts du responsable de la centrale) : extractions faites par l'équipe d'audit, personnes concernées entendues comme audités | 0,5 |
| a-3 | Deux autres facteurs de succès appliqués : des compétences pluridisciplinaires (auditeurs sans connaissance du métier vétérinaire : un vétérinaire et une auxiliaire de cliniques non auditées associés à l'équipe, grilles COBIT 2019 et COSO) ; l'accès aux données (trois logiciels, codes différents, extraction du logiciel C par l'éditeur en trois semaines, 20 registres papier, progiciel de la centrale : demandes d'extraction dès avril, accès en lecture, table de correspondance des codes) | 0,5 |
| a-4 | Premier point de vigilance : l'adhésion des associés audités (« audit de contrôle », refus d'ouvrir les registres) et réponse (parrainage du président, objectif annoncé d'amélioration de la chaîne et de fiabilité de la déclaration, résultats présentés par logiciel et par étape plutôt que par personne, validation contradictoire, vétérinaire associé dans l'équipe) | 0,5 |
| a-5 | Deux autres points de vigilance, avec leur réponse : la représentativité de l'échantillon (12 volontaires, tous du logiciel A, aucune clinique mixte, alors que 0,30 M€ des 0,4 M€ d'écart viennent des logiciels B et C et la moitié des cliniques mixtes : échantillon raisonné couvrant les trois logiciels et des cliniques mixtes) ; le calendrier (dix semaines, campagnes de printemps jusqu'à la fin de mai, DSI indisponible avant juillet : phasage, travaux sur pièces d'abord, terrain des cliniques mixtes en juin, rapport d'étape le 28 juin si nécessaire) | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel fixé à l'avance (règles internes, bonnes pratiques, référentiel de gouvernance comme COBIT 2019, cadre de contrôle interne comme le COSO), la gouvernance, la performance, la sécurité et la conformité d'un SI ou d'un processus qui s'appuie sur lui, à partir de preuves, et qui débouche sur des recommandations hiérarchisées (F10 § 1.1). Il ne se confond pas avec l'audit légal des comptes : l'assemblée ne demande pas si les comptes sont réguliers, mais si la chaîne des médicaments, de l'ordonnance à la déclaration annuelle, est maîtrisée par le système d'information et ses contrôles. Sa réussite tient à des **facteurs** qu'il faut réunir avant le lancement (un mandat clair et l'indépendance des auditeurs, des compétences pluridisciplinaires, l'accès aux données et aux personnes) et à des **points de vigilance** qu'il faut surveiller pendant la mission (l'adhésion des audités, un périmètre et un échantillon pertinents, un calendrier réaliste, les suites données aux recommandations) (F10 § 0) (a-1).

**Trois facteurs de succès à réunir** :

| Facteur | Ce qu'il exige | Application au cas (annexe 3.1) | Réponse proposée |
|---|---|---|---|
| Un mandat clair et l'indépendance des auditeurs (a-2) | l'audit est commandé par une instance qui peut en recevoir les conclusions ; ses objectifs et son périmètre sont écrits ; les auditeurs n'examinent ni leur propre travail ni celui dont ils dépendent | le mandat de l'assemblée des associés existe, mais il ne fixe ni objectifs précis ni périmètre détaillé ; le DSI propose de prêter l'ingénieur qui a paramétré le module de pharmacie du logiciel A, qui serait juge et partie ; le responsable de la centrale veut fournir « ses propres tableaux des écarts », alors que la centrale est l'un des maillons audités | faire préciser par le président, au nom de l'assemblée, les objectifs (expliquer les écarts d'inventaire et l'écart entre déclaration et achats, apprécier les contrôles de chaque étape) et le périmètre (les six étapes, de l'ordonnance à la déclaration) ; rapport remis au président et à la directrice générale, puis présenté à l'assemblée du jeudi 28 juin 2029 ; l'ingénieur du DSI et le responsable de la centrale sont entendus comme audités ; les extractions sont faites par l'équipe d'audit ou sous son contrôle, et les tableaux de la centrale servent seulement de point de départ, rapprochés des données du progiciel |
| Des compétences pluridisciplinaires (a-3) | l'équipe réunit des compétences en SI, en contrôle interne et dans le métier audité | les deux auditeurs du cabinet connaissent les progiciels de gestion et le contrôle interne, mais « ne distinguent pas un vaccin d'un antibiotique » ; la chaîne traverse les cliniques, les élevages, la centrale et trois logiciels | associer à l'équipe, pour la durée de la mission, un vétérinaire associé et une auxiliaire spécialisée vétérinaire de cliniques non auditées, qui expliquent les pratiques (délivrance en élevage, carnets à souches, registres) ; organiser les travaux selon une grille fondée sur COBIT 2019 et sur les composantes du COSO (activités de contrôle, dont les contrôles généraux sur la technologie ; information et communication) (annexe 3.6) |
| L'accès aux données et aux personnes (a-3) | l'auditeur obtient à temps, sans filtre, les données et les entretiens nécessaires | les données sont dans trois logiciels qui codent différemment le même médicament ; l'extraction du logiciel C demande trois semaines à l'éditeur, contre facture ; 20 cliniques tiennent un registre papier ; les commandes du logiciel B échappent à la centrale ; le DSI n'a personne avant juillet | commander dès le lancement, le lundi 16 avril, l'extraction du logiciel C à l'éditeur et celles des logiciels A et B et du progiciel ; obtenir des accès en lecture seule ; établir avec la centrale une table de correspondance des codes des médicaments de l'échantillon ; prévoir la consultation sur place des registres papier et des carnets à souches ; obtenir du président et de la directrice générale que chaque clinique de l'échantillon ouvre ses registres |

**Trois points de vigilance, avec la réponse à chacun** :

1. **L'adhésion des associés audités** (a-4) : les 140 associés sont propriétaires du réseau et directeurs de clinique ; M. MERLAUDIN voit un « audit de contrôle » qui cherche « qui se sert dans les stocks » et refuse d'ouvrir ses registres ; la directrice générale craint un audit qui « braque les associés » un an avant le logiciel unique. Réponse : le président, qui a proposé l'audit, le présente lui-même lors d'une réunion de lancement comme un moyen de fiabiliser la chaîne, de rendre la déclaration exacte et de servir le troisième objectif de « Réseau 2032 », non de désigner un coupable ; les résultats sont présentés par étape et par logiciel, sans classement nominatif des cliniques ; chaque constat est validé contradictoirement avec la clinique concernée ; la présence d'un vétérinaire associé dans l'équipe rassure sur la compréhension du métier.
2. **La représentativité de l'échantillon** (a-5) : l'échantillon proposé réunit les 12 cliniques volontaires, toutes du logiciel A, sans aucune clinique mixte, alors que l'écart d'inventaire provient pour 0,30 M€ sur 0,4 M€ des logiciels B et C, que la moitié vient des 10 cliniques mixtes et que l'écart sur les antibiotiques est mesuré sur les seules cliniques mixtes. Un tel échantillon conclurait à tort que la chaîne est maîtrisée. Réponse : un échantillon raisonné de même taille, qui couvre les trois logiciels, au moins trois ou quatre cliniques mixtes et au moins une clinique à registre papier, choisi par l'équipe d'audit et validé par le président.
3. **Le calendrier** (a-5) : dix semaines entre le lundi 16 avril et le jeudi 28 juin, pendant les campagnes de vaccination de printemps qui occupent les vétérinaires des cliniques mixtes jusqu'à la fin de mai, avec une extraction du logiciel C qui prend trois semaines et une DSI indisponible avant juillet. Réponse : phaser la mission (avril et mai : extractions, rapprochements sur pièces, entretiens à la centrale et dans les cliniques pour animaux de compagnie ; juin : terrain dans les cliniques mixtes) ; si les délais ne tiennent pas, présenter le 28 juin un rapport d'étape, puis le rapport final à une date fixée par l'assemblée.

La demande de la directrice générale (« pas de rapport qui finisse dans un tiroir ») appelle aussi un plan d'action : chaque recommandation reçoit un responsable, une priorité et une échéance, et son suivi est présenté aux associés.

**Réponses tolérées**
- Autre répartition entre facteurs de succès et points de vigilance (par exemple l'adhésion des audités présentée comme facteur de succès, l'accès aux données comme point de vigilance), si les trois et trois éléments sont appliqués à l'annexe et assortis d'une réponse.
- Point de vigilance sur les suites données aux recommandations (demande de la directrice générale), sur la confidentialité des données des propriétaires et des éleveurs consultées par les auditeurs, ou sur le coût et la durée de l'appui du cabinet, à la place de l'un des trois retenus.
- Mission confiée au cabinet pour la partie centrale d'achat, ou rattachement de la mission au président plutôt qu'à la directrice générale, si l'indépendance est argumentée.

**Erreurs fréquentes**
- *Audit du SI confondu avec l'audit légal des comptes*, ou contrôle des stocks au sens comptable développé (`ET-34`).
- *Facteurs de succès et points de vigilance énoncés sans application au cas* : morceau de cours (`JUR-T01`, `ET-39`).
- *Démarche complète de la mission ou lettre de mission rédigée* à la place des conditions de réussite ; *constats d'audit rédigés* (`JUR-T07`).
- *Échantillon des volontaires accepté sans examen*, alors que l'annexe montre où sont les écarts (`JUR-T08`).
- *Règles de la pharmacie vétérinaire analysées* au-delà des faits donnés : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, facteurs de succès et points de vigilance | F10 § 0, § 1.1, § 1.2 et § 7 | notion de cours |
| COBIT 2019 | référentiel de gouvernance et de management, utilisable comme grille d'audit | `cobit_2019` ; F02 § 1 ; F10 § 2 | en vigueur |
| COSO 2013 | cinq composantes, dix-sept principes, contrôles généraux sur la technologie | `coso_2013` ; F10 § 2 | en vigueur |

---

### 3.2 – Les trois usages proposés par CERTAVÈLE (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT ». Limites : aucun développement de registre ni de contrat intelligent ; aucune fiscalité ; aucune écriture ; aucun cryptoactif étudié ; effets énergétiques intégrés à l'analyse.

**Annexes mobilisées** : annexe 3.2 (faits, note de CERTAVÈLE, réactions), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (10 cliniques mixtes, 1 100 élevages, troisième et quatrième objectifs de « Réseau 2032 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Registre distribué distingué d'une base de données partagée (répliqué entre nœuds, consensus, sans administrateur unique, historique pratiquement inaltérable, utile entre acteurs qui ne se font pas confiance) ; les trois usages situés (traçabilité d'une filière ; certification de documents ; jetons non fongibles), la finance décentralisée n'étant visée par aucun ; réponse sur ISO 22739 (vocabulaire, non certifiable) | 0,5 |
| a-2 | Pertinence appréciée pour chacun et recommandation différenciée : traçabilité prématurée tant que la chaîne interne n'est pas fiable (saisie, codes, oracle), à reconsidérer avec la filière ; certificats vérifiés par un service du réseau, sans données personnelles inscrites sur un registre public ; jetons de collection écartés (hors des missions de soins, risques d'image et de spéculation, énergie) | 0,5 |

**Réponse attendue**

Un **registre distribué** est répliqué entre plusieurs nœuds et mis à jour selon une règle de consensus, sans administrateur unique ; dans une blockchain, les blocs sont chaînés par des empreintes, si bien qu'une modification ultérieure est pratiquement impossible à dissimuler. Une **base de données partagée** peut être alimentée et consultée par plusieurs partenaires, mais un administrateur la contrôle et peut la modifier. Le registre n'a donc d'intérêt que si plusieurs acteurs écrivent dans le même registre sans tiers de confiance accepté de tous, et s'il faut un historique horodaté opposable ; sinon, une base de données bien administrée suffit, pour un coût et une consommation d'énergie moindres (F11 § 1 et § 2.2). C'est la réponse à la question de Mme TRENVAULT (a-1).

| Usage proposé | Place dans la typologie (a-1) | Pertinence pour le réseau (a-2) |
|---|---|---|
| 1. Antibiotiques tracés du grossiste à l'élevage | **traçabilité** d'une filière : plusieurs acteurs (grossiste, centrale, clinique, éleveur) inscrivent chacun leur étape | l'usage répond au troisième objectif de « Réseau 2032 », et plusieurs acteurs indépendants écrivent ; mais le registre garantit l'enregistrement, non la vérité de ce qui est saisi : une délivrance en élevage sur dix n'est déjà pas saisie, le même médicament a quatre codes différents, et M. SOLBREUX doute que les éleveurs inscrivent leurs lots (problème de l'« oracle ») ; tant que CERTAVÈLE fait seule fonctionner les nœuds, un seul acteur contrôle le registre ; la déclaration « ne se fera pas toute seule » si les données sont fausses ; 60 k€ par an |
| 2. Certificats de vaccination vérifiables | **certification** de documents (preuve d'existence et d'intégrité d'un document à une date) | le besoin est réel (trois faux certificats), mais un seul émetteur, le réseau, en qui les pensions ont confiance : un code imprimé qui renvoie à une page de vérification du réseau, affichant le certificat d'origine, suffit ; inscrire le nom du propriétaire et le numéro d'identification de l'animal sur une blockchain publique, lisible par tous et inaltérable, contredit la minimisation et la durée de conservation limitée des données personnelles (RGPD, annexe 3.6) : au plus, seule l'empreinte du certificat pourrait y figurer |
| 3. Jetons de collection | **jetons non fongibles** : actifs numériques uniques, échangeables sur une place de marché | aucun lien avec les soins ni avec « Réseau 2032 » ; risque d'image pour un réseau de soins qui encouragerait la spéculation de ses clients ; consommation d'énergie du registre ; dépendance à CERTAVÈLE et à une place de marché ; revenu incertain |

Aucun usage ne relève de la **finance décentralisée** (prêts ou échanges sans intermédiaire), quatrième catégorie de la typologie. Quant à ISO 22739:2024, c'est une norme de **vocabulaire** : elle ne fixe aucune exigence et ne donne lieu à aucune certification (annexe 3.6) ; le « certificat » promis par CERTAVÈLE n'a pas de sens et ne prouve aucun sérieux (a-1).

**Recommandation** (a-2) : ne retenir aucune des trois propositions en l'état. Pour les antibiotiques, fiabiliser d'abord la chaîne interne (saisie immédiate des délivrances, codes communs, logiciel unique en 2030), puis reconsidérer un registre de consortium si le grossiste, les éleveurs et d'autres vétérinaires veulent partager une traçabilité, avec des nœuds ouverts à plusieurs acteurs et un consensus économe en énergie. Pour les certificats, mettre en place une vérification par un service du réseau. Écarter les jetons de collection.

**Réponses tolérées**
- Essai limité de la traçabilité avec quelques élevages volontaires d'une clinique mixte, si les conditions sont posées (saisie, codes communs, ouverture des nœuds, énergie, coût) et si la fiabilisation interne reste prioritaire.
- Inscription de la seule empreinte des certificats sur un registre public, si l'absence de donnée personnelle et le faible apport par rapport à un service du réseau sont relevés.
- Mention de l'horodatage comme catégorie à part, ou des contrats intelligents en principe.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée*, ou registre présenté comme utile sans grille d'opportunité (`ET-08`).
- *ISO 22739 présentée comme une norme certifiable* (F11 § 6) ; *référentiels et solutions confondus* (`JUR-S06`, `ET-01`).
- *Registre présenté comme garantissant la vérité des données saisies* (F11 § 2.3) ; *consommation d'énergie oubliée* (F11 § 6) ; *opportunités sans risques* (`ET-19`).
- *Fiscalité, écritures ou régime des cryptoactifs développés* : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués | principes, typologie des usages, grille d'opportunité, limites | F11 § 1, § 2 et § 6 | notion de cours |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation et durée limitée, incompatibles avec l'inscription de données personnelles en clair sur un registre public | `rgpd` ; F11 § 2.3 ; F15 | applicable depuis le 25/05/2018 |

---

### 3.3 – L'analyse d'impact sur les processus (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » (analyse d'impact sur l'activité, processus et périodes critiques ; démarches d'appréciation des risques citées en principe). Limites : aucune écriture, aucune règle comptable ; aucun calcul de risque ; aucune grille d'impact déjà construite par un autre dossier.

**Annexes mobilisées** : annexe 3.3 (cinq processus, sauvegardes, propos recueillis, échelle de la direction générale), annexe 3.6 (ISO 31000:2018, ISO 22301:2019) et annexe 1.1 (128 M€ de chiffre d'affaires dont 84 M€ de consultations et d'actes et 44 M€ de ventes de médicaments et d'aliments, quatre centres hospitaliers, exercice civil).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Méthode de l'analyse d'impact sur les processus : inventaire des processus et de leurs ressources, critères et échelle fixés à l'avance, impacts d'une interruption selon sa durée, périodes critiques, durée maximale d'interruption admissible et perte de données maximale admissible, validation par la direction ; place dans la démarche (gestion des risques selon ISO 31000, première étape de la continuité selon ISO 22301, fondement des plans de continuité et de reprise) | 0,5 |
| a-2 | Urgences et hospitalisation (soins 4, financier 3, image 3 ou 4, réglementaire 2 ; aucune solution de repli ; durée admissible d'une heure au plus, perte de données de quelques minutes) et consultations (soins 3, financier 3 car l'essentiel est reporté, image 3, réglementaire 1 ou 2 ; une demi-journée ; perte d'une heure au plus), cotations justifiées | 0,5 |
| a-3 | Délivrance des médicaments (soins 3, financier 2 car décalé, image 2, réglementaire 4 ; une demi-journée au comptoir, une journée en élevage hors campagne ; aucune délivrance perdue) et facturation et encaissement (soins 1, financier 3 car décalé, image 2, réglementaire 2, plus élevé à la clôture ; deux jours, une journée autour du 31 décembre ; perte de quelques heures, factures manuscrites ressaisies), cotations justifiées | 0,5 |
| a-4 | Approvisionnement par la centrale (cotations de 1 hors campagne, soins 3 pendant les campagnes de printemps ; trois à cinq jours, deux jours au printemps ; perte d'une journée) et classement justifié selon les périodes (urgences et hospitalisation, puis consultations et délivrance, puis facturation, qui remonte à la clôture, puis approvisionnement, qui remonte au printemps) | 0,5 |
| a-5 | Lecture d'ensemble : pertes de données admissibles comparées aux sauvegardes actuelles (sauvegarde hebdomadaire des logiciels B et C, quotidienne ailleurs, incompatible avec quelques minutes pour les urgences) ; dépendances communes (logiciel de gestion vétérinaire, archivage des images, réseau) ; besoin de solutions de repli | 0,5 |
| a-6 | Deux conséquences sur les états financiers, appliquées au cas : ventes de fin d'exercice non rattachées à temps et clôture retardée (cas de janvier 2028, date du 10 janvier), chiffre d'affaires perdu ou décalé et créances ; stocks de médicaments inexacts (délivrances non saisies, inventaire à refaire), charges supplémentaires (examens refaits) | 0,5 |

**Réponse attendue**

L'**analyse d'impact sur les processus** (ou analyse d'impact sur l'activité) recense les processus de l'organisation et les ressources du SI dont ils dépendent, puis évalue pour chacun, selon des critères et une échelle fixés à l'avance, les effets d'une interruption à mesure qu'elle dure, en repérant les périodes où ils sont les plus graves. Elle en déduit deux seuils : la **durée maximale d'interruption admissible**, au-delà de laquelle les conséquences deviennent inacceptables, et la **perte de données maximale admissible**, c'est-à-dire l'ancienneté maximale des données que l'on accepte de perdre, qui fixe la fréquence des sauvegardes. Ses résultats sont validés par la direction, qui accepte ainsi un niveau d'impact. Elle ne recherche ni les menaces ni leur probabilité : elle dit ce qui est critique et pour combien de temps. Elle s'inscrit dans le processus de management du risque décrit par ISO 31000:2018 (identification, analyse, évaluation, traitement) et constitue la première étape du système de management de la continuité d'ISO 22301:2019, qui fonde les plans de continuité et de reprise (annexe 3.6, F12 § 4) (a-1).

**Grille d'impact d'une journée d'interruption** (échelle de la direction générale, annexe 3.3) :

| Processus | Soins | Financier | Image | Réglementaire | Durée maximale d'interruption admissible | Perte de données maximale admissible |
|---|---|---|---|---|---|---|
| Urgences et hospitalisation (a-2) | **4** : animaux en urgence ou hospitalisés soignés sans dossier ni images ; aucune solution de repli | **3** : environ 80 k€ par jour, perdus (urgences envoyées vers un autre centre, souvent hors du réseau) | **3**, voire **4** : propriétaires en détresse, animaux transférés, réputation des centres | **2** : prescriptions des animaux hospitalisés à ressaisir | **une heure au plus**, jour et nuit, y compris le week-end (« une heure sans le système, c'est déjà trop ») | **quelques minutes** : prescriptions et soins en cours, images |
| Consultations (a-2) | **3** : vaccinations possibles, mais traitements en cours et antécédents inaccessibles au-delà d'une matinée | **3** : environ 200 k€ par jour ouvré (niveau 4), mais rendez-vous en grande partie reportés, donc décalés | **3** : propriétaires qui « partent » | **1** à **2** | **une demi-journée**, l'agenda imprimé la veille permettant de tenir la matinée | **une heure** au plus (dossiers et comptes rendus de la journée) |
| Délivrance des médicaments (a-3) | **3** : traitements retardés, en particulier dans les élevages | **2** : environ 130 k€ de ventes par jour ouvré (niveau 3), notées sur papier ou sur le carnet à souches puis ressaisies, donc décalées | **2** | **4** : registres et déclaration annuelle impossibles à tenir exactement si des délivrances ne sont pas saisies (une sur dix en élevage aujourd'hui) | **une demi-journée** au comptoir, sur papier ressaisi le jour même ; **une journée** en élevage hors campagne, moins pendant les campagnes de printemps | **aucune délivrance perdue** : saisie le jour même, sauvegarde au moins quotidienne |
| Facturation et encaissement (a-3) | **1** | **3** : environ 400 k€ facturés par jour ouvré (niveau 4), décalés et non perdus, les terminaux de paiement fonctionnant seuls | **2** : factures tardives | **2** en cours d'année ; plus élevé à la clôture (ventes et stocks à intégrer au progiciel avant le 10 janvier) | **deux jours ouvrés** en cours d'année ; **une journée** entre le 20 décembre et le 10 janvier | **quelques heures**, les factures manuscrites étant conservées et ressaisies |
| Approvisionnement par la centrale (a-4) | **1** hors campagne (environ deux mois de stock en moyenne) ; **3** pendant les campagnes de printemps (une à deux semaines de vaccins, « la campagne s'arrête ») | **1** : pas de chiffre d'affaires en jeu tant que les stocks tiennent | **1**, **2** au printemps auprès des éleveurs | **1** | **trois à cinq jours ouvrés**, deux pendant les campagnes de printemps, grâce aux commandes par téléphone au grossiste | **une journée** (commandes à repasser) |

**Classement par ordre de criticité** (a-4) : 1. urgences et hospitalisation, seul processus coté 4 sur les soins, sans solution de repli et critique jour et nuit ; 2. consultations et 3. délivrance des médicaments, qui pèsent le plus sur le chiffre d'affaires et, pour la délivrance, sur la traçabilité des antibiotiques ; 4. facturation et encaissement, qui monte au deuxième rang entre le 20 décembre et le 10 janvier ; 5. approvisionnement par la centrale, qui devient critique pendant les campagnes de vaccination de printemps. Le classement dépend donc de la période : c'est l'un des apports de l'analyse.

**Lecture d'ensemble** (a-5) : les pertes de données admissibles ne sont pas tenues par les sauvegardes actuelles : les serveurs des 28 cliniques des logiciels B et C ne sont sauvegardés qu'une fois par semaine, ce qui expose à perdre jusqu'à une semaine de dossiers, de délivrances et de factures, et la sauvegarde quotidienne du logiciel A et des systèmes d'archivage ne suffit pas aux urgences, où quelques minutes sont admissibles. Les cinq processus dépendent des mêmes ressources (logiciel de gestion vétérinaire, réseau, archivage des images pour les centres, progiciel pour la facturation et la centrale) : ce sont elles qu'il faut protéger en priorité. Enfin, les solutions de repli manquent là où l'impact est le plus fort (urgences) et ne sont qu'informelles ailleurs (agenda imprimé dans une partie seulement des cliniques).

**Deux conséquences d'une interruption sur les états financiers** (a-6) :
1. **Le chiffre d'affaires, les créances et le calendrier de clôture** : une interruption de la facturation ou du logiciel d'une clinique fait perdre ou décaler du chiffre d'affaires et retarde l'encaissement ; autour du 31 décembre, elle empêche d'arrêter à temps les ventes de l'exercice : en janvier 2028, les ventes de fin décembre d'une clinique du logiciel C ne sont arrivées dans le progiciel qu'après le 10 janvier, ce qui retarde la clôture et fait courir le risque de rattacher des ventes au mauvais exercice.
2. **Les stocks et les charges** : des délivrances non saisies pendant une interruption rendent le stock théorique faux ; l'inventaire au 31 décembre doit alors être refait (cas de janvier 2028) et la valeur des stocks de médicaments au bilan devient incertaine, comme le montre déjà l'écart de 0,4 M€ de l'annexe 3.1. S'y ajoutent des charges sans contrepartie (examens refaits, transferts d'animaux, heures de ressaisie). Aucune écriture n'est à proposer : il suffit de relier l'interruption aux rubriques touchées.

**Réponses tolérées**
- Cotations différentes d'un niveau, si elles sont justifiées par les repères de l'annexe 3.3 et l'échelle ; financier coté au niveau du montant brut si la règle du montant décalé est discutée.
- Autres durées et pertes admissibles, si elles sont justifiées par les solutions de repli, les périodes critiques et les sauvegardes.
- Délivrance classée avant les consultations, en raison de la traçabilité des antibiotiques, ou facturation classée avant la délivrance en fin d'année, si le classement est argumenté.
- Autre conséquence sur les états financiers justifiée par l'annexe : perte d'activité durable et incidence sur la continuité de l'activité d'un centre si l'interruption se prolongeait.

**Erreurs fréquentes**
- *Analyse d'impact confondue avec l'appréciation des risques* (menaces, probabilités) ou avec le plan de continuité lui-même (F12 § 4).
- *Durée maximale d'interruption admissible et perte de données maximale admissible confondues, inversées ou omises* (`ET-03`, `JUR-S02`).
- *Grille sans périodes critiques*, alors que l'annexe donne les nuits, les week-ends, les campagnes de printemps et la clôture (`JUR-T08`).
- *Impact sur les états financiers limité au coût de l'incident*, sans lien avec le chiffre d'affaires, les stocks et la clôture (F10 § 7) ; *écritures ou règles comptables développées* : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité | processus critiques, périodes critiques, durée maximale d'interruption admissible, perte de données maximale admissible | F12 § 4 | notion de cours |
| Impact sur les états financiers | chiffre d'affaires, créances, stocks, calendrier de clôture | F10 § 0 et § 4 | notion de cours |
| ISO 31000:2018 | processus de management du risque, en principe | `iso_31000_2018` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | analyse des impacts, première étape de la continuité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.4 – Les rôles et les responsabilités autour des systèmes critiques (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques » (responsable de la sécurité des SI, son positionnement et son indépendance vis-à-vis du DSI, personne chargée de la protection des données, direction, utilisateurs, prestataires). Limites : aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification ; aucun assujettissement à un texte sur la cybersécurité ; aucune analyse du contrat ni du choix de l'hébergeur ; aucune qualification pénale ; aucune instance générale de gouvernance du SI.

**Annexes mobilisées** : annexe 3.4 (chronologie, organisation actuelle, listes des systèmes jugés critiques, propos recueillis), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019, ITIL 4, RGPD) et annexe 1.1 (quatre centres hospitaliers, trois logiciels, progiciel de gestion, centrale d'achat, portail des éleveurs, DSI de 24 personnes, quatrième objectif de « Réseau 2032 » : sécuriser les soins).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Rôles présentés comme une organisation et non comme des outils (ISO/IEC 27001 : direction impliquée, rôles définis et attribués) ; direction générale (fixe le niveau de risque accepté, valide la liste des systèmes critiques, donne les moyens, décide en crise) ; responsable de la sécurité des SI (pilote les risques et les règles, coordonne les crises, contrôle les prestataires ; un poste, et non l'ingénieur « quand il a le temps ») rattaché à la directrice générale, et non au DSI, avec justification (conflit d'intérêts : la DSI exploite et gère les prestataires) | 0,5 |
| a-2 | Autres acteurs appliqués aux faits : DSI (met en œuvre, exploite, gère les contrats, astreinte), personne chargée de la protection des données (consultée dès qu'un incident touche des données personnelles, distincte du responsable de la sécurité ; informée dix jours après la première alerte), directeurs de centre et de clinique (responsables métier des systèmes de leur site, décident du mode dégradé), vétérinaires (alertent par un canal connu, appliquent le mode dégradé), prestataires et éditeurs (interlocuteur de crise joignable, aucun changement sans accord, preuve de leurs engagements) | 0,5 |
| a-3 | Liste commune des systèmes critiques, fondée sur un critère commun (impact sur les soins et les obligations, et non le point de vue de chacun), hiérarchisée en deux ou trois niveaux, avec un responsable métier par système | 0,5 |
| a-4 | Matrice pour la tenue de la liste des systèmes critiques et pour les changements apportés à un système critique (un seul A par activité, information préalable du réseau par le prestataire, accord du responsable métier) | 0,5 |
| a-5 | Matrice pour la conduite d'une crise, cohérente avec les rôles (décision de la direction générale ou de son délégué, coordination par le responsable de la sécurité, alerte par les vétérinaires, consultation de la personne chargée de la protection des données) | 0,5 |
| a-6 | Un indicateur complet (formule, source, fréquence, cible, axe), relié à l'incident (37 heures avant que la directrice générale soit informée) | 0,5 |

**Réponse attendue**

La sécurité des systèmes critiques n'est pas une liste d'outils (« installer les correctifs et surveiller les serveurs », dit le DSI) : elle repose sur des **rôles clairs**, depuis la direction, qui en porte la responsabilité, jusqu'aux utilisateurs et aux prestataires. ISO/IEC 27001:2022 demande que la direction s'implique et que les rôles et responsabilités en matière de sécurité soient définis et attribués (annexe 3.6, F12 § 1). L'incident de février 2029 montre l'inverse : une vétérinaire qui « ne savait pas à qui » donner l'alerte, une directrice générale informée trente-sept heures après la première alerte, une décision de retour à la version précédente attendue jusqu'au mardi, faute de savoir qui devait la prendre, et une personne chargée de la protection des données informée dix jours après la première alerte.

**Rôles proposés** (a-1 et a-2) :

| Acteur | Rôle et responsabilités | Faits de l'annexe 3.4 auxquels il répond |
|---|---|---|
| Direction générale (a-1) | porte la responsabilité de la sécurité des systèmes critiques : fixe le niveau de risque accepté, valide la liste des systèmes critiques et leurs exigences, nomme le responsable de la sécurité des SI et lui donne des moyens, décide en cas de crise majeure (retour arrière, transfert des urgences, communication) ou délègue cette décision par écrit ; rend compte au président et aux associés | Mme DROUSSANT informée lundi à 11 h et seule à pouvoir signer la demande, mardi à 15 h |
| Responsable de la sécurité des SI, à créer (a-1) | pilote l'analyse des risques et les règles de sécurité, tient la liste des systèmes critiques, organise la gestion des crises et les exercices, contrôle les engagements des prestataires et des éditeurs, sensibilise les équipes, rend compte à la direction générale par un tableau de bord ; il conseille et contrôle, il n'exploite pas | aucun responsable ; un ingénieur système « quand il a le temps » ; mise à jour installée par le prestataire sans que personne le sache |
| DSI (a-2) | met en œuvre les mesures dans l'exploitation et les projets, assure une astreinte la nuit et le week-end pour les systèmes critiques, gère les contrats des prestataires et des éditeurs, rétablit les systèmes | numéro d'assistance muet le week-end ; message lu le lendemain à 9 h |
| Personne chargée de la protection des données (a-2) | conseille et contrôle le respect des principes du RGPD ; consultée dès qu'un incident peut toucher des données personnelles, pour en apprécier les suites ; distincte du responsable de la sécurité des SI, avec qui elle travaille | M. BERTILLAC informé le 20 février, alors que le système contient le nom et les coordonnées des propriétaires |
| Directeurs de centre et de clinique (a-2) | responsables métier des systèmes critiques de leur site : expriment les exigences (durée d'interruption admissible), approuvent les changements qui les touchent, décident du mode dégradé de leur site (report des opérations, transfert des urgences) | M. LAUDREMONT : « personne ne m'a jamais dit que j'étais responsable » ; renvoi de la décision entre la DSI et le centre |
| Vétérinaires et équipes de soins (a-2) | appliquent les règles d'usage et le mode dégradé, alertent sans délai par un canal connu, joignable jour et nuit | Mme ARVENIER a donné l'alerte « sans savoir à qui » |
| Prestataires et éditeurs (a-2) | désignent un interlocuteur de crise joignable jour et nuit, n'apportent aucun changement à un système critique sans information préalable et accord, alertent le réseau, prouvent le respect de leurs engagements ; ces engagements sont nommés dans les contrats, sans analyse juridique | STOLVÈRE a installé une mise à jour le samedi soir sans prévenir ; l'éditeur n'ouvre que du lundi au vendredi |

**Le rattachement du responsable de la sécurité des SI** (a-1) : je propose de le rattacher à la **directrice générale**, avec un lien fonctionnel étroit avec la DSI. Placé sous le DSI, il contrôlerait l'exploitation de la DSI et les engagements des prestataires que la DSI choisit et gère : il serait juge et partie, et ses alertes seraient arbitrées par celui qu'elles concernent. Le rattachement à la directrice générale lui donne l'accès à celle qui décide en crise, ce qui a manqué pendant trente-sept heures. C'est un poste à part entière, de pilotage et non de technicien, pour un réseau de 62 cliniques et quatre centres qui soignent jour et nuit ; l'ingénieur système peut rester son relais technique à la DSI.

**Une liste commune des systèmes critiques** (a-3) : les cinq listes de l'annexe reflètent chacune le point de vue de son auteur (la DSI oublie l'archivage des images, la directrice administrative et financière oublie les soins). La liste commune se fonde sur un critère partagé, l'impact d'une interruption sur la sécurité des soins et sur les obligations du réseau, et elle est validée par la direction générale :

| Niveau | Systèmes | Responsable métier |
|---|---|---|
| 1 – vital pour les soins, jour et nuit | logiciels de gestion vétérinaire (dossiers, prescriptions, module de pharmacie) ; systèmes d'archivage des images et appareils d'imagerie des quatre centres ; réseau local et téléphone des urgences des centres | directeurs des centres hospitaliers ; directeurs de clinique |
| 2 – critique pour l'activité et les obligations | progiciel de gestion (comptabilité, achats, paie), critique à la clôture et à la paie ; facturation et terminaux de paiement ; logiciel de l'entrepôt de la centrale, critique au printemps | directrice administrative et financière ; responsable de la centrale d'achat |
| 3 – important, sans effet immédiat sur les soins | prise de rendez-vous en ligne et application des propriétaires ; portail des éleveurs ; messagerie | DSI, avec les directions concernées |

**Matrice des responsabilités** (R : réalise ; A : rend compte et décide, un seul par activité ; C : consulté ; I : informé) (a-4 et a-5) :

| Activité | Direction générale | DSI | Responsable de la sécurité des SI | Personne chargée de la protection des données | Directeurs de centre et de clinique | Vétérinaires | Prestataires et éditeurs |
|---|---|---|---|---|---|---|---|
| Tenue de la liste des systèmes critiques et de leurs exigences (a-4) | A (valide la liste et le niveau de risque accepté) | C (ressources, dépendances, sauvegardes) | R (tient la liste, la revoit chaque année) | C (systèmes contenant des données personnelles) | C (durées d'interruption admissibles de leur site) | I | I (exigences reprises dans leurs engagements) |
| Changements apportés à un système critique (mises à jour, y compris chez un prestataire) (a-4) | I | A (autorise le changement, fixe la date hors des périodes critiques, prévoit le retour arrière) | C (risques) | — | C (accord pour leur site, date) | I (prévenus) | R (informent à l'avance, réalisent, peuvent revenir en arrière) |
| Conduite d'une crise sur un système critique (a-5) | A (décide du retour arrière, du transfert des urgences, de la communication ; décision déléguée par écrit au directeur de centre la nuit) | R (rétablit, astreinte) | R (coordonne la cellule de crise, qualifie l'incident, tient le journal) | C (données personnelles atteintes ou non, suites) | R (mode dégradé de leur site, information des propriétaires) | R (alertent, appliquent le mode dégradé) | R (interlocuteur de crise, investigation, retour arrière) |

La matrice sépare celui qui autorise les changements (la DSI) de celui qui en apprécie les risques (le responsable de la sécurité des SI), oblige les prestataires à prévenir avant toute mise à jour d'un système critique et place la décision de crise à la direction générale, avec une délégation pour la nuit et le week-end : en février 2029, la décision aurait pu être prise dès le dimanche matin si STOLVÈRE avait annoncé sa mise à jour, et dans l'heure qui a suivi le diagnostic de l'éditeur. Les pratiques de gestion des incidents et des changements d'ITIL 4 peuvent servir de cadre (annexe 3.6).

**Indicateur de suivi** (a-6) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Délai moyen d'escalade d'un incident sur un système critique | somme, pour les incidents du trimestre touchant un système critique, des délais entre la première alerte et la prise en charge de l'incident par le responsable de crise désigné / nombre de ces incidents | journal des incidents tenu par le responsable de la sécurité des SI ; journal de l'astreinte de la DSI | trimestrielle | une heure au plus, jour et nuit, à la fin de 2029, contre trente-sept heures en février 2029 avant que la directrice générale, seule à pouvoir décider, soit informée | processus |

**Réponses tolérées**
- Responsable de la sécurité des SI rattaché au DSI, si l'indépendance est discutée et compensée (accès direct et droit d'alerte auprès de la directrice générale, rapport présenté à la direction) ; responsable à temps partagé avec un autre réseau ou externalisé, si le pilotage et l'indépendance sont assurés.
- Liste commune en deux niveaux, ou autre classement justifié par l'impact sur les soins.
- Autres attributions R ou C, si chaque activité garde un seul A et si la matrice est cohérente avec les rôles décrits ; responsable de la sécurité des SI qui rend compte (A) de la tenue de la liste, la direction générale l'approuvant.
- Autre indicateur complet et appliqué au cas : part des systèmes critiques dotés d'un responsable métier, d'un interlocuteur de crise joignable jour et nuit et d'un exercice de crise dans l'année (cible : 100 % à la fin de 2029) ; part des changements sur un système critique annoncés à l'avance.

**Erreurs fréquentes**
- *Sécurité réduite à une liste d'outils techniques* (`JUR-T12`, `JUR-S06`).
- *Responsable de la sécurité des SI présenté comme un technicien*, ou placé sous la seule autorité du DSI sans discussion de son indépendance (`ET-15`).
- *Personne chargée de la protection des données confondue avec le responsable de la sécurité des SI* (`ET-29`).
- *Matrice avec plusieurs A, ou aucun, pour une même activité* ; directeurs de centre, vétérinaires ou prestataires oubliés, alors que l'annexe 3.4 les met en cause (`JUR-T08`).
- *Analyse du contrat, assujettissement à un texte sur la cybersécurité ou réponse technique* : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Acteurs de la sécurité | direction, responsable de la sécurité des SI et son indépendance, personne chargée de la protection des données, utilisateurs, prestataires | F12 § 1 et § 10 ; F15 § 1 | notion de cours |
| ISO/IEC 27001:2022 | rôles et responsabilités définis, implication de la direction, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | gestion de crise et exercices, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |
| ITIL 4 | gestion des incidents et des changements, en principe | `itil_4` ; F02 § 5 | en vigueur |
| RGPD | données des propriétaires dans le système d'archivage, en principe | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.5 – Une stratégie SI responsable pour le réseau (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ». Limites : aucun calcul d'émissions ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; aucune durée de conservation des dossiers médicaux ; aucune instance générale de gouvernance du SI à créer.

**Annexes mobilisées** : annexe 3.5 (constats, demande de la directrice générale), annexe 3.6 (RGESN, EcoIndex, RGPD) et annexe 1.1 (1 240 personnes, quatre centres hospitaliers, application des propriétaires, deuxième et quatrième objectifs de « Réseau 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Principes : sobriété numérique (interroger le besoin avant l'efficacité) distinguée de l'économie d'énergie ; durabilité des équipements (fabrication, durée d'usage, réemploi) ; exigences RSE et environnementales intégrées aux décisions ; stratégie définie (objectifs, actions, responsables, indicateurs, trajectoire), et non une liste de gestes (réponse aux « lumières » et au « tri du papier ») | 0,5 |
| a-2 | Conservation des images : tri des séries ratées et des doublons, règles de conservation par type d'examen décidées avec les vétérinaires, stockage moins coûteux en énergie pour les images anciennes rarement rouvertes, nombre d'exemplaires revu ; volume de 240 To, doublé en trois ans, en trois exemplaires | 0,5 |
| a-3 | Durée de vie des postes : remplacement selon l'état et non tous les quatre ans, objectif de six ans, réparation, réemploi ou reconditionnement des 320 postes retirés, filière de fin de vie suivie ; arrêt des 16 serveurs anciens après reprise des archives utiles | 0,5 |
| a-4 | Impression : ordonnances et comptes rendus envoyés par voie électronique aux propriétaires qui l'acceptent, fin du second exemplaire classé, impression à la demande, parc d'imprimantes réduit ; 3 millions de pages | 0,5 |
| a-5 | Services aux propriétaires et objets connectés : application écoconçue selon le RGESN (vidéos à la demande, poids réduit, compatibilité avec les téléphones anciens), page de rendez-vous améliorée (EcoIndex F) ; objets connectés questionnés (besoin réel, fréquence des mesures, durée de conservation, batterie remplaçable, réemploi des colliers) | 0,5 |
| a-6 | Intégration à la gouvernance du SI (portage par la directrice générale, référent, trajectoire inscrite dans « Réseau 2032 », critère environnemental dans chaque décision de projet, indicateurs au comité de direction et aux associés) et aux achats (critères environnementaux pondérés pour les postes, les imprimantes, l'hébergement et les objets connectés, données environnementales demandées aux prestataires) | 0,5 |
| a-7 | Deux indicateurs complets (formule, source, fréquence, cible, axe), appliqués au cas | 0,5 |

**Réponse attendue**

Une **stratégie SI responsable** fixe des objectifs de réduction de l'empreinte environnementale du système d'information, les traduit en actions appliquées au SI de l'organisation, en confie la responsabilité, les mesure par des indicateurs et les intègre aux décisions du SI (projets, achats, exploitation), plutôt que de les traiter comme un ajout marginal. Elle repose sur la **sobriété numérique**, qui interroge d'abord le besoin (faut-il conserver, imprimer, mesurer, renouveler ?) avant de chercher l'efficacité, et sur la **durabilité** des équipements, dont la fabrication pèse lourd dans l'empreinte du numérique : les faire durer, les réparer, les réemployer. Elle ne se réduit ni à l'électricité ni aux gestes des salariés, ce qui répond aux associés qui parlent « d'éteindre les lumières et de trier le papier ». Elle intègre enfin les **exigences RSE et environnementales** que le réseau s'est données dans le quatrième objectif de « Réseau 2032 », sans qu'aucun assujettissement à un cadre de durabilité soit à déterminer (F14 § 3) (a-1).

**Quatre actions appliquées au cas** :

| Action | Constats de l'annexe 3.5 | Mesures proposées |
|---|---|---|
| 1. Une conservation sobre des images (a-2) | images conservées sans limite, examens complets compris (séries ratées, doublons) ; 120 To à la fin de 2025, 240 To à la fin de 2028, chacune en trois exemplaires, soit 720 To stockés en comptant les trois exemplaires ; moins de 5 % des images de plus de deux ans rouvertes | ne plus conserver les séries ratées et les doublons ; fixer avec les vétérinaires spécialisés en imagerie des règles de conservation par type d'examen (images de diagnostic conservées, séries intermédiaires supprimées) ; déplacer les images anciennes rarement rouvertes vers un stockage moins sollicité ; revoir le nombre d'exemplaires selon la criticité ; arrêter la croissance du volume malgré l'activité |
| 2. Des postes qui durent (a-3) | 1 300 postes remplacés tous les quatre ans « qu'ils fonctionnent ou non » ; 320 postes retirés en 2028 sans suivi ; 16 serveurs anciens allumés jour et nuit | remplacer un poste selon son état et son usage, et non son âge, avec un objectif de six ans d'usage, soit environ 220 achats par an au lieu de 325 ; réparer (batterie, disque, écran) ; réemployer en interne ou faire reconditionner les postes retirés en état de marche, confier les autres à une filière qui atteste de leur traitement ; arrêter les 16 serveurs anciens après reprise des archives utiles |
| 3. Imprimer moins (a-4) | ordonnances, comptes rendus et factures imprimés systématiquement, ordonnances en deux exemplaires, alors que tout est dans les logiciels ; 3 millions de pages en 2028, 180 imprimantes | supprimer l'exemplaire classé des ordonnances ; envoyer ordonnances, comptes rendus et factures par voie électronique aux propriétaires qui l'acceptent, par l'application ou par courriel, et n'imprimer qu'à la demande ; impression recto verso par défaut ; réduire le nombre d'imprimantes au fil des renouvellements |
| 4. Des services numériques et des objets connectés sobres (a-5) | application de 60 Mo à l'installation et 8 Mo à l'ouverture, vidéos lancées automatiquement, inutilisable sur les téléphones de plus de cinq ans ; page de rendez-vous notée F à l'EcoIndex ; 20 000 colliers prévus en 2032, une mesure par minute conservée sans limite, collier changé tous les deux ans | appliquer les critères du RGESN aux évolutions de l'application et du service de rendez-vous : vidéos à la demande, contenus allégés, compatibilité avec les téléphones anciens, ce qui sert aussi les propriétaires mal équipés ; suivre la note EcoIndex de la page de rendez-vous ; avant de lancer les objets connectés, interroger le besoin (quels animaux en tirent un bénéfice réel), fixer la fréquence de mesure utile au suivi (par exemple une synthèse horaire, avec une alerte immédiate en cas d'anomalie), une durée de conservation des mesures, et exiger des colliers à batterie remplaçable, repris et réemployés d'un animal à l'autre |

**Intégration à la gouvernance du SI et aux achats** (a-6) :
- **Gouvernance** : la stratégie est portée par la directrice générale au titre du quatrième objectif de « Réseau 2032 » ; un référent numérique responsable, à la DSI, coordonne les actions et collecte les mesures ; une trajectoire jusqu'en 2032 fixe une cible pour chaque indicateur ; chaque projet du SI (logiciel unique, application, objets connectés) indique ses effets sur ces indicateurs avant d'être décidé ; les indicateurs sont suivis chaque année par le comité de direction et présentés aux associés.
- **Achats** : des critères environnementaux pondérés à côté du prix pour les postes et les imprimantes (durée de garantie, réparabilité, disponibilité des pièces, reconditionné, reprise en fin de vie), pour l'hébergement des images (données de consommation et d'origine de l'énergie, ajustement du volume stocké) et pour les objets connectés (batterie remplaçable, durée de vie, reprise) ; demande aux prestataires d'un rapport environnemental annuel (F14 § 5).

**Deux indicateurs** (a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Durée moyenne d'usage des postes de travail retirés | somme des durées d'usage, en années, des postes retirés dans l'année / nombre de postes retirés dans l'année | inventaire du parc de la DSI (dates de mise en service et de retrait) | annuelle | au moins six ans en 2032, contre quatre ans en 2028 | environnement |
| Volume d'images médicales conservées | somme des volumes conservés dans les quatre systèmes d'archivage, comptés en un exemplaire | relevés de STOLVÈRE et des systèmes d'archivage | trimestrielle, présentée chaque année au comité de direction | au plus 240 To jusqu'en 2032 malgré la hausse de l'activité, contre un doublement en trois ans (120 To à la fin de 2025, 240 To à la fin de 2028) | environnement |

**Réponses tolérées**
- Autres indicateurs complets et appliqués au cas : nombre de pages imprimées par consultation, ou nombre total de pages imprimées (cible : moitié moins en 2030 qu'en 2028) ; part des postes retirés réemployés ou reconditionnés ; note EcoIndex de la page de rendez-vous (cible : C au plus tard en 2030, contre F) ; poids téléchargé à l'ouverture de l'application (cible : 1 Mo, contre 8 Mo).
- Autres mesures par action, si elles s'appuient sur l'annexe 3.5 ; autre cible, si elle est datée et rattachée à la situation de 2028.
- Mention de la distinction entre Green IT et IT for green, si elle est appliquée au cas.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou stratégie réduite à des gestes des salariés (`ET-12`, F14 § 8).
- *Numérique responsable réduit à l'électricité*, sans la fabrication des équipements (`ET-38`).
- *Stratégie réduite à une liste d'actions*, sans responsable, trajectoire ni intégration aux décisions et aux achats (F14 § 8).
- *Indicateurs génériques ou incomplets*, sans source, fréquence ou cible (`ET-18`, `JUR-A02`).
- *Chiffre d'étude nationale cité de mémoire, calcul d'émissions tenté ou assujettissement à un cadre de durabilité recherché* : hors sujet (F14 § 8, `JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Numérique responsable | sobriété, durabilité des équipements, achats responsables, indicateurs | F14 § 3, § 4 et § 5 | notion de cours |
| RGESN, version 2 (2024) | critères d'écoconception, compatibilité avec des équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | en vigueur |
| RGPD | durée de conservation limitée des mesures des objets connectés rattachées aux propriétaires, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
