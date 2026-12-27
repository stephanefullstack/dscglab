# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 123 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, définition, types et démarche de l'audit du SI, livrables ; § 2, contrôles généraux et applicatifs ; § 3.1 et § 3.2, séparation des tâches et piste d'audit ; § 7, pièges), F11 registres distribués et cryptoactifs (§ 1, principes ; § 2, usages, grille d'opportunité et limites ; § 3.1 et § 3.2, ce que MiCA régit et ne régit pas ; § 3.4, ISO 22739 ; § 6, pièges), F12 sécurité et résilience (§ 2, référentiels ; § 3, gestion des identités et des accès, authentification à plusieurs facteurs ; § 4, plans de continuité et de reprise, durée maximale d'interruption et perte de données admissibles, ISO 22301), F14 numérique responsable (§ 1, empreinte et cycle de vie ; § 3, actions ; § 4, indicateurs, scopes, durée de vie, EcoIndex), F15 RGPD opérationnel (§ 2, registre des traitements), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 58 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La mission d'audit du SI des donateurs et des mécènes | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ; `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 Des billets émis comme jetons non fongibles | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations | 1 |
| 3.3 La fiabilisation de la chaîne des recettes de billetterie | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 3,5 |
| 3.4 Les identités, les accès et la continuité de l'exploitation | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3 |
| 3.5 La mesure de l'impact environnemental du système d'information | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, fiabiliser, sécuriser et mesurer l'empreinte du système d'information** |  | **13** |

Répartition indicative : connaissances (audit du SI, grille d'opportunité d'un registre distribué et cadre de MiCA et d'ISO 22739, fiabilisation d'un SI comptable, gestion des identités et des accès, plans de continuité et de reprise, démarche et outils de mesure : items 3.1 a-1, 3.2 a-2, 3.3 a-1, 3.4 a-1 et a-4, 3.5 a-3 et a-4, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 9,5 points, soit environ 73 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 58 minutes.

---

### 3.1 – La mission d'audit du SI des donateurs et des mécènes (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » ; `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » (périmètre, objectifs, étapes, livrables, échéancier). Limites : aucun constat à rédiger ; aucune fiscalité des dons ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; RGPD en principe, sans analyse juridique ; aucun test technique.

**Annexes mobilisées** : annexe 3.1 (délibération du conseil, outil des donateurs, sept constats, deux possibilités pour la mission), annexe 3.6 (RGPD, COBIT 2019, ISO/IEC 27001:2022) et annexe 1.1 (mécénat et partenariats : 25 % des produits de 34 M€ ; objectif 2 de « Lirandel 2032 » ; pôle SI de cinq personnes).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique au regard d'un référentiel, recommandations), la distinction avec l'audit légal étant valorisée sans être exigée ; objectifs de performance, de conformité et de gouvernance, chacun appuyé sur un constat de l'annexe 3.1 | 0,5 |
| a-2 | Périmètre précis (outil, flux, exports et tableurs, rapprochement avec la comptabilité limité aux montants, acteurs, période, exclusions) et référentiels utilisés comme grilles (RGPD, COBIT 2019, annexe A d'ISO/IEC 27001:2022) | 0,5 |
| a-3 | Équipe et indépendance : choix argumenté entre le cabinet et l'équipe interne, au regard des faits de l'annexe (la responsable du mécénat et la comptable sont parties aux constats, absence d'audit interne, coût de 30 k€) ; mandat du conseil, rapport présenté au conseil | 0,5 |
| a-4 | Étapes datées, tenables entre le lundi 5 mars et le jeudi 31 mai 2029 pour la séance du jeudi 14 juin 2029, et livrables (lettre de mission, programme de travail, feuilles de constats, rapport et note de synthèse au conseil, plan d'action et suivi) | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel fixé à l'avance (COBIT 2019, ISO/IEC 27001:2022, principes du RGPD, règles internes, contrat), la gouvernance, la performance, la sécurité et la conformité d'un SI ou d'une partie de celui-ci, à partir de preuves, et débouche sur des recommandations hiérarchisées (F10 § 1.1). Il ne se confond pas avec l'audit légal des comptes : la mission demandée par le conseil porte sur l'outil, les données et l'organisation qui servent la relation avec les donateurs et les mécènes, et non sur la régularité des comptes ni sur la fiscalité des dons (a-1).

**Objectifs** (a-1) :

| Axe | Question posée par la mission | Constats de l'annexe 3.1 qui la justifient |
|---|---|---|
| Performance | L'outil fournit-il des données exactes, complètes et utiles au pilotage des dons ? | écart de 60 k€ entre l'outil (1,52 M€) et la comptabilité (1,46 M€) pour 2028 ; double saisie des chèques ; dons en ligne reçus par un fichier hebdomadaire ; statistiques recomposées chaque mois dans un tableur ; aucun suivi des dons pour la direction |
| Conformité | Les données des donateurs et des mécènes sont-elles traitées selon les principes du RGPD (annexe 3.6) ? | 140 donateurs relancés malgré leur demande, notée dans un champ libre ; accès de 110 salariés à toutes les fiches, alors qu'il devait être réservé au service du mécénat ; export de 1 000 donateurs vers un ordinateur et une messagerie personnels, transmis au traiteur et à l'agence ; aucune durée de conservation, 9 000 fiches sans don depuis 2015 ; outil absent du registre des traitements |
| Gouvernance | Les responsabilités, le choix et le suivi de l'outil et de son éditeur sont-ils organisés ? | outil choisi en 2019 sans le pôle SI ; aucun responsable désigné ; contrat de l'éditeur jamais relu ; profils de droits jamais définis |

**Périmètre** (a-2) : l'outil des donateurs et des mécènes et ses 25 000 fiches ; les flux qui l'alimentent (fichier hebdomadaire des dons en ligne venant du site, saisie des chèques, case « je souhaite soutenir le Festival » cochée lors d'un achat de billet) et ceux qui en sortent (extractions pour les appels aux dons, exports vers des tableurs, transmissions à des prestataires) ; les droits d'accès ; le rapprochement des montants de l'outil avec ceux de la comptabilité, limité à l'explication de l'écart et au circuit des données ; le contrat de l'éditeur, examiné en principe (niveaux de service, sécurité, sort des données), sans analyse juridique ; les acteurs (service du mécénat, pôle SI, comptabilité, éditeur, prestataires du gala). Période examinée : 2028. **Hors périmètre** : la fiscalité des dons et du mécénat ; la régularité des comptes et l'audit légal ; la stratégie de collecte de dons ; le choix d'un nouvel outil, la mission évaluant l'existant.

**Référentiels**, utilisés comme grilles et non comme démarches de certification (a-2) : les principes du RGPD (finalités déterminées, données limitées au nécessaire, durée de conservation limitée, sécurité, registre : annexe 3.6, F15 § 2) pour la conformité ; COBIT 2019 pour la gouvernance (responsabilités, gestion des fournisseurs, gestion des données, suivi de la performance) ; l'annexe A d'ISO/IEC 27001:2022 pour le contrôle des accès et la protection des données.

**Équipe et indépendance** (a-3) : l'indépendance suppose que les auditeurs ne contrôlent ni leur propre travail ni celui d'un service dont ils dépendent, qu'ils accèdent librement aux données et aux personnes et qu'ils rendent compte au mandant. Or l'équipe interne proposée réunit Mme QUERVANDE, responsable du service audité, et Mme BELCOURNE, qui saisit les dons par chèque en comptabilité et dont les chiffres font partie de l'écart à expliquer ; le pôle SI tient le registre des traitements où l'outil manque ; le Festival n'a pas de service d'audit interne. **Recommandation** : confier la mission au **cabinet extérieur** (30 k€, de mars à mai 2029), mandaté au nom du conseil par une lettre de mission signée par le directeur général, avec un rapport présenté directement au conseil ; Mme QUERVANDE, Mme BELCOURNE et le pôle SI en sont les interlocuteurs et fournissent les données, sans être auditeurs ; le directeur (la directrice) administratif(ve) et financier(ère) coordonne la mission. Le coût reste modéré au regard des 8,5 M€ de mécénat et de partenariats que la confiance des donateurs et des mécènes conditionne (25 % des produits).

**Étapes et livrables** (a-4) :

| Étape | Période | Contenu | Livrable |
|---|---|---|---|
| Cadrage | semaine du lundi 5 mars 2029 | objectifs, périmètre, référentiels, interlocuteurs, accès aux données, calendrier | lettre de mission |
| Prise de connaissance | jusqu'à la mi-mars | entretiens (mécénat, pôle SI, comptabilité, éditeur), description des flux, des profils et des exports, lecture du contrat | description du SI des donateurs ; cartographie des risques |
| Programme et travaux | de la mi-mars à la fin d'avril | points de contrôle par axe ; sondages sur les fiches (demandes de non-sollicitation, montants, fiches anciennes) ; revue des droits ; rapprochement des dons de 2028 entre l'outil et la comptabilité ; recherche des exports | programme de travail ; dossier de preuves |
| Constats et restitution | mai 2029, jusqu'au jeudi 31 mai | constats validés contradictoirement avec les audités ; recommandations hiérarchisées | feuilles de constats (constat, cause, risque, recommandation, priorité, responsable, échéance) ; rapport ; note de synthèse |
| Présentation et suivi | jeudi 14 juin 2029, puis à six mois | présentation au conseil, décisions ; point d'avancement à la fin de 2029 | plan d'action approuvé ; audit de suivi |

**Réponses tolérées**
- Équipe interne retenue, si l'indépendance est compensée et argumentée : Mme QUERVANDE et Mme BELCOURNE interlocutrices et non auditrices, mandat du conseil, rapport adressé directement au conseil, chaque constat fondé sur une preuve ; ou solution mixte (cabinet pour la conformité et les accès, équipe interne pour le rapprochement des montants).
- Autres référentiels pertinents s'ils sont distingués (ISO/IEC 27001:2022 pour la sécurité, COBIT 2019 pour la gouvernance) ; présentation des étapes sous forme de diagramme de Gantt.
- Autre découpage du calendrier, s'il permet une présentation au conseil du jeudi 14 juin 2029.

**Erreurs fréquentes**
- *Méthodologie incomplète* : oubli du périmètre, des livrables ou de l'échéancier (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes* ou avec un contrôle fiscal des dons (`ET-34`).
- *Responsable du service audité nommé auditrice* sans discussion de l'indépendance (F10 § 0, ligne 3.2.e).
- *COBIT 2019 et ISO/IEC 27001 confondus*, ou présentés comme des logiciels (`ET-11`, `JUR-G04`).
- *Constats rédigés ou recommandations développées* à la place de la conduite de la mission (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche, livrables, indépendance | F10 § 1.1, § 1.2 et § 7 | notion de cours |
| RGPD | finalités, minimisation, conservation limitée, sécurité, registre | `rgpd` ; F15 § 2 | applicable depuis le 25/05/2018 |
| COBIT 2019 | grille de gouvernance | `cobit_2019` ; F10 § 2 | version courante |
| ISO/IEC 27001:2022 | annexe A comme grille de contrôle des accès | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Des billets émis comme jetons non fongibles (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ». Limites : aucun développement de registre ni de contrat intelligent ; aucune fiscalité ; MiCA et ISO 22739 en principe, sans analyse juridique ; aucune règle sur la revente de billets.

**Annexes mobilisées** : annexe 3.2 (revente illicite de 2028, proposition de SCELLIDA), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (120 000 billets, dont 70 % en ligne ; objectifs 1 et 4 de « Lirandel 2032 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Deux opportunités et deux risques appliqués à l'annexe 3.2, et question de la pertinence d'un registre distribué posée (un seul émetteur de confiance : une base centralisée de la billetterie pourrait suffire) | 0,5 |
| a-2 | Cadre : billets uniques et non fongibles en principe hors du champ de MiCA, ISO 22739 norme de vocabulaire non certifiable, donc deux affirmations de SCELLIDA erronées ; recommandation argumentée | 0,5 |

**Réponse attendue**

Un **jeton non fongible** est un actif numérique unique, inscrit sur un registre distribué et rattaché à l'adresse d'un portefeuille : il ne peut être échangé contre un autre jeton identique, chaque billet étant attaché à une date, un lieu et une place. Le registre distribué est partagé entre plusieurs nœuds et mis à jour par consensus ; il ne se confond pas avec une base de données partagée, qu'un administrateur unique peut modifier (F11 § 1).

**Opportunités** (a-1) :
1. **La fin des copies** : le code qui change toutes les trente secondes, lié au portefeuille, rend inopérantes les copies et les captures d'écran qui ont valu 180 refus à l'entrée et environ 250 réclamations en 2028.
2. **Une revente encadrée et une recette nouvelle** : la place de marché plafonne le prix à 110 % du prix d'origine, contre jusqu'à trois fois aujourd'hui sur des sites non autorisés, et reverse 5 % de chaque revente au Festival, qui ne perçoit rien sur les quelque 3 000 billets revendus aujourd'hui ; le Festival connaît en outre les reventes.

**Risques** (a-1) :
1. **L'exclusion d'une partie du public** : le portefeuille exige un smartphone, alors qu'environ un spectateur sur cinq n'en utilise pas et que 30 % des billets sont vendus aux guichets ou par les revendeurs ; un dispositif imposé à tous contredirait l'objectif d'élargir les publics.
2. **La dépendance et des promesses non vérifiées** : une jeune entreprise qui fait fonctionner elle-même les nœuds de la blockchain de consortium (gouvernance et pérennité incertaines, réversibilité à prévoir), environ 50 k€ de frais par an en plus de la commission de SCÉNALYS, une consommation d'énergie affirmée mais non mesurée (objectif 4), un contrôle à l'entrée dépendant d'une application et d'un réseau, et, sur la blockchain publique, des reventes visibles de tous et inscrites de façon pratiquement inaltérable, ce qui appelle la prudence au regard du RGPD.

**Pertinence** (a-1) : selon la grille d'opportunité d'un registre distribué (F11 § 2.2), celui-ci se justifie quand plusieurs acteurs qui ne se font pas confiance écrivent dans le même registre sans tiers de confiance. Ici, le Festival émet seul ses billets et dispose déjà d'un tiers de confiance, sa billetterie : un billet nominatif à code dynamique et une revente officielle plafonnée, gérés dans la base centralisée de la billetterie, procureraient l'essentiel des avantages. La blockchain de consortium proposée n'y change rien : SCELLIDA en fait fonctionner tous les nœuds, si bien qu'un seul acteur contrôle le registre, qui se rapproche d'une base de données partagée sans en avoir la simplicité (F11 § 1).

**Cadre** (a-2) :
- **MiCA** (règlement (UE) 2023/1114, applicable depuis le 30/12/2024) encadre l'offre au public de crypto-actifs, les jetons dits stables et les prestataires de services sur crypto-actifs ; les crypto-actifs **uniques et non fongibles** sont exclus de son champ (annexe 3.6). Les billets de SCELLIDA, chacun attaché à une représentation et à une place, n'en relèvent donc pas en principe : l'affirmation selon laquelle MiCA « protège les spectateurs » est inexacte, et la vigilance s'imposerait seulement si des jetons devenaient interchangeables ou étaient proposés comme placement. La revente de billets relève d'autres règles, à ne pas traiter ici.
- **ISO 22739:2024** est une norme de **vocabulaire** des chaînes de blocs et des registres distribués ; elle ne fixe pas d'exigences et ne donne lieu à aucune certification : une plateforme « certifiée conforme à ISO 22739 » n'a pas de sens. Ces deux erreurs justifient d'examiner la proposition avec prudence.

**Recommandation** (a-2) : ne pas adopter la proposition en l'état. Demander d'abord à SCÉNALYS un billet nominatif à code dynamique et une revente officielle à prix plafonné ; n'envisager les jetons non fongibles qu'en essai limité (par exemple les premières d'opéra au théâtre de plein air, les plus revendues), avec un billet sans smartphone maintenu, une mesure de la consommation d'énergie, un registre dont les nœuds seraient répartis entre les festivals du consortium, plutôt que tenus par SCELLIDA seule, et non la blockchain publique, où les reventes sont visibles de tous, des engagements de réversibilité et une décision fondée sur les résultats (copies refusées, recettes de revente, réclamations).

**Réponses tolérées**
- Autres opportunités appuyées sur l'annexe : connaissance des acheteurs successifs, souvenir numérique pour fidéliser le public.
- Autres risques appuyés sur l'annexe : fragilité du contrôle à l'entrée (application, batterie, réseau), coût pour les petites places, image auprès d'un public attaché au billet papier.
- Recommandation d'un essai plus large, si les conditions (public sans smartphone, énergie, réversibilité, coût, répartition des nœuds) sont posées.
- Rejet des jetons non fongibles, s'il est argumenté par la grille d'opportunité et accompagné d'une solution dans la billetterie actuelle (billet nominatif à code dynamique, revente officielle plafonnée).

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée*, ou registre distribué présenté comme nécessaire sans grille d'opportunité (`ET-08`).
- *Billets non fongibles présentés comme régis par MiCA* (`ET-35`). Le champ de ce règlement se limite aux crypto-actifs, aux jetons dits stables et à leurs prestataires.
- *ISO 22739 présentée comme une norme certifiable* (F11 § 6) ; *référentiels et solutions confondus* (`JUR-S06`).
- *Opportunités sans risques*, ou l'inverse (`ET-19`) ; *consommation d'énergie oubliée* (F11 § 6).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués et jetons non fongibles | principes, grille d'opportunité, limites | F11 § 1 et § 2 | notion de cours |
| MiCA | champ ; exclusion des crypto-actifs uniques et non fongibles | `mica` ; F11 § 3.1 et § 3.2 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | prudence sur l'inscription de données dans un registre inaltérable | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – La fiabilisation de la chaîne des recettes de billetterie (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (contrôles applicatifs, intégrité des interfaces, séparation des tâches, piste d'audit). Limites : aucune écriture, aucune règle comptable, aucun audit légal ; aucune règle sur le remboursement des billets ; aucune comparaison des options de billetterie.

**Annexes mobilisées** : annexe 3.3 (chaîne des recettes, constats C1 à C7), annexe 3.4 (huit comptes communs des guichets) et annexe 1.1 (billetterie : 45 % des produits de 34 M€ ; PGI ; objectif 3 de « Lirandel 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Fiabilisation d'un SI comptable définie (exhaustivité, exactitude, autorisation, bonne période, traçabilité de l'information produite) et appliquée à la chaîne des recettes (15,3 M€, quatre sources, PGI) | 0,5 |
| a-2 | Contrôles applicatifs : invitations et exonérations encadrées (motif obligatoire, validation, droits) et remboursements traités dans la billetterie avec contrôle d'unicité, rattachés à C1 et C2 | 0,5 |
| a-3 | Interface billetterie – PGI fiabilisée (fin du retraitement manuel, table de correspondance, totaux de contrôle, rejets journalisés et corrigés à la source), rattachée à C4 | 0,5 |
| a-4 | Séparation des tâches (paramétrage, vente, annulation et remboursement, clôture des caisses ; calcul et exécution des remboursements ; administrateurs), rattachée à C5 et C2 | 0,5 |
| a-5 | Piste d'audit (annulations conservées avec auteur, date et motif ; avoirs suivis dans la billetterie de l'émission à l'utilisation ; lots d'import référencés), rattachée à C6 et C3 | 0,5 |
| a-6 | Rapprochement mensuel entre billetterie, prestataire de paiement, banque, relevés des revendeurs et PGI, avec un écart expliqué par nature et un écart résiduel suivi ; application à l'écart de 120 k€ de 2028 (C7) | 0,5 |
| a-7 | Ordre de mise en œuvre argumenté (rapidité, risque, festival de juillet 2029), responsables et indicateur de suivi | 0,5 |

**Réponse attendue**

La **fiabilisation d'un système d'information comptable** est l'ensemble des mesures d'organisation et de contrôle (contrôles généraux et contrôles applicatifs, séparation des tâches, interfaces maîtrisées, piste d'audit) qui garantissent que l'information transmise à la comptabilité est **exhaustive**, **exacte**, **autorisée**, rattachée à la **bonne période** et **traçable** de l'opération d'origine jusqu'au PGI, et inversement (F10 § 2 et § 3). Au Festival, la chaîne des recettes de billetterie (15,3 M€ en 2028, 45 % des produits) part de quatre sources (site, guichets, trois revendeurs, prestataire de paiement) et aboutit au PGI par un fichier retraité à la main : elle produit un écart de 120 k€ que personne n'explique (a-1).

**Quatre mesures de fiabilisation** :

| Mesure | Contenu | Constat |
|---|---|---|
| 1. Contrôles applicatifs (a-2) | dans la billetterie : motif obligatoire choisi dans une liste fermée pour toute invitation ou exonération (mécène, presse, artiste, élu…), validation par la responsable de la billetterie au-delà d'un nombre fixé par représentation, droit de créer une invitation réservé à quelques comptes nominatifs ; annulation d'une représentation traitée dans la billetterie, qui calcule le remboursement selon la règle décidée et refuse un second remboursement du même billet | C1 : 6 000 invitations contre 4 000 en 2026, dont 900 sans motif, créées par tous les comptes ; C2 : remboursements calculés dans un tableur, 40 spectateurs remboursés deux fois |
| 2. Interface entre la billetterie et le PGI (a-3) | remplacer le retraitement manuel par une interface automatisée ou un fichier normalisé, importé sans modification : table de correspondance des tarifs et des canaux tenue dans la billetterie, ventes des revendeurs déjà enregistrées dans leurs contingents, totaux de contrôle (nombre de billets, montant total par canal et par mode de paiement) comparés automatiquement avant et après l'import, rejets journalisés et corrigés dans la billetterie, à la source ; transmission hebdomadaire plutôt que mensuelle | C4 : deux jours de retraitement par mois, aucun total de contrôle, rejets corrigés dans le tableur sans trace |
| 3. Séparation des tâches (a-4) | séparer le paramétrage des tarifs (confié à une personne qui ne vend pas, avec le pôle SI), la vente, l'annulation et le remboursement (validés par une seconde personne), la clôture des caisses (contrôlée par un responsable qui ne l'a pas tenue, avec comptage contradictoire) ; la personne qui calcule les remboursements ne les exécute pas dans l'outil du prestataire de paiement ; droits d'administrateur réservés à un compte nominatif utilisé pour la seule administration ; dans une petite équipe, contrôle a posteriori des annulations et des invitations par la comptable | C5 : la responsable et ses deux adjoints cumulent paramétrage, vente, annulation, remboursement et clôture ; C2 : calcul et exécution des remboursements par la même agente |
| 4. Piste d'audit (a-5) | une annulation n'efface plus la vente : elle crée une opération liée à la vente d'origine, avec son auteur, sa date et son motif ; les avoirs sont émis et suivis dans la billetterie, numérotés, de leur émission à leur utilisation ; chaque import dans le PGI porte une référence de lot qui permet de remonter aux ventes, et inversement ; ces journaux sont conservés | C6 : une annulation efface la vente sans auteur ni motif ; C3 : avoirs suivis dans un tableur, 18 k€ d'avoirs utilisés introuvables |

**Expliquer l'écart chaque mois** (a-6) : un **rapprochement mensuel** confronte, par canal et par mode de paiement, les ventes nettes de la billetterie (ventes moins annulations et remboursements), les versements du prestataire de paiement (décalés de deux jours et nets de ses frais), les remises en banque des guichets, les relevés des revendeurs et les montants importés dans le PGI. Chaque écart est classé par nature (décalage de période, en fin de mois notamment ; frais du prestataire ; doubles remboursements ; avoirs ; lignes rejetées ou modifiées à l'import), puis corrigé à la source ; l'écart résiduel est suivi et doit tendre vers zéro. Pour 2028, la même démarche permettrait de chercher l'origine des 120 k€ (environ 0,8 % des recettes) parmi les pistes que révèlent les constats : 18 k€ d'avoirs introuvables, les doubles remboursements, les ventes de fin décembre versées en janvier, les lignes rejetées et corrigées à la main. La comptable en est responsable, avec la responsable de la billetterie ; le directeur (la directrice) administratif(ve) et financier(ère) le valide.

**Ordre de mise en œuvre** (a-7) :
1. **En mars 2029**, une fois passé le pic des ventes ouvertes à la mi-janvier : la séparation des tâches et la limitation des droits, la fin des comptes communs des guichets (annexe 3.4) et le motif obligatoire des invitations : ces mesures portent sur des droits et des règles, coûtent peu et réduisent aussitôt le risque de fraude et d'erreur.
2. **D'ici avril** : le rapprochement mensuel, pour expliquer l'écart de 2028 et suivre celui de 2029.
3. **Avant le festival de juillet 2029** : la piste d'audit des annulations et des avoirs et le traitement des annulations de représentation dans la billetterie, à demander à SCÉNALYS, pour qu'un orage de l'été 2029 ne soit plus géré dans un tableur ; puis l'interface avec le PGI, plus longue à construire.
Indicateur de suivi : écart non expliqué entre la billetterie et le PGI à la fin de chaque mois (cible : nul, ou au plus 0,1 % des recettes du mois), présenté au directeur général.

**Réponses tolérées**
- Autre rattachement d'un même constat à une autre mesure (par exemple C2 rattaché à la piste d'audit ou à la séparation des tâches), si la mesure le traite.
- Invitations encadrées par un nombre maximal par représentation et par motif plutôt que par une validation.
- Ordre différent, s'il est argumenté par le risque, la rapidité et l'échéance du festival.
- Mention d'un contrôle détectif complémentaire (revue mensuelle des invitations, des annulations et des remboursements par la comptable).

**Erreurs fréquentes**
- *Réponse sur la régularité des comptes ou les écritures* au lieu de la fiabilité du SI : hors programme (F10 § 7, `JUR-T07`).
- *Mesures génériques*, non rattachées à un constat de l'annexe (`JUR-T01`).
- *Séparation des tâches réduite à un changement de mot de passe*, ou comptes communs conservés (`JUR-S05`).
- *Rapprochement confondu avec une comparaison au budget* : il s'agit de vérifier la concordance entre les sources, sans comparaison à une prévision (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiabilisation des SI comptables | contrôles généraux et applicatifs, interfaces, séparation des tâches, piste d'audit | F10 § 2, § 3.1 et § 3.2 | notion de cours |

---

### 3.4 – Les identités, les accès et la continuité de l'exploitation (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucun test technique de sécurité, aucun paramétrage d'équipement, aucun produit du marché, aucune démarche de certification ; le contrat avec l'ESN n'est pas à traiter.

**Annexes mobilisées** : annexe 3.4 (inventaire des comptes, arrivées et départs, bénévoles, prestataire de captation, deux incidents), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019) et annexe 1.1 (110 salariés permanents, environ 1 100 contrats courts, 350 bénévoles, ouverture des ventes à la mi-janvier, théâtre de plein air de 2 000 places).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie (cycle de vie des identités et des droits, moindre privilège, identification, authentification et autorisation distinguées, imputabilité, revues) et appliquée aux populations du Festival | 0,5 |
| a-2 | Saisonniers et contrats courts : comptes nominatifs créés à partir du contrat, avec rôle type et date de fin ; fin des huit comptes communs des guichets ; désactivation des 260 comptes de 2027 et des 150 boîtes de messagerie ; revues après le festival et avant l'ouverture des ventes | 0,5 |
| a-3 | Bénévoles (identifiant personnel limité au contrôle des billets, créé en juin et expirant à la fin du festival, fin de l'usage du compte de Mme FRÉMONDAL) et prestataire de captation (comptes nominatifs, droits limités, accès ouvert à la demande, authentification à plusieurs facteurs, traces) | 0,5 |
| a-4 | Plan de continuité et plan de reprise distingués ; durée maximale d'interruption admissible et perte de données maximale admissible définies ; analyse des impacts identifiant les deux situations critiques | 0,5 |
| a-5 | Ouverture des ventes : durée maximale d'interruption, perte de données admissible et solution de repli justifiées par l'incident du 18 janvier 2028 | 0,5 |
| a-6 | Soir d'une représentation : durée maximale d'interruption, perte de données admissible et solution de repli justifiées par l'incident du 15 juillet 2028 ; exercices et retour d'expérience | 0,5 |

**Réponse attendue**

La **gestion des identités et des accès** organise le cycle de vie des identités numériques et de leurs droits (arrivée, mobilité, départ) pour que chaque personne n'accède qu'à ce dont sa fonction a besoin (**moindre privilège**), pendant la seule durée de cette fonction, et que chaque action lui soit **imputable**. Elle distingue l'**identification** (déclarer qui l'on est), l'**authentification** (le prouver) et l'**autorisation** (les droits accordés) ; elle s'appuie sur une source fiable des personnes, des rôles types, des circuits de demande et de validation et des revues périodiques (F12 § 3 ; F10 § 3.1). Au Festival, elle doit couvrir des populations très mobiles : 110 permanents, environ 1 100 artistes, techniciens et saisonniers par an, 30 agents saisonniers des guichets, 350 bénévoles renouvelés à 60 % chaque été et des prestataires comme la société de captation (a-1).

**Règles pour les saisonniers et les contrats courts** (a-2) :
- la source des identités est le contrat signé par l'administration de production : aucun compte n'est plus créé sur un simple courriel ; chaque compte est **nominatif**, reçoit les droits d'un **rôle type** (artiste ou technicien : consultation de son planning ; agent de guichet : vente, sans invitation, annulation ni remboursement) et porte une **date de fin** égale à celle du contrat ;
- les huit comptes communs « GUICHET-1 » à « GUICHET-8 » sont remplacés par des comptes nominatifs pour les 30 agents saisonniers, ce qui rend les ventes, les invitations et les clôtures de caisse imputables (lien avec la question 3.3) ;
- les 260 comptes d'artistes et de techniciens de 2027 et les 150 boîtes de messagerie des saisonniers de 2028 encore actives sont désactivés tout de suite ;
- une **revue des comptes et des droits** est faite par le responsable de chaque application deux fois par an : après le festival, à la fin d'août, et avant l'ouverture des ventes, en novembre.

**Règles pour les bénévoles et les prestataires** (a-3) :
- **bénévoles** : un identifiant personnel (code ou carte) pour chaque bénévole du contrôle, limité à la lecture des billets, sans accès aux données des acheteurs ; les comptes sont créés en juin par Mme FRÉMONDAL à partir de la liste des bénévoles retenus et expirent automatiquement à la fin du festival ; l'usage de son compte de salariée cesse et son mot de passe, écrit sur la mallette des lecteurs, est changé ;
- **prestataire de captation** : un compte nominatif par technicien, limité au dépôt et à la gestion des captations, sans droit d'administration de la plateforme ni accès aux données des abonnés ; un accès ouvert à la demande, pour la durée des tournages, et non plus permanent ; une authentification à plusieurs facteurs, comme pour tout accès à distance ; des traces de connexion conservées ; ces règles sont inscrites dans le contrat ; le compte d'administrateur partagé depuis 2024 est supprimé. ISO/IEC 27001:2022 (annexe 3.6) en fournit les mesures de référence (contrôle des accès, gestion des identités), sans démarche de certification.

**Continuité et reprise** (a-4) : le **plan de continuité d'activité** organise le maintien des activités critiques pendant la crise, éventuellement en **mode dégradé** ; le **plan de reprise d'activité** organise le rétablissement du SI et le **retour à la normale** après l'incident (F12 § 4). Deux notions fixent les objectifs : la **durée maximale d'interruption admissible** (en anglais RTO), au-delà de laquelle l'interruption n'est plus acceptable, et la **perte de données maximale admissible** (RPO), soit la quantité de données que l'on accepte de perdre, mesurée par l'âge des dernières données récupérables. Une analyse des impacts sur l'activité fait apparaître deux moments critiques, que les incidents de 2028 ont révélés faute de tout plan : l'ouverture des ventes et le soir d'une représentation. ISO 22301:2019 (annexe 3.6) en donne le cadre : analyse des impacts, stratégies, plans, exercices et amélioration.

| | Ouverture des ventes (a-5) | Soir d'une représentation (a-6) |
|---|---|---|
| Enjeu | le premier jour représente habituellement 15 % des ventes du festival ; 25 000 connexions en quelques minutes ; image du Festival | 2 000 spectateurs à faire entrer au théâtre de plein air avant le lever de rideau ; sécurité de l'entrée et lutte contre les billets copiés |
| Durée maximale d'interruption admissible | de l'ordre de trente minutes pour la vente en ligne, au lieu de trois heures en 2028 ; les guichets doivent pouvoir vendre ou réserver même si la vente en ligne est saturée | de l'ordre de quinze minutes : l'entrée ne doit pas retarder la représentation (40 minutes de retard en 2028) |
| Perte de données maximale admissible | nulle pour les commandes payées : aucun paiement sans billet (300 commandes reconstituées à la main en deux semaines en 2028) | quelques minutes : la liste de secours doit comprendre les billets vendus jusqu'à l'ouverture des portes, et non ceux de la veille (150 billets manquants en 2028) |
| Solution de repli et prévention | annoncer à SCÉNALYS la date, l'heure et le volume attendu, pour qu'elle dimensionne son service ; ouvrir les ventes par vagues (donateurs et abonnés, puis grand public) et étaler l'envoi des courriels ; file d'attente en ligne avec un message d'attente plutôt qu'une page d'erreur ; consignes d'information du public par le site et le standard ; mode dégradé des guichets (prise de réservations) | lecteurs capables de contrôler hors ligne, à partir de la liste des billets valides chargée avant l'ouverture des portes et mise à jour régulièrement ; connexion de secours indépendante du réseau sans fil du lieu ; liste de secours éditée à l'ouverture des portes sur un ordinateur portable ou sur papier ; procédure écrite et bénévoles formés |
| Reprise | rapprochement automatique des paiements du prestataire avec les commandes de la billetterie pour émettre les billets manquants le jour même ; retour d'expérience avec SCÉNALYS | synchronisation des contrôles faits hors ligne après la représentation pour repérer les billets présentés deux fois ; réparation du réseau ; retour d'expérience |

Les deux dispositifs sont écrits, confiés à des responsables (la responsable de la billetterie pour les ventes, le directeur technique et la chargée des bénévoles pour l'entrée, le responsable des SI pour les moyens techniques), exercés avant chaque échéance (en décembre pour l'ouverture des ventes, en juin pour le festival) et revus après chaque incident ; un plan qui n'a jamais été exercé ne protège pas (a-6).

**Réponses tolérées**
- Autres valeurs de durée maximale d'interruption et de perte de données admissible, si elles sont justifiées par les enjeux de l'annexe 3.4.
- Revue des habilitations annuelle, si une revue après le festival est prévue pour les saisonniers.
- Identification des bénévoles par le seul code du lecteur qu'on leur remet, si elle est nominative et limitée dans le temps.
- Mention de l'authentification à plusieurs facteurs pour les comptes de la billetterie ayant des droits d'administration.

**Erreurs fréquentes**
- *Plan de continuité et plan de reprise confondus* ; durée maximale d'interruption et perte de données admissible inversées ou omises (`ET-02`, `ET-03`, `JUR-S02`).
- *Identification, authentification et autorisation confondues* ; comptes communs conservés avec un mot de passe changé (`ET-28`, `JUR-S05`).
- *Réponse technique* (paramétrage du réseau sans fil, des lecteurs ou des serveurs) ou essais de résistance proposés : hors programme (`JUR-T12`).
- *Bénévoles ou prestataire oubliés*, alors que l'annexe 3.4 les cite (`JUR-T08`) ; *renégociation du contrat de l'ESN développée* : hors du dossier (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, moindre privilège, revues, authentification à plusieurs facteurs | F12 § 3 ; F10 § 3.1 | notion de cours |
| Plans de continuité et de reprise | mode dégradé, retour à la normale, durée maximale d'interruption et perte de données admissibles | F12 § 4 | notion de cours |
| ISO/IEC 27001:2022 | mesures de contrôle des accès | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.5 – La mesure de l'impact environnemental du système d'information (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'émissions ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; analyse du cycle de vie en principe ; hébergement et souveraineté des captations non traités.

**Annexes mobilisées** : annexe 3.5 (premier bilan, éléments non pris en compte, questions des administrateurs), annexe 3.6 (GHG Protocol, méthode Bilan Carbone, RGESN, EcoIndex) et annexe 1.1 (vingt spectacles filmés, plateforme vidéo, 70 % de billets en ligne, objectif 4 de « Lirandel 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Deux limites appuyées sur l'annexe 3.5 : périmètre réduit à la salle des serveurs ; usage seul, sans fabrication ni fin de vie | 0,5 |
| a-2 | Troisième limite (un seul critère, un ratio sans référence ni trajectoire, une conclusion « sobre » non fondée) et réponse argumentée aux deux premières questions des administrateurs | 0,5 |
| a-3 | Démarche : objectif et pilotage, périmètre par scopes, cycle de vie et plusieurs critères, données à collecter, incertitudes ; réponse argumentée sur les écrans des spectateurs | 0,5 |
| a-4 | Deux outils de mesure présentés et appliqués (méthode Bilan Carbone ou GHG Protocol ; EcoIndex), avec leurs limites | 0,5 |
| a-5 | Premier indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |
| a-6 | Deuxième indicateur complet, sur un autre levier | 0,5 |
| a-7 | Troisième indicateur complet, sur un autre levier, et présentation au conseil avec le tableau de bord de « Lirandel 2032 » | 0,5 |

**Réponse attendue**

**Trois limites du premier bilan** :
1. **Un périmètre réduit à la salle des serveurs** (a-1) : le bilan ignore l'essentiel du numérique du Festival, qui tient à la vidéo et aux équipements : vingt captations par an à huit caméras (80 To par an), la diffusion en direct et en différé à 9 000 abonnés, 550 To d'archives conservés sans tri, 40 écrans allumés jour et nuit pendant cinq semaines, 130 postes, 110 smartphones, 60 lecteurs, le site et sa boutique, les services en ligne (billetterie, plateforme vidéo, messagerie) et les réseaux.
2. **L'usage seul, sans fabrication ni fin de vie** (a-1) : seule l'électricité consommée est comptée, alors que la fabrication des équipements pèse le plus souvent davantage que leur usage pour les terminaux (F14 § 1) ; or les postes sont remplacés tous les trois ans, quel que soit leur état, et 90 postes retirés attendent dans la réserve, sans devenir connu.
3. **Une conclusion non fondée** (a-2) : un seul critère, l'énergie, sans émissions de gaz à effet de serre, ni ressources, ni déchets ; un ratio dont le dénominateur (la consommation de l'auditorium) ne dit rien de la sobriété du numérique ; aucune référence, aucune cible, aucune trajectoire. On ne peut donc pas répondre au conseil que le numérique « pèse si peu » ; on ne peut pas davantage comparer aujourd'hui les captations et les directs aux billets papier supprimés : la mesure le permettra, en sachant que la vidéo mobilise stockage, réseaux et écrans et que de nombreux billets dématérialisés sont encore imprimés par les spectateurs (a-2).

**La démarche de mesure** (a-3) :

| Étape | Contenu appliqué au cas |
|---|---|
| Objectif et pilotage | établir une mesure de référence de 2028, refaite chaque année, pour fixer une trajectoire dans l'objectif 4 de « Lirandel 2032 » ; pilotage par M. TERNAVAUX, sous la responsabilité du directeur (de la directrice) administratif(ve) et financier(ère), présentation au conseil |
| Périmètre | les équipements et services que le Festival possède ou achète pour son numérique, répartis selon les scopes du GHG Protocol ou de la méthode Bilan Carbone : électricité consommée par la salle des serveurs, les postes et les écrans (scope 2) ; fabrication des équipements achetés, services en ligne achetés (plateforme vidéo, stockage des archives, billetterie, messagerie), prestations de captation et fin de vie des équipements (scope 3) ; fluides de la climatisation de la salle (scope 1) |
| Cycle de vie | raisonner sur tout le cycle de vie, selon les principes de l'analyse du cycle de vie : fabrication, transport, usage, fin de vie ; suivre le climat et, autant que possible, les ressources et les déchets |
| Données à collecter | inventaire du parc (type, nombre, date d'achat, durée d'usage, devenir) ; consommation de la salle (sous-compteur) et estimation de celle des postes, des écrans (heures d'allumage) et des lecteurs ; volumes stockés et copies ; heures diffusées et nombre de spectateurs des directs ; données environnementales demandées aux fournisseurs (plateforme vidéo, hébergeur des archives, SCÉNALYS, ESN, société de captation) ; facteurs d'émission tirés d'une base reconnue |
| Incertitudes | hypothèses et estimations écrites, pour que la mesure soit refaite à l'identique chaque année et que les évolutions soient comparables |

**Les écrans des spectateurs** (a-3) : leur usage pour regarder les directs relève des autres émissions indirectes liées à l'utilisation des produits vendus (scope 3, annexe 3.6). Il est raisonnable de l'**estimer à part**, à partir des heures de visionnage et d'hypothèses écrites, sans l'ajouter à l'empreinte directe du Festival : le Festival ne maîtrise pas ces écrans, mais ses choix (qualité de diffusion par défaut, passage à l'ultra haute définition) en modifient l'empreinte, ce qui intéresse le conseil.

**Deux outils de mesure** (a-4) :
- **la méthode Bilan Carbone ou le GHG Protocol** : comptabilité des émissions de gaz à effet de serre par scope, chaque donnée d'activité (kWh, nombre d'équipements, téraoctets stockés, heures diffusées) étant multipliée par un facteur d'émission ; outil de référence pour l'empreinte annuelle, dont la qualité dépend des données des fournisseurs ;
- **EcoIndex** : note de A à G d'une page web, fondée sur sa complexité, le poids des données transférées et le nombre de requêtes ; elle s'applique à la page d'accueil du site (9 Mo, vidéo lancée dès l'ouverture) et aux pages de la boutique et de la billetterie ; c'est un indicateur relatif, qui n'est pas une analyse du cycle de vie. Le RGESN fournit ensuite les critères d'écoconception pour améliorer ces pages et la future application.

**Trois indicateurs** (a-5 à a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du numérique du Festival (a-5) | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements achetés dans l'année, de l'électricité consommée par la salle des serveurs, les postes et les écrans, et des services en ligne et prestations de captation achetés, chaque donnée d'activité étant multipliée par son facteur d'émission | inventaire du parc et factures d'achat, sous-compteur de la salle, heures d'allumage des écrans, données des fournisseurs (plateforme vidéo, hébergeur, SCÉNALYS, ESN, société de captation), facteurs d'émission de la méthode retenue | annuelle | mesure de référence 2028 présentée au conseil en 2029, puis baisse d'au moins 20 % en 2032 | environnement |
| Durée d'usage moyenne des postes de travail retirés (a-6) | somme des durées d'usage des postes retirés dans l'année / nombre de postes retirés dans l'année | inventaire du parc (dates de mise en service et de retrait) | annuelle | au moins cinq ans dès 2030, au lieu de trois, et réemploi ou reconditionnement des 90 postes en réserve en 2029 | environnement |
| Score EcoIndex moyen des pages les plus consultées du site (a-7) | moyenne des scores EcoIndex (sur 100) des dix pages les plus consultées (accueil, programme, billetterie, boutique) | mesure EcoIndex et statistiques de fréquentation du site | trimestrielle | au moins C pour chaque page à la fin de 2029, page d'accueil sans vidéo lancée automatiquement | environnement |

Passer de trois à cinq ans de durée d'usage pour 130 postes réduirait d'environ 40 % les postes achetés chaque année (de l'ordre de 26 au lieu de 43), donc les émissions de fabrication. Les trois indicateurs rejoignent le tableau de bord de « Lirandel 2032 », sur l'axe environnemental, et sont présentés chaque année au conseil avec leur mesure de référence (a-7).

**Réponses tolérées**
- Autres outils : sous-compteurs ou mesures de consommation des équipements, analyse du cycle de vie en principe, efficacité énergétique du centre de données de l'hébergeur, si leur portée est expliquée.
- Autres indicateurs complets et appliqués au cas : volume de captations conservé (en téraoctets, copies comprises) avec une règle de tri ; part des équipements retirés réemployés ou reconditionnés ; consommation électrique des écrans pendant le festival ; part des billets présentés sur un écran plutôt qu'imprimés.
- Écrans des spectateurs exclus du périmètre, si l'exclusion est justifiée et signalée au conseil ; ou inclus dans le scope 3, s'ils sont présentés séparément.
- Cible de baisse différente, si elle est datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Empreinte du SI limitée à l'électricité*, oubli de la fabrication et de la fin de vie (`ET-38`).
- *Indicateurs génériques ou incomplets*, sans source, fréquence ou cible (`ET-18`, `JUR-A02`).
- *Chiffre d'étude nationale cité de mémoire* ou facteur d'émission inventé présenté comme réel (F14 § 8) ; *calcul d'émissions tenté*.
- *Assujettissement à un cadre de reporting de durabilité recherché*, hors sujet (`JUR-T07`) ; *hébergement ou souveraineté des captations traités* à la place de la mesure.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| GHG Protocol | scopes 1, 2 et 3, dont l'utilisation des produits vendus | `ghg_protocol` ; F14 § 4 | en vigueur |
| Méthode Bilan Carbone | comptabilité des émissions, facteurs d'émission | `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | en vigueur |
| RGESN, version 2024 | critères d'écoconception des services numériques | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
| Empreinte du numérique et cycle de vie | fabrication, usage, fin de vie ; durée de vie des équipements | F14 § 1 et § 4 | notion de cours |
