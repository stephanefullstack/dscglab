# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 120 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, audit du SI, démarche et livrables ; § 2, contrôles généraux et contrôles applicatifs ; § 3.1 et § 3.2, séparation des tâches et piste d'audit), F11 blockchain et cryptoactifs (§ 1, registre distribué, blocs, empreintes, consensus, typologie ; § 2.1 et § 2.3, traçabilité, oracle, gouvernance, RGPD ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 1, critères de sécurité, politique de sécurité et acteurs ; § 2, ISO/IEC 27001:2022 ; § 3, accès et moindre privilège ; § 4, continuité, PCA et PRA, ISO 22301 ; § 5, gestion d'incident, cellule de crise, attaque par la chaîne d'approvisionnement), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2, usages de détection ; § 3, risques ; § 4, gouvernance et maîtrise de l'IA ; § 5.1 et § 5.2, pratiques interdites et calendrier de l'AI Act), F14 numérique responsable (§ 1, empreinte et fabrication des terminaux, effet rebond ; § 2, RGESN ; § 3, Green IT, sobriété et actions ; § 5, cloud, centres de données et achats responsables), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 4, protection des données dès la conception ; § 5, prestataires qui traitent des données pour le compte de l'entreprise), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1 point, environ 4 minutes et demie), quelques lignes par item suffisent.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La méthodologie de l'audit de la chaîne pesée – facturation | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2,5 |
| 3.2 Le registre distribué des matières recyclées | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) | 1 |
| 3.3 L'IA pour détecter et prévenir les risques, et son encadrement | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ; `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3,5 |
| 3.4 Une politique de sécurité qui intègre les systèmes critiques | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3,5 |
| 3.5 Une gouvernance du SI orientée RSE et une stratégie de numérique responsable | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (audit du SI, registre distribué et base partagée, nature des outils d'IA, exigences de principe du RGPD, de l'AI Act et d'ISO/IEC 27001:2022, politique de sécurité du SI, gouvernance orientée RSE) environ 3 points (la moitié des items 3.1-1, 3.2-1, 3.3 a-1, 3.3 b-1, 3.3 b-2, 3.4 a-1 et 3.5 a-1) ; analyse des annexes et recommandations environ 11 points, soit environ 79 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La méthodologie de l'audit de la chaîne pesée – facturation (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » (méthodologie complète : périmètre, objectifs, étapes, livrables, échéancier ; cartographie du processus audité ; risques par étape ; contrôles clés et manière de les tester). Limites : ni diagnostic rédigé, ni critères d'évaluation, ni facteurs de succès ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; aucun test technique de sécurité ; aucune méthode d'échantillonnage statistique.

**Annexes mobilisées** : annexe 3.1 (chaîne pesée – facturation, constats du service de facturation, note de Mme ESTARDIN) et annexe 1.1 (logiciel métier développé en 2009, ponts-bascules connectés des six centres, nombreux tableurs, comité de suivi trimestriel, chiffre d'affaires de 240 M€).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Audit du SI défini (examen indépendant et méthodique du SI au regard d'un référentiel, qui apprécie la maîtrise des risques et débouche sur des recommandations) ; périmètre (six centres et leurs ponts-bascules, logiciel métier pour les contrats, les pesées, la facturation et les avoirs, bons papier, tableur de répartition, agences) et objectifs (exactitude et intégrité des poids et des prix facturés, traçabilité des corrections, causes des réclamations et des avoirs) appliqués au cas | 0,5 |
| 2 | Cartographie du processus en étapes ordonnées, du prix du contrat et de la pesée à l'avoir, avec pour chaque étape l'acteur, l'outil et la donnée, et les ruptures (bon papier, export, tableur, ressaisie) | 0,5 |
| 3 | Risques évalués étape par étape (événement redouté, appréciation de sa probabilité et de sa gravité justifiée par un chiffre ou un fait de l'annexe) et étapes prioritaires pour le programme de travail (corrections de pesée, prix modifiés, répartition) | 0,5 |
| 4 | Trois contrôles clés à tester, chacun relié à un risque, avec la façon de le tester (conception, puis efficacité sur un échantillon de 2027 : extraction, rapprochement, réexécution, observation) | 0,5 |
| 5 | Étapes (cadrage, prise de connaissance, analyse des risques et programme de travail, tests, restitution contradictoire, suivi), livrables (lettre de mission, cartographie, programme de travail, feuilles de constats, rapport, note de synthèse, plan d'action) et calendrier tenant compte du ralentissement d'août et du comité de suivi du 28 septembre 2028 | 0,5 |

Un risque sans justification tirée de l'annexe ou un contrôle sans manière de le tester vaut au plus la moitié de sa part d'item.

**Réponse attendue**

*Audit du SI, périmètre et objectifs* (item 1). Un **audit du système d'information** est un examen **indépendant et méthodique** qui apprécie, au regard d'un **référentiel** (règles internes, contrats, bonnes pratiques de contrôle interne du SI, COBIT 2019 en appui), la manière dont le SI maîtrise ses risques (exactitude, intégrité, disponibilité, traçabilité, conformité) et qui débouche sur des **recommandations** (F10 § 1.1). Ici, c'est un **audit externe contractuel** (F10 § 1.1) : la présidente le confie à votre cabinet à la demande de la directrice financière, et la lettre de mission en fixe le périmètre et les livrables. Il est distinct de l'audit légal des comptes.
- **Objectifs** : établir si les **poids** et les **prix** facturés sont exacts et justifiés ; vérifier l'**intégrité** des pesées, du pont-bascule à la facture, et la **traçabilité** de toute correction ; expliquer le triplement des réclamations (300 en 2025, 900 en 2027) et des avoirs (0,8 M€ à 2,4 M€, environ 1 % du chiffre d'affaires) ; distinguer erreurs, manipulations possibles et défauts de la répartition ; recommander les contrôles à mettre en place.
- **Périmètre** : les six centres de tri et leurs ponts-bascules connectés, les pesées sur bons papier, le logiciel métier (contrats et prix, pesées et corrections, facturation, avoirs), les exports et le tableur de répartition du service de facturation, les agences qui saisissent les contrats, les prix et les avoirs ; les droits d'accès et la gestion des changements du logiciel métier pour ces fonctions. **Exclus** : les comptes, la qualité du référentiel des conteneurs et les autres processus ; période examinée : 2027 et début 2028.

*Cartographie du processus* (item 2).

| Étape | Acteur | Outil | Donnée produite | Rupture ou faiblesse |
|---|---|---|---|---|
| 1. Prix à la tonne du contrat | commercial, puis assistante d'agence | outil de gestion de la relation client, puis logiciel métier | prix par matière | ressaisie ; prix modifiable par l'agence sans validation |
| 2. Pesée à l'entrée (et à la sortie, pour la tare) | agent d'accueil | pont-bascule connecté → logiciel métier | pesée (camion, date, heure, poids) | pesée rattachée au camion, non au client |
| 2 bis. Pesée en cas de panne | agent d'accueil, puis assistante d'agence | bon papier, puis saisie | pesée saisie à la main | environ 4 500 pesées en 2027 ; bons non conservés |
| 3. Correction d'une pesée | toute personne des agences et des centres | logiciel métier | poids corrigé | environ 6 000 corrections ; dernière valeur seule, sans auteur ni motif |
| 4. Répartition du poids entre les clients | service de facturation (quatre personnes, dix jours par mois) | exports du logiciel métier → tableur | poids par client | formules recopiées, non documentées ; passages manquants répartis « à l'estime » |
| 5. Facturation mensuelle | service de facturation | logiciel métier | facture au poids | dépend des étapes 1 à 4 |
| 6. Réclamation et avoir | assistante d'agence, responsable d'agence | logiciel métier | avoir | aucun rapprochement avec les pesées corrigées et les prix modifiés |

*Évaluation des risques* (item 3).

| Étape | Risque (événement redouté) | Probabilité | Gravité | Priorité |
|---|---|---|---|---|
| 1 | prix modifié par erreur ou par complaisance, facturé sans être conforme au contrat | forte : 1 200 modifications en 2027, sans validation ni revue | forte : touche toutes les factures du client jusqu'à détection | 1 |
| 2 | pesée fausse ou non transmise (pont-bascule déréglé, transmission interrompue) | faible à moyenne : pesée automatique, mais 45 jours de panne en 2027 | forte : toute la facturation au poids en dépend | 2 |
| 2 bis | pesée perdue, mal saisie ou inventée pendant une panne | moyenne : 45 jours de panne, 4 500 pesées, bons détruits | moyenne : 3 % des pesées environ, mais aucune preuve | 2 |
| 3 | poids modifié sans justification, erreur ou fraude indétectable | forte : 6 000 corrections, accès ouvert à tous, aucune trace | forte : intégrité de la donnée facturée, contestations impossibles à trancher | 1 |
| 4 | répartition fausse entre les clients (formule erronée, passage manquant) | forte : tableur recopié chaque mois, répartition « à l'estime » | forte : chaque client facturé au poids d'un autre ; source probable des réclamations | 1 |
| 5 | facture calculée sur un prix ou un poids erroné issu des étapes 1 à 4 | forte : l'annexe ne décrit aucun contrôle de cohérence avant l'envoi (poids facturé égal au poids pesé) | forte : 900 réclamations en 2027 | 2 |
| 6 | avoir injustifié, ou cause réelle de l'erreur jamais corrigée | moyenne : avoirs validés par l'agence, sans analyse | moyenne : 2,4 M€ en 2027, en hausse | 2 |

Les étapes 1, 3 et 4 concentrent le programme de travail : elles sont à la fois les plus ouvertes (droits larges, absence de trace, tableur) et les plus susceptibles d'expliquer le triplement des réclamations.

*Trois contrôles clés à tester* (item 4).
- **C1 – Les corrections de pesée sont autorisées, motivées et tracées** (risque de l'étape 3). Conception : vérifier dans le logiciel métier qui détient le droit de corriger, si l'ancienne valeur, l'auteur et le motif sont conservés, si une correction au-delà d'un seuil exige une validation. Efficacité : extraire les pesées corrigées de 2027 et, sur un échantillon, rapprocher le poids facturé du poids transmis par le pont-bascule (si le pont-bascule ou son fabricant en garde un journal) et de la justification disponible ; l'absence de trace est en elle-même un constat.
- **C2 – Toute modification de prix est validée par une autre personne que celle qui la saisit et revue périodiquement** (risque de l'étape 1, séparation des tâches : F10 § 3.1). Conception : matrice des droits du logiciel métier, procédure de validation. Efficacité : extraire les 1 200 modifications de 2027 et, sur un échantillon, comparer le prix facturé au prix du contrat signé dans l'outil de gestion de la relation client ; repérer les clients dont le prix a varié plusieurs fois et les auteurs les plus fréquents.
- **C3 – La répartition est exhaustive et exacte** (risque de l'étape 4). Conception : règle de répartition écrite, totaux de contrôle (poids réparti = poids pesé, chaque pesée répartie une fois). Efficacité : **réexécuter** la répartition d'un échantillon de camions et de mois à partir des exports, comparer au tableur ; recenser les camions répartis « à l'estime » ; rapprocher les réclamations de 2027 de ces cas.

D'autres contrôles sont acceptés (conservation et double contrôle des pesées sur bons, analyse des avoirs par cause).

*Étapes, livrables et calendrier* (item 5).

| Étape | Période | Livrable |
|---|---|---|
| 1. Cadrage | semaine du 5 juin 2028 | lettre de mission (objectifs, périmètre, référentiel, équipe d'auditeurs SI et métier, accès aux données, calendrier) ; réunion de lancement avec Mme ESTARDIN, M. CASTERMONT et le responsable des centres de tri |
| 2. Prise de connaissance | juin | cartographie du processus et des flux, inventaire des droits du logiciel métier ; entretiens en agence et dans deux centres, observation de pesées |
| 3. Analyse des risques et programme de travail | fin juin | cartographie des risques et programme de travail validés par la directrice financière |
| 4. Tests | juillet (sur place), août (exploitation des extractions au cabinet, les centres tournant au ralenti) | dossier de travail, feuilles de constats (constat, cause, risque, recommandation) |
| 5. Restitution contradictoire | début septembre, puis mi-septembre | projets de constats validés avec les audités ; rapport détaillé et note de synthèse |
| 6. Présentation | comité de suivi du 28 septembre 2028 | note de synthèse et plan d'action priorisé (responsable, échéance) |
| 7. Suivi | début 2029 | audit de suivi de la mise en œuvre du plan d'action |

**Réponses tolérées**
- Référentiel présenté autrement (COBIT 2019 pour la gouvernance, ISO/IEC 27001:2022 pour la gestion des accès), s'il est distingué des règles internes de QUENTREVAL.
- Cartographie présentée en schéma (format libre, BPMN admis) plutôt qu'en tableau, si les acteurs, les outils et les ruptures sont lisibles.
- Autres contrôles clés tirés de l'annexe et testables (pesées sur bons, avoirs).
- Calendrier découpé autrement, s'il tient dans la période et prévoit la restitution contradictoire.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou échéancier oubliés (`JUR-A01`) ; *démarche récitée sans application* aux étapes et aux chiffres de l'annexe (`JUR-T01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou analyse comptable des avoirs (`ET-34`).
- *Diagnostic rédigé ou recommandations détaillées* à la place de la méthodologie demandée ; *tests techniques de sécurité* proposés comme diligences (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, démarche et livrables | cadrage, prise de connaissance, analyse des risques, programme de travail, collecte et évaluation, restitution, suivi | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôles du SI, séparation des tâches, piste d'audit | contrôles applicatifs et généraux ; validation par une autre personne ; journal des modifications | F10 § 2, § 3.1 et § 3.2 | notion de cours |
| COBIT 2019 | référentiel de gouvernance et de management de l'informatique, mobilisable en appui | `cobit_2019` ; F10 § 2 | en vigueur |

---

### 3.2 – Le registre distribué des matières recyclées (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » (registre partagé et synchronisé, blocs chaînés par empreintes, nœuds, consensus, registre à permission ; distinction avec une base de données partagée). Limites : ni valeur ajoutée ni coûts d'un projet comparés à une solution centralisée, ni typologie des applications ; aucun développement, aucun contrat intelligent, aucun cryptoactif.

**Annexes mobilisées** : annexe 3.2 (besoin de VIRMALDE, registre proposé), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (vente de matières recyclées aux industriels, troisième objectif de « QUENTREVAL 2030 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Fonctionnement expliqué et appliqué : registre copié dans les quatre nœuds des participants identifiés (à permission), inscriptions regroupées en blocs, chaque bloc portant l'empreinte du précédent, ajout par consensus de trois nœuds sur quatre, sans calcul intensif ; correction par nouvelle inscription ; distinction avec une base de données partagée, tenue par un administrateur qui peut modifier les données | 0,5 |
| 2 | Promesse nuancée : le registre garantit l'intégrité et l'antériorité des inscriptions, non la justesse des données saisies (tonnage repris de pesées contestées, qualité estimée à l'œil, 120 lots contestés) ni la correspondance entre l'inscription et le lot physique ; consensus entre quatre participants seulement ; noms des clients producteurs à ne pas inscrire ; conclusion pour le comité de direction | 0,5 |

**Réponse attendue**

*Le fonctionnement* (item 1). Le dispositif proposé est un **registre distribué** au sens d'ISO 22739:2024, qui en fixe le vocabulaire sans fixer d'exigences (annexe 3.6) :
- **nœuds** : chacun des quatre participants (VIRMALDE, QUENTREVAL et les deux autres recycleurs) tient un nœud qui conserve une **copie complète** du registre : il n'y a pas d'exemplaire central ;
- **à permission** : seuls ces quatre participants, identifiés, lisent et écrivent ; c'est un registre de consortium, et non une chaîne publique ouverte à tous (F11 § 1) ;
- **blocs et empreintes** : les inscriptions d'une heure (lots de carton et de papier : centre, date, matière, tonnage, qualité, origine) sont regroupées dans un **bloc** ; chaque bloc contient l'**empreinte** du bloc précédent, une valeur courte calculée à partir de son contenu, que toute modification change ; modifier une inscription passée changerait l'empreinte et romprait la chaîne, ce que les autres nœuds verraient aussitôt ;
- **consensus** : un bloc n'est ajouté que si **trois nœuds sur quatre** le valident ; la règle est fondée sur l'identité des participants et non sur un calcul coûteux, d'où une consommation faible ;
- **ajout seul** : une erreur ne s'efface pas, elle se corrige par une nouvelle inscription, ce qui garde l'historique.

Une **base de données partagée** serait tenue par un **administrateur** (VIRMALDE, par exemple), qui pourrait corriger ou supprimer des données ; les autres devraient lui faire confiance. Le registre distribué organise la confiance entre des acteurs qui ne se font pas spontanément confiance (un client et ses fournisseurs, des recycleurs concurrents), au prix de la performance et de la gouvernance du consortium (F11 § 1).

*Nuancer « infalsifiable »* (item 2). Le registre rend une inscription **pratiquement inaltérable après son ajout** et en prouve la date ; il ne rend pas la traçabilité infalsifiable :
- **la donnée saisie n'est pas garantie** (problème de l'« oracle » : F11 § 2.1 et § 2.3) : le tonnage est repris des pesées du logiciel métier, que l'on sait corriger sans trace ; la qualité est un taux d'impuretés **estimé à l'œil** ; VIRMALDE a contesté 120 lots en 2027 : une erreur inscrite devient une erreur durable ;
- **le lien avec le lot physique** dépend d'un identifiant porté par la balle et des contrôles au chargement : rien n'empêche d'inscrire un lot sous une autre origine ;
- **le consensus entre quatre participants** suppose qu'ils ne s'entendent pas : trois d'entre eux pourraient valider ensemble des inscriptions fausses ; les règles d'admission, de validation et de sortie restent à écrire ; la sécurité des comptes et des clés de chaque participant conditionne l'ensemble ;
- **les données commerciales et, le cas échéant, personnelles** : le nom des clients producteurs, que souhaite VIRMALDE, exposerait la clientèle de QUENTREVAL à deux recycleurs concurrents et ne pourrait plus être effacé. Si le producteur est un commerçant en nom propre, ou si le nom d'un contact est inscrit, ce serait en outre une donnée personnelle inaltérable, contraire aux principes de minimisation et de durée limitée (annexe 3.6). Le type de producteurs suffit.

**Conclusion pour le comité de direction** : le registre peut servir le troisième objectif de « QUENTREVAL 2030 » en offrant une preuve partagée et datée de chaque lot, à condition de **fiabiliser d'abord les données saisies** (pesées tracées, contrôle qualité mesuré), de fixer la **gouvernance du consortium** et de n'inscrire **aucun nom de client**. « Infalsifiable » qualifie l'enregistrement, pas la réalité qu'il décrit.

**Réponses tolérées**
- Mention de la signature des inscriptions par la clé privée de chaque participant, ou de l'horodatage, sans détail cryptographique.
- Mention de l'empreinte d'un document (bon de pesée, certificat de qualité) inscrite à la place du document lui-même.
- Comparaison brève avec une chaîne publique, si elle reste au service de l'explication.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *ISO 22739 présentée comme une norme d'exigences* ; *développement technique*, jetons ou cryptoactifs — non attendus (`JUR-T07`).
- *Fonctionnement récité sans application* aux quatre participants et à la règle des trois nœuds sur quatre (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué | nœuds, blocs, empreintes, consensus, registre à permission, distinction avec une base partagée | F11 § 1 | notion de cours |
| Traçabilité et limites | oracle, gouvernance du consortium, données personnelles dans un registre inaltérable | F11 § 2.1 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation et durée limitée, si une personne physique est identifiable | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – L'IA pour détecter et prévenir les risques, et son encadrement (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection d'écarts par vision, alertes, maintenance prédictive ; fausses alertes, non-détections, biais des données d'apprentissage, explicabilité, contrôle humain) ; `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (exigences de principe du RGPD, de l'AI Act et d'ISO/IEC 27001:2022, distinction entre règlement et norme, mesures qui en découlent). Limites : aucun développement d'apprentissage automatique ; aucune analyse juridique ; aucun droit du travail ni de la surveillance des salariés au-delà du principe ; aucun système d'IA à classer au-delà de ce qu'indique l'annexe 3.6 ; ni tarification, ni détection de faux.

**Annexes mobilisées** : annexe 3.3 (note de M. DESCARVIL, tests, option de l'éditeur, position de Mme LARQUEMIN), annexe 3.6 (RGPD, AI Act, ISO/IEC 27001:2022) et annexe 1.1 (380 camions, chaîne de tri automatisée du principal centre, 700 chauffeurs et équipiers, premier, deuxième et quatrième objectifs de « QUENTREVAL 2030 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Outils situés comme de l'apprentissage automatique (vision et prédiction à partir de données, et non IA générative) ; apport pour les erreurs de tri apprécié avec les chiffres du test (1 500 conteneurs signalés sur environ 30 000, 8 alertes vérifiées sur 10 justes, erreurs divisées par deux chez les 40 clients avertis), relié aux balles déclassées (8 %) et au premier objectif | 0,5 |
| a-2 | Apport pour la conduite à risque apprécié (alerte sur des comportements précurseurs, prévention des 70 accidents annuels ; 240 alertes, un tiers injustifiées ; aucun accident des dix camions au premier trimestre 2028 contre deux un an plus tôt, sans valeur de preuve) | 0,5 |
| a-3 | Apport de la maintenance prédictive apprécié (6 arrêts sur 9 de la chaîne annoncés deux à cinq jours à l'avance, 20 alertes sans suite ; 900 pannes de camions et 300 heures d'arrêt de la chaîne en 2027 ; intervention planifiée plutôt que subie ; extension aux camions freinée par un historique sur papier) | 0,5 |
| a-4 | Trois limites justifiées par l'annexe (fausses alertes et non-détections ; données d'apprentissage incomplètes ou non représentatives, conditions de nuit et de pluie ; corrélation présentée comme une preuve ; surveillance permanente et acceptabilité ; opacité des alertes et dépendance envers l'éditeur), et refus de l'idée d'une IA infaillible | 0,5 |
| b-1 | Exigences de principe du RGPD appliquées aux caméras (finalités déterminées, minimisation pour les passants, les plaques et la cabine, durée limitée au lieu de douze mois par défaut, information des chauffeurs et des personnes filmées, sécurité et accès limités, protection dès la conception, contrat avec l'éditeur qui stocke les images, rôle de la déléguée) | 0,5 |
| b-2 | Exigences de principe de l'AI Act (approche par les risques ; option d'analyse du stress et de la colère des chauffeurs écartée, la reconnaissance des émotions sur le lieu de travail figurant parmi les pratiques interdites ; maîtrise de l'IA du personnel des agences) et d'ISO/IEC 27001:2022 (norme volontaire de management de la sécurité : appréciation des risques, contrôle des accès, journalisation, cryptographie, relations avec les fournisseurs), règlement et norme distingués | 0,5 |
| b-3 | Deux mesures qui découlent de ces exigences, précises et applicables avant la généralisation (par exemple floutage à la source des passants et des plaques, caméra de cabine limitée aux événements, conservation courte ; accès nominatifs et journalisés, contrat avec l'éditeur, alerte vérifiée par une personne formée avant toute transmission) | 0,5 |

**Réponse attendue**

*a) Les apports de l'IA pour détecter et prévenir les risques.*

Les deux outils relèvent de l'**apprentissage automatique** : l'un reconnaît dans des images des situations apprises (déchet indésirable, comportement de conduite), l'autre prédit une panne à partir de mesures ; aucun ne relève de l'**IA générative**, qui produit des contenus (F13 § 1). Leur intérêt est de **surveiller en continu** ce qu'aucune équipe ne pourrait observer (des dizaines de milliers de levées, des vibrations en permanence) et d'**alerter avant le dommage**.

| Risque | Apport (annexe 3.3) | Appréciation |
|---|---|---|
| **Erreurs de tri des clients** (item a-1) | environ 30 000 conteneurs vidés, **1 500** signalés mal triés ; sur 500 alertes vérifiées, **400 justes** (8 sur 10) ; les **40 clients** avertis par une photographie ont fait **deux fois moins d'erreurs** le mois suivant | l'outil transforme un constat tardif au centre de tri (8 % des balles de carton et de plastique déclassées) en **prévention chez le client**, photographie à l'appui ; il sert le premier objectif (valorisation, vente de matières de qualité) ; mais on ignore combien de conteneurs mal triés échappent à l'outil |
| **Conduite à risque** (item a-2) | **240 alertes** (freinage brusque, téléphone en main, distance trop courte), dont environ **un tiers injustifiées** ; aucun accident des dix camions au premier trimestre 2028, contre **deux** un an plus tôt | l'outil repère des **comportements précurseurs** d'accidents (environ 70 accidents matériels en 2027, dont la moitié en manœuvre) et permet un accompagnement des chauffeurs ; l'absence d'accident sur dix camions et trois mois ne prouve rien : l'effectif est trop petit et d'autres causes sont possibles |
| **Pannes des camions et de la chaîne** (item a-3) | sur la chaîne de tri, **6 des 9 arrêts imprévus** annoncés deux à cinq jours à l'avance ; **20 alertes sans suite** | l'intervention devient **planifiée**, hors des heures de production, au lieu d'être subie (40 arrêts et environ 300 heures en 2027) : apport réel pour le deuxième objectif (productivité des centres) ; pour les camions (environ 900 pannes d'une journée), l'outil manque de données fiables : l'historique est noté sur papier dans la moitié des agences |

*Trois limites* (item a-4) :
- **des erreurs dans les deux sens** : 2 alertes vérifiées sur 10 sont fausses pour le tri (sacs opaques, pluie, nuit), un tiers pour la conduite, 20 alertes sans suite pour la chaîne ; à l'inverse, les non-détections ne sont pas mesurées (conteneurs mal triés non signalés, 3 arrêts sur 9 non annoncés) ; à l'échelle de 380 camions, le volume d'alertes à vérifier serait considérable, et les chefs d'équipe transmettent déjà certaines alertes aux clients sans les vérifier ;
- **des données d'apprentissage incomplètes ou non représentatives** : conditions de nuit et de pluie mal reconnues ; historique des pannes de camions sur papier ; un modèle n'est pas meilleur que les données qui l'ont formé (biais) ;
- **une corrélation lue comme une causalité** : la baisse des erreurs chez 40 clients et l'absence d'accident sur dix camions peuvent tenir à d'autres causes (saison, attention portée par le test lui-même) ;
- **la surveillance et l'acceptabilité** : la caméra de cabine filme le chauffeur toute la journée ; 150 chauffeurs ont signé une pétition ; un outil rejeté sera contourné ;
- **l'opacité et la dépendance** : une alerte ne dit pas pourquoi elle est émise ; les images et les modèles sont chez l'éditeur.

L'affirmation de la note, « l'IA ne se trompe pas », est **fausse** : l'IA détecte et alerte, elle ne décide pas ; elle exige un **contrôle humain** et une mesure continue de ses erreurs (F13 § 3 et § 4).

*b) Les exigences qui encadrent les caméras embarquées et deux mesures.*

**RGPD** (item b-1 ; annexe 3.6 ; F15 § 1, § 4 et § 5). Les images des chauffeurs, des passants et des plaques sont des **données personnelles**. En principe : **finalités déterminées** (prévenir les erreurs de tri et les accidents, pas surveiller la productivité des chauffeurs) ; **minimisation** (les passants, les plaques et l'intérieur des cours ne sont pas utiles ; la cabine n'a pas à être filmée toute la journée) ; **durée de conservation limitée**, fixée par QUENTREVAL et non laissée à douze mois par défaut ; **information** des chauffeurs (aujourd'hui une information orale la veille) et des personnes filmées ; **sécurité** (huit personnes voient tout, sans trace) ; **protection des données dès la conception**, avant de généraliser ; **contrat** avec l'éditeur, qui stocke les images pour le compte de QUENTREVAL et ne doit pas en faire un autre usage ; **délégué à la protection des données** consulté, comme le fait Mme LARQUEMIN.

**AI Act et ISO/IEC 27001:2022** (item b-2). L'**AI Act** est un **règlement** européen fondé sur une **approche par les risques** (annexe 3.6 ; F13 § 5) :
- depuis le 2 février 2025, la **reconnaissance des émotions sur le lieu de travail** figure parmi les **pratiques interdites** : l'option de l'éditeur, qui analyserait le visage du chauffeur pour repérer son stress ou sa colère, est à **écarter** ;
- depuis la même date, QUENTREVAL doit assurer un niveau suffisant de **maîtrise de l'IA** de son personnel : les chefs d'équipe qui reçoivent les alertes n'ont reçu aucune formation et en transmettent certaines sans les vérifier.

**ISO/IEC 27001:2022** est une **norme** internationale **volontaire**, et non un règlement : elle fixe les exigences d'un système de management de la sécurité de l'information fondé sur l'**appréciation des risques** ; ses mesures couvrent le **contrôle des accès** (huit personnes voient toutes les images), la **journalisation** (aucune trace des consultations), la **cryptographie** (images stockées et transmises) et les **relations avec les fournisseurs** (l'éditeur qui stocke les images : exigences de sécurité dans le contrat). Elle ne crée aucune obligation légale ; elle donne une méthode pour traiter ces risques.

**Deux mesures à prendre avant toute généralisation** (item b-3) :
1. **Des caméras sobres en données dès la conception** : floutage à la source des passants, des plaques et des cours ; caméra de cabine déclenchée par un événement de conduite et non en continu, ou supprimée ; conservation courte fixée par QUENTREVAL (quelques semaines, sauf alerte confirmée) ; information écrite des chauffeurs avant le déploiement et signalétique sur les camions ; option d'analyse des émotions refusée ; avis de la déléguée à la protection des données.
2. **Des accès maîtrisés et un contrôle humain** : accès nominatifs aux images limités à quelques personnes habilitées, consultations journalisées et revues ; contrat avec l'éditeur qui encadre le traitement, la sécurité, la localisation et la suppression des images ; chaque alerte vérifiée par une personne **formée** avant toute transmission à un client ou tout échange avec un chauffeur ; mesure suivie des fausses alertes et des non-détections avant d'étendre le test.

**Réponses tolérées**
- Mention d'une analyse d'impact relative à la protection des données, en principe, sans la conduire.
- Mention, en principe, que l'outil qui signale le comportement des chauffeurs touche à l'évaluation des salariés, visée par les règles du haut risque applicables depuis le 2 décembre 2027 (annexe 3.6), d'où un contrôle humain et une information renforcés, sans classement détaillé : valorisée dans l'item b-2 au même titre que l'option d'analyse des émotions écartée.
- Mention de l'obligation de transparence de l'AI Act, si le candidat précise qu'elle vise les systèmes qui interagissent avec des personnes et que l'information des chauffeurs découle ici surtout du RGPD.
- Autres mesures découlant des exigences présentées (charte d'usage des images, comité d'éthique de l'IA, association des chauffeurs au test).
- Apports présentés sous la forme d'un tableau risque par risque, si les chiffres des tests sont exploités.

**Erreurs fréquentes**
- *IA présentée comme infaillible*, ou apports sans limites (`ET-19`) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09`) ; *corrélation présentée comme une causalité* (`ET-26`).
- *Règlement, norme et solution confondus* : ISO/IEC 27001 présentée comme une obligation légale, l'AI Act comme une norme (`JUR-S06`, `ET-01`).
- *Analyse juridique*, droit du travail, base légale ou classement des systèmes au-delà de l'annexe — non attendus (`JUR-T07`) ; *développement d'un modèle* (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Intelligence artificielle | apprentissage automatique et IA générative ; détection ; biais, fausses alertes, dépendance ; contrôle humain ; maîtrise de l'IA | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques ; pratiques interdites et maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026 ; haut risque de l'annexe III depuis le 02/12/2027, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.1 et § 5.2 | en vigueur, application échelonnée |
| RGPD | finalités, minimisation, durée limitée, information, sécurité, protection dès la conception, contrat avec le prestataire, délégué | `rgpd` ; F15 § 1, § 4 et § 5 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; accès, journalisation, cryptographie, fournisseurs | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.4 – Une politique de sécurité qui intègre les systèmes critiques (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » (politique de sécurité : objectifs, périmètre, principes, organisation ; identification et gouvernance des systèmes critiques, y compris industriels et confiés à des prestataires ; pilotage, cellule de crise, exercices, indicateurs). Limites : ni cotation de risques sur une échelle, ni sécurité des bâtiments, ni architecture de confiance détaillée ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de reconnaissance formelle d'une norme ; NIS 2 non mobilisée.

**Annexes mobilisées** : annexe 3.4 (récit de M. GASPELLE, constats du cabinet, arrêt supportable des systèmes, demande de Mme ROSTERVAL), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019) et annexe 1.1 (systèmes de QUENTREVAL, comité de suivi trimestriel, quatrième objectif de « QUENTREVAL 2030 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe, à partir des risques, les objectifs, le périmètre, les principes, l'organisation et les règles de sécurité, décliné en charte et en procédures) ; situation de QUENTREVAL appréciée (aucune politique écrite, responsable de la sécurité à 20 % et subordonné aux infrastructures, systèmes des centres hors de la DSI, accès permanents des prestataires) | 0,5 |
| a-2 | Systèmes critiques identifiés et justifiés par l'arrêt supportable et les conséquences (pilotage de la chaîne de tri, ponts-bascules, logiciel d'optimisation des tournées et application embarquée, logiciel métier), distingués des systèmes non critiques (PGI, portail, gestion de la relation client) ; dépendance envers les fabricants relevée | 0,5 |
| a-3 | Objectifs (disponibilité des systèmes de production, intégrité des pesées et des configurations, confidentialité, traçabilité, reliés au quatrième objectif) et périmètre (tout le SI, y compris les systèmes industriels des centres, les services en mode SaaS, les prestataires et leurs accès) | 0,5 |
| a-4 | Principes appliqués au cas : inventaire des systèmes critiques avec un propriétaire ; accès des prestataires nominatifs, autorisés, limités dans le temps et tracés ; mises à jour des systèmes critiques planifiées, validées et réversibles, configuration sauvegardée par QUENTREVAL ; cloisonnement des systèmes industriels ; procédures de secours écrites ; exigences de sécurité dans les contrats ; gestion des incidents ; sensibilisation | 0,5 |
| b-1 | Instances et rôles : présidente et comité de direction qui approuvent et arbitrent ; responsable de la sécurité du SI renforcé, rattaché à la présidence et indépendant de l'exploitation ; comité de sécurité ; propriétaires métier des systèmes critiques ; DSI, déléguée à la protection des données, prestataires ; compte rendu au comité de suivi du fonds | 0,5 |
| b-2 | Résilience organisationnelle : cellule de crise (composition, déclenchement, interlocuteur unique du fabricant, communication aux clients et aux industriels) ; procédures de secours écrites et testées ; exercice sur table annuel à partir du scénario de février 2028 ; retours d'expérience ; ISO 22301:2019 en principe | 0,5 |
| b-3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés à la politique et aux systèmes critiques | 0,5 |

**Réponse attendue**

*a) La politique de sécurité qui intègre les systèmes critiques.*

**Définition et situation** (item a-1). Une **politique de sécurité du système d'information** est le document de référence, **approuvé par la direction**, qui fixe, à partir de l'analyse des risques, les **objectifs** de sécurité, le **périmètre**, les **principes**, l'**organisation** (rôles et responsabilités) et le **dispositif de contrôle** ; elle se décline en charte opposable aux utilisateurs et en procédures (F12 § 1). QUENTREVAL n'en a pas : quelques notes de la DSI, ignorées des centres ; un responsable de la sécurité qui y consacre **20 %** de son temps et dépend du responsable des infrastructures, donc de ceux qu'il devrait contrôler ; des systèmes de production gérés **hors de la DSI**, qui n'en tient pas la liste ; **cinq prestataires** dotés d'un accès permanent, non nominatif et non tracé. L'arrêt de février 2028 en est la conséquence directe : une mise à jour installée à distance, sans prévenir, par un compte partagé, et une configuration de secours vieille de trois ans détenue par le seul fabricant (attaque ou erreur par la chaîne d'approvisionnement : F12 § 5).

**Les systèmes critiques** (item a-2). Est critique un système dont l'arrêt, au-delà d'une durée courte, arrête l'activité ou cause un dommage grave :

| Système | Pourquoi il est critique (annexes 3.4 et 3.1) |
|---|---|
| Système de pilotage de la chaîne de tri | une journée d'arrêt supportable ; environ un cinquième des tonnages ; février 2028 : deux jours d'arrêt, 1 000 tonnes accumulées, 60 camions détournés, pénalités, environ 250 k€ ; entièrement dépendant du fabricant |
| Ponts-bascules connectés | quelques heures ; sans pesée, ni facturation au poids (environ 5 000 clients) ni suivi des tonnages ; trois jours d'arrêt en mars 2028 ; procédure sur bons improvisée |
| Logiciel d'optimisation des tournées et application embarquée | deux heures ; sans eux, les tournées de 5 h ne partent pas : toute la collecte s'arrête |
| Logiciel métier | une journée ; ordres de collecte, pesées enregistrées, facturation |

Le PGI, le portail des clients et l'outil de gestion de la relation client supportent plusieurs jours d'arrêt : ils restent dans la politique, sans le même niveau d'exigence. Deux des quatre systèmes critiques sont des **systèmes industriels** gérés hors de la DSI, qui n'en tient pas la liste, et qui dépendent entièrement de leurs **fabricants** : la politique doit d'abord combler cet angle mort.

**Objectifs et périmètre** (item a-3).
- **Objectifs** : la **disponibilité** des systèmes de production (tri, pesée, tournées) ; l'**intégrité** des pesées, des prix et des configurations ; la **confidentialité** des données des clients et des images ; la **traçabilité** de toute intervention, en particulier celles des prestataires. Ils traduisent le quatrième objectif de « QUENTREVAL 2030 » : sécuriser l'exploitation.
- **Périmètre** : tout le SI, et pas seulement celui de la DSI : siège, 22 agences, six centres et leurs **systèmes industriels** (pilotage de la chaîne, ponts-bascules), camions et tablettes, services en mode SaaS, données hébergées, **prestataires** et fabricants qui interviennent à distance.

**Principes** (item a-4).
1. Politique **approuvée par la présidente**, fondée sur l'analyse des risques et **revue chaque année** et après tout incident majeur.
2. **Inventaire des systèmes critiques**, chacun doté d'un **propriétaire métier** (le responsable des centres de tri pour la chaîne et les ponts-bascules) et d'une durée d'arrêt supportable.
3. **Accès des prestataires** : aucun accès permanent ; accès **nominatif**, ouvert sur **autorisation** pour une intervention, limité dans le temps, protégé par une authentification forte et **tracé** ; moindre privilège.
4. **Gestion des changements** : toute mise à jour d'un système critique est annoncée, planifiée hors production, validée par son propriétaire, précédée d'une **sauvegarde de la configuration détenue par QUENTREVAL** et réversible.
5. **Cloisonnement** des systèmes industriels du reste du réseau, en principe, sans paramétrage détaillé.
6. **Continuité** : procédures de secours écrites (pesées sur bons conservés, tournées sur papier), sauvegardes testées.
7. **Exigences de sécurité dans les contrats** des fabricants et prestataires (accès, mises à jour, configuration, délai d'intervention), en principe.
8. **Gestion des incidents** et **sensibilisation** des personnels des centres et des agences ; déclinaison en charte et en procédures.

ISO/IEC 27001:2022 peut servir de cadre de référence en principe (engagement de la direction, appréciation et traitement des risques, inventaire des actifs, gestion des changements, relations avec les fournisseurs : annexe 3.6), sans viser de reconnaissance formelle.

*b) Pilotage et résilience organisationnelle.*

**Instances et rôles** (item b-1).
- **Présidente et comité de direction** : approuvent la politique, arbitrent les moyens, reçoivent un tableau de bord de sécurité ; un compte rendu est présenté au **comité de suivi** trimestriel, ce qui répond à Mme ROSTERVAL (quels systèmes, qui en répond, comment réagir).
- **Responsable de la sécurité du SI** : poste renforcé (à temps plein ou presque), **rattaché à la présidence** et non aux infrastructures, pour éviter d'être juge et partie ; il rédige et pilote la politique, tient l'inventaire des systèmes critiques et le registre des accès des prestataires, suit les incidents (F12 § 1 ; `ET-15`).
- **Comité de sécurité** trimestriel : responsable de la sécurité, DSI, responsable des centres de tri, direction de l'exploitation, direction financière, déléguée à la protection des données, responsable qualité-sécurité-environnement.
- **Propriétaires métier** des systèmes critiques : responsables de leur disponibilité, de l'autorisation des interventions et des procédures de secours.
- **DSI** : met en œuvre les mesures, y compris pour les systèmes industriels désormais inventoriés ; **prestataires** : engagements contractuels et interlocuteur désigné.

**Cellule de crise et exercices** (item b-2).
- **Cellule de crise** : déclenchée par le propriétaire ou le responsable de la sécurité dès qu'un système critique dépasse la moitié de son arrêt supportable ; composée de la présidente (ou de son représentant), du responsable de la sécurité, du DSI, du responsable des centres de tri, de la direction de l'exploitation, de la direction financière et d'un responsable de la communication ; **un interlocuteur unique** pour le fabricant (au lieu de cinq appels), décisions consignées dans un journal, **communication** aux clients et aux industriels avant qu'ils ne l'apprennent par d'autres, comme la présidente l'a appris par un client.
- **Continuité** : procédures de secours **écrites et testées** pour chaque système critique (mode dégradé du PCA), plan de reprise avec la configuration à restaurer (PRA) ; détournement des camions vers les autres centres préparé à l'avance.
- **Exercices** : un **exercice sur table** par an à partir du scénario de février 2028 (mise à jour défaillante, fabricant injoignable), un test annuel des pesées sur bons et des tournées sur papier, un test de restauration de la configuration de la chaîne ; **retour d'expérience** après chaque incident et chaque exercice. ISO 22301:2019 décrit, en principe, cette démarche de continuité (analyse des effets d'une interruption, plans, exercices, amélioration : annexe 3.6).

**Deux indicateurs** (item b-3).

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des systèmes critiques dotés d'un propriétaire et d'une procédure de secours testée dans l'année | nombre de systèmes critiques dotés d'un propriétaire désigné et d'une procédure de secours testée dans les douze derniers mois / nombre de systèmes critiques inscrits à l'inventaire | inventaire des systèmes critiques et comptes rendus d'exercices tenus par le responsable de la sécurité | trimestrielle | 100 % fin 2028 | processus |
| Part des accès à distance de prestataires nominatifs, autorisés et tracés | nombre d'accès à distance de prestataires nominatifs, ouverts sur autorisation et tracés / nombre total d'accès à distance de prestataires | registre des accès des prestataires tenu par le responsable de la sécurité | mensuelle | 100 % fin 2028 (aucun accès permanent) | processus |

**Réponses tolérées**
- Systèmes critiques regroupés autrement (logiciel métier et ponts-bascules réunis dans la chaîne pesée – facturation), si le choix est justifié par l'arrêt supportable.
- Rattachement du responsable de la sécurité à la direction générale ou à un membre du comité de direction autre que le DSI, s'il garantit son indépendance.
- Indicateurs différents, s'ils sont complets et mesurent l'application de la politique (durée d'arrêt des systèmes critiques par rapport à l'arrêt supportable ; part des mises à jour de systèmes critiques réalisées selon la procédure).
- Mention de la distinction entre PCA et PRA ou des notions de durée maximale d'interruption et de perte de données admissibles, appliquées aux systèmes critiques.

**Erreurs fréquentes**
- *Politique réduite à une liste de mesures techniques* ou à la charte informatique (`ET-27`, `JUR-T01`) ; *systèmes industriels oubliés*, alors que l'arrêt de février 2028 les concerne.
- *Responsable de la sécurité présenté comme un technicien* ou maintenu sous l'autorité des infrastructures (`ET-15`).
- *PCA et PRA confondus* (`JUR-S02`, `ET-02`) ; *paramétrage d'équipements, test technique de sécurité ou démarche de reconnaissance formelle d'une norme* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI et acteurs | objectifs, périmètre, principes, organisation ; direction, responsable de la sécurité, délégué | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | engagement de la direction, appréciation et traitement des risques, inventaire, changements, fournisseurs | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Continuité et gestion de crise | PCA, PRA, procédures de secours, cellule de crise, exercices, chaîne d'approvisionnement | F12 § 4 et § 5 | notion de cours |
| ISO 22301:2019 | système de management de la continuité d'activité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.5 – Une gouvernance du SI orientée RSE et une stratégie de numérique responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » (instance et responsable, charte, intégration aux décisions du SI et au reporting demandé par le fonds) ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (engagements suivis sur l'empreinte de fabrication des équipements, l'hébergement, les données et l'IA, l'inclusion). Limites : aucun calcul d'émissions, aucun chiffre d'étude nationale, aucun assujettissement à déterminer, ni CSRD ni ESRS ; ni trajectoire chiffrée d'empreinte ; ni bonnes pratiques Green IT détaillées (n° 38) ; ni cycle de vie des données décrit.

**Annexes mobilisées** : annexe 3.5 (questions du fonds, constats de la DSI), annexe 3.6 (RGESN, RGPD, AI Act), annexe 3.3 (caméras contestées) et annexe 1.1 (reporting ESG demandé par le fonds, quatrième objectif de « QUENTREVAL 2030 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI orientée RSE définie (intégration des enjeux environnementaux, sociaux et éthiques dans les décisions sur le SI, au sein de la gouvernance globale et non en ajout marginal) ; organisation proposée : responsable au comité de direction, comité du numérique responsable associant la DSI, la QSE, les métiers, la déléguée et des représentants des chauffeurs, charte, critères dans les choix du SI, rubrique du reporting ESG | 0,5 |
| a-2 | Mesure pour l'inclusion (accès simplifié au portail des salariés pour les 250 chauffeurs et équipiers jamais connectés, accompagnement, accessibilité des portails) et mesure pour l'éthique (règles d'usage de l'IA et des caméras, association des chauffeurs, contrôle humain), chacune appliquée au cas | 0,5 |
| a-3 | Mesure pour la sobriété appliquée au cas et distinguée de la seule économie d'énergie (questionner le besoin : généralisation des caméras aux 380 camions conditionnée à la preuve de leur utilité, renouvellement des équipements selon leur état et non tous les deux ans) | 0,5 |
| b-1 | Premier engagement avec son indicateur complet (par exemple réduire l'empreinte liée à la fabrication des équipements, premier poste de l'empreinte des terminaux, en mettant fin au renouvellement systématique des 900 ordinateurs et téléphones tous les deux ans) | 0,5 |
| b-2 | Deuxième engagement avec son indicateur complet, sur l'hébergement (exiger des informations et des engagements environnementaux de l'hébergeur et des six services SaaS, critères au renouvellement de fin 2029 : énergie, localisation, réversibilité) | 0,5 |
| b-3 | Troisième engagement avec son indicateur complet, sur les données et l'IA (stabiliser le volume stocké malgré la généralisation des caméras : durées de conservation fixées, traitement à bord, seuls les événements conservés ; tension entre IA et sobriété) | 0,5 |
| b-4 | Quatrième engagement avec son indicateur complet (par exemple une transition numérique inclusive : aucun chauffeur ni équipier tenu à l'écart des services numériques, 250 jamais connectés au portail des salariés) ; cohérence d'ensemble et rattachement au reporting ESG | 0,5 |

**Réponse attendue**

*a) La gouvernance du SI orientée RSE.*

**Définition et organisation** (item a-1). Une **gouvernance du SI orientée RSE** intègre les enjeux **environnementaux**, **sociaux** (inclusion) et **éthiques** dans les décisions sur le système d'information (projets, achats, usages des données et de l'IA), au sein de la gouvernance globale de l'entreprise, et non comme un ajout marginal confié à une seule personne (F14 § 0 et § 8). Pour QUENTREVAL, où « personne n'est chargé du numérique responsable » :
- un **membre du comité de direction responsable** (la présidente ou la directrice financière), qui rend compte au comité de suivi et répond au fonds ;
- un **comité du numérique responsable**, deux ou trois fois par an : DSI, Mme VARDOUSSE (qualité-sécurité-environnement, qui prépare le reporting ESG), exploitation, centres de tri, ressources humaines, déléguée à la protection des données et **représentants des chauffeurs** ; il fixe les engagements, examine les projets et suit les indicateurs ;
- une **charte du numérique responsable** et des **critères environnementaux, sociaux et éthiques** dans toute décision du SI (renouvellement de l'hébergeur, généralisation des caméras, choix d'un service SaaS) ;
- une **rubrique numérique** du reporting ESG demandé par le fonds, alimentée par les indicateurs de la question b.

**Inclusion et éthique** (item a-2).
- **Inclusion** : environ **250 chauffeurs et équipiers**, plus d'un sur trois, ne se sont jamais connectés au portail des salariés ; donner à chacun un accès simple (connexion depuis la tablette du camion ou une borne en agence, identifiant sans adresse électronique, parcours guidé par pictogrammes et vidéo), un accompagnement par des référents en agence, et maintenir une voie humaine par le chef d'équipe ; évaluer l'accessibilité du portail des salariés et du portail des clients.
- **Éthique** : écrire des **règles d'usage de l'IA et des caméras**, examinées par le comité avec la déléguée et les représentants des chauffeurs : finalités limitées, pas de surveillance permanente du chauffeur, aucune analyse des émotions, alerte vérifiée par une personne avant toute suite ; répondre à la pétition des 150 chauffeurs en les associant au test.

**Sobriété** (item a-3). La **sobriété** consiste à **questionner le besoin** avant de chercher l'efficacité, et ne se réduit pas à économiser l'énergie (F14 § 3 ; `ET-12`) : le comité conditionne la **généralisation des caméras aux 380 camions** (volume stocké multiplié par environ quatre) à la preuve de leur utilité, camion par camion ou usage par usage ; il remplace le **renouvellement systématique tous les deux ans** des 900 équipements par un renouvellement selon leur état ; il fait supprimer les données que personne n'utilise.

*b) La stratégie de transition numérique responsable en quatre engagements.*

La stratégie vise d'abord les leviers les plus lourds de la transition : la **fabrication des équipements**, qui domine l'empreinte des terminaux (F14 § 1), l'**hébergement** (cloud et centres de données) et la croissance des **données et de l'IA**, sans oublier l'effet rebond ; elle reste **inclusive**. Les engagements fixent un cap et un suivi, sans détailler les bonnes pratiques Green IT.

| Engagement | Contenu appliqué au cas | Indicateur |
|---|---|---|
| **E1 – Réduire l'empreinte de fabrication des équipements** (item b-1) | la fabrication domine l'empreinte des terminaux (F14 § 1) : le levier principal est d'en faire fabriquer moins ; mettre fin au renouvellement systématique des 900 ordinateurs et téléphones tous les deux ans, quel que soit leur état, en renégociant la location pour des durées d'au moins quatre ans, soit environ moitié moins d'équipements neufs chaque année ; exiger du loueur la preuve du devenir des équipements repris | **durée moyenne d'usage des ordinateurs et téléphones** = somme des durées d'usage des équipements retirés dans l'année / nombre d'équipements retirés ; source : inventaire du parc de la DSI ; annuelle ; cible au moins 4 ans en 2030 ; axe environnement |
| **E2 – Un hébergement et des services responsables** (item b-2) | demander dès 2028 à l'hébergeur régional et aux six services SaaS leur consommation d'énergie, l'origine de leur électricité et leur localisation ; au renouvellement de fin 2029, retenir des critères environnementaux (énergie bas carbone, efficacité du centre de données, localisation dans l'Union européenne) et de réversibilité, et des engagements mesurés dans le contrat ; aucune procédure de choix d'un prestataire n'est détaillée | **part des contrats d'hébergement et de services SaaS assortis d'engagements environnementaux mesurés** = nombre de contrats comportant des engagements environnementaux chiffrés et un compte rendu annuel / nombre total de contrats d'hébergement et de services SaaS ; source : registre des contrats de la DSI ; annuelle ; cible 100 % en 2030 ; axe environnement |
| **E3 – Des données et une IA sobres** (item b-3) | fixer une durée de conservation pour les positions, les photographies et les images, supprimer les copies inutiles ; pour les caméras, traiter les images à bord et ne conserver que les événements ; préférer des modèles d'IA dimensionnés au besoin ; c'est la tension entre l'IA et la sobriété : sans règle, la généralisation des caméras quadruplerait le volume stocké, déjà doublé de 2025 à 2027 | **volume de données stockées** = somme des volumes stockés par QUENTREVAL et par ses fournisseurs, en téraoctets ; source : rapports de stockage de la DSI et des fournisseurs ; trimestrielle ; cible au plus 120 To fin 2029, malgré la généralisation éventuelle des caméras ; axe environnement |
| **E4 – Une transition numérique inclusive** (item b-4) | la transition ne doit laisser personne de côté : environ 250 chauffeurs et équipiers ne se sont jamais connectés au portail des salariés ; accès sans adresse électronique depuis la tablette du camion ou une borne en agence, parcours guidé, référents en agence, voie humaine maintenue ; tout nouveau service numérique destiné aux salariés est conçu avec eux | **part des chauffeurs et équipiers connectés au portail des salariés** = nombre de chauffeurs et équipiers connectés au moins une fois dans le trimestre / nombre de chauffeurs et équipiers ; source : journal des connexions du portail des salariés ; trimestrielle ; cible 90 % fin 2029 ; axe social |

Ces engagements sont portés par le comité du numérique responsable, suivis chaque année et publiés dans la rubrique numérique du reporting ESG : ils répondent à la demande de Mme ROSTERVAL et au quatrième objectif de « QUENTREVAL 2030 ».

**Réponses tolérées**
- Engagement d'écoconception à la place de E4 (portail des clients et portail des salariés évalués selon le RGESN, utilisables sur des équipements anciens, déclaration d'écoconception ; indicateur : part des services numériques évalués selon le RGESN et dotés d'un plan d'amélioration), ou engagement éthique, s'il est assorti d'un indicateur complet.
- Indicateur d'efficacité énergétique du centre de données (rapport entre l'énergie totale du centre et celle des équipements informatiques) pour E2, si le candidat en signale les limites (ni fabrication, ni origine de l'électricité).
- Mention de la loi REEN, en principe, comme cadre français du numérique responsable.
- Gouvernance confiée à une autre instance existante (comité de direction élargi), si elle associe les parties prenantes et décide réellement.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* ; empreinte réduite à l'électricité, fabrication oubliée (`ET-12`, `ET-38`).
- *Durabilité traitée en ajout marginal*, sans responsable ni instance ; *liste de bonnes pratiques* sans engagement ni suivi (`JUR-T01`).
- *Indicateurs incomplets ou génériques* (`ET-18`) ; *calcul d'émissions, chiffres d'étude nationale, CSRD ou assujettissement* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance orientée RSE | intégration aux décisions et au reporting, comité, charte, inclusion, éthique | F14 § 0 et § 8 ; F13 § 4 | notion de cours |
| Green IT, sobriété, cloud et achats responsables | durée de vie, fabrication des terminaux, hébergement, données, IA, effet rebond | F14 § 1, § 3 et § 5 | notion de cours |
| RGESN | écoconception des services numériques, équipements anciens, déclaration d'écoconception (réponse tolérée) | `rgesn_2024` ; F14 § 2 | version 2024, en vigueur |
| RGPD et AI Act | finalités et durée limitée des images ; pratiques interdites | `rgpd`, `ai_act` ; F15 § 4 ; F13 § 5 | voir question 3.3 |
