# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 126 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0, facteurs de succès de l'audit et impact sur les états financiers ; § 1.1 et § 1.2, définition, types, démarche et livrables de l'audit du SI ; § 4, impact des risques SI sur les états financiers ; § 7, pièges), F11 registres distribués (§ 1, principes et distinction avec une base de données ; § 2, usages, grille d'opportunité et limites ; § 3.4, ISO 22739 ; § 6, pièges), F12 sécurité et résilience (§ 1, acteurs ; § 2, référentiels ; § 4, analyse d'impact sur l'activité, plans de continuité et de reprise, ISO 22301 ; § 10, pièges), F14 numérique responsable (§ 3, Green IT, sobriété et actions ; § 4, indicateurs ; § 5, achats responsables ; § 8, pièges), F15 RGPD opérationnel, `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les conditions de réussite de l'audit de la chaîne de commande | `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2,5 |
| 3.2 Les deux usages proposés par SYLVANTRACE | `3.3.c` Typologie des applications : traçabilité, certification, finance décentralisée, NFT | 1 |
| 3.3 L'analyse d'impact sur l'activité | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers | 3,5 |
| 3.4 Les rôles et les responsabilités de sécurité du groupe | `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3,5 |
| 3.5 Une stratégie SI responsable pour le groupe | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (audit du SI et ses facteurs de succès, typologie des applications de la blockchain et distinction avec une base de données partagée, analyse d'impact sur l'activité et durée maximale d'interruption admissible, rôles de la direction, du responsable de la sécurité des SI et de la personne chargée de la protection des données, sobriété numérique et stratégie SI responsable : items 3.1 a-1, 3.2 a-1, 3.3 a-1, 3.4 a-2 et a-4, 3.5 a-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 75 %. Durée conseillée : 14 points × 4,5 minutes, soit environ 1 h 03.

---

### 3.1 – Les conditions de réussite de l'audit de la chaîne de commande (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI » (indépendance, accès aux données, compétences pluridisciplinaires, adhésion des audités, suites données aux recommandations). Limites : aucune démarche complète de la mission ; aucun constat d'audit ; aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable.

**Annexes mobilisées** : annexe 3.1 (procès-verbal du conseil de surveillance, note de la responsable de l'audit interne) et annexe 1.1 (troisième objectif de « SOLMÉRAN 2031 » : réduire les délais et les erreurs de commande ; configurateur-chiffreur des artisans ; ESN infogérante ; deux pics d'activité).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique au regard d'un référentiel, recommandations), distinct de l'audit légal ; indépendance appliquée (service rattaché au directeur administratif et financier dont dépend la facturation auditée, crainte du DSI) et mesure (mandat et rapport au conseil de surveillance, partie facturation confiée à l'auditeur du cabinet) | 0,5 |
| a-2 | Accès aux données appliqué (journaux conservés trente jours alors que les réclamations datent de l'automne 2028, grilles de prix écrasées, motif des modifications non conservé, serveurs infogérés par l'ESN) et mesures (conservation immédiate des journaux, droits d'accès en lecture prévus par la lettre de mission, autres preuves) | 0,5 |
| a-3 | Compétences pluridisciplinaires appliquées (aucune spécialiste des SI, chaîne qui traverse plusieurs applications et services) et mesure (auditeur des SI de VALTRENNE Conseil, personnes ressources des métiers, analyse de données ; quinze jours à apprécier) | 0,5 |
| a-4 | Adhésion des audités appliquée (directrice commerciale qui juge l'audit inutile et refuse de mobiliser le service clients au printemps, DSI qui craint la recherche d'un coupable) et mesures (parrainage de la présidente, objectif d'amélioration annoncé, calendrier allégé, validation contradictoire, artisans entendus) | 0,5 |
| a-5 | Deux points de vigilance propres au cas : les suites données aux recommandations (trois recommandations de 2025 jamais appliquées, faute de responsable, d'échéance et de suivi : plan d'action et suivi par le conseil) ; un second point justifié (calendrier pendant le pic de printemps et échéance du jeudi 21 juin 2029, périmètre long, plan d'audit déjà chargé) | 0,5 |

**Réponse attendue**

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel fixé à l'avance (règles internes, bonnes pratiques, contrat, référentiel de gouvernance), la gouvernance, la performance, la sécurité et la conformité d'un SI ou d'une partie de celui-ci, à partir de preuves, et débouche sur des recommandations hiérarchisées (F10 § 1.1). Il ne se confond pas avec l'audit légal des comptes : la mission demandée par le conseil porte sur la chaîne qui produit les devis, les commandes et les factures, et sur sa capacité à servir le troisième objectif de « SOLMÉRAN 2031 », non sur la régularité des comptes. Sa réussite tient à des conditions que la note de Mme MORVENTIN montre fragiles (a-1).

**Quatre facteurs de succès** :

| Facteur | Ce qu'il exige | Application au cas (annexe 3.1) | Mesure proposée |
|---|---|---|---|
| Indépendance (a-1) | l'auditeur n'audite ni son propre travail ni celui d'un service dont il dépend ; il rend compte au mandant | le service d'audit interne est rattaché au directeur administratif et financier, dont dépend le service de facturation, maillon final de la chaîne auditée ; le DSI, qui développe le configurateur-chiffreur, ne peut pas être juge et partie | mandat donné par le directoire à la demande du conseil de surveillance, par une lettre de mission signée par la présidente du directoire ; rapport remis directement à la présidente et présenté au conseil le jeudi 21 juin 2029 ; la partie facturation confiée en priorité à l'auditeur du cabinet ; le DSI et le directeur administratif et financier interlocuteurs, et non auditeurs |
| Accès aux données (a-2) | l'auditeur obtient, à temps et sans filtre, les données et les personnes nécessaires à ses preuves | les journaux du configurateur-chiffreur ne sont conservés que trente jours : ceux de l'automne 2028, période des réclamations, sont déjà perdus en février 2029 ; les grilles de prix sont remplacées à chaque saison sans historique, si bien qu'on ne sait plus quel prix s'appliquait à la date d'un devis ; le progiciel ne garde pas le motif des modifications ; les serveurs sont infogérés par l'ESN | demander dès maintenant à la DSI et à l'ESN de conserver tous les journaux jusqu'à la fin de la mission et d'extraire ceux qui existent encore ; prévoir dans la lettre de mission des droits de consultation en lecture seule sur le configurateur-chiffreur, le progiciel et le logiciel de pilotage des ateliers, y compris sur les serveurs de l'ESN ; chercher d'autres preuves (dossiers des 180 réclamations, devis conservés par les artisans, auteurs et dates des modifications dans le progiciel, sauvegardes contenant d'anciennes grilles) |
| Compétences pluridisciplinaires (a-3) | l'équipe réunit des compétences en SI, en contrôle interne et dans les métiers audités | deux auditrices, une ancienne comptable et la responsable, sans spécialiste des SI ; la chaîne traverse trois applications (configurateur-chiffreur, progiciel, pilotage des ateliers), l'ESN et plusieurs services (commercial, service clients, usines, facturation) | retenir l'appui de VALTRENNE Conseil (auditeur des SI, quinze jours, 25 k€), en vérifiant que quinze jours suffisent pour une chaîne aussi longue ; associer comme personnes ressources un membre du service clients, un responsable d'usine et un analyste de données de la DSI pour rapprocher devis, commandes et factures |
| Adhésion des audités (a-4) | les audités comprennent l'objectif, coopèrent et acceptent les constats | Mme FLAVIGNOT juge l'audit « inutile » et refuse de mobiliser le service clients au printemps ; M. VANDRESSE craint que l'on « cherche un coupable » | parrainage visible de la présidente du directoire, au nom du conseil ; réunion de lancement qui présente l'audit comme un moyen d'améliorer la chaîne et de répondre aux artisans, non de désigner un responsable ; entretiens courts et extractions préparées par la DSI pour épargner le service clients pendant le pic ; constats validés contradictoirement ; quelques-uns des douze adhérents signataires entendus, pour partir du point de vue des artisans |

**Deux points de vigilance propres au cas** (a-5) :
1. **Les suites données aux recommandations** : en 2025, les trois recommandations de l'audit des prix (historique des grilles, validation des changements de prix, contrôle mensuel d'un échantillon de factures au regard des devis) n'ont jamais été appliquées ; aucun responsable ni aucune échéance n'avaient été fixés et personne n'en a demandé le suivi. Or deux d'entre elles touchent directement les 40 réclamations sur des prix différents entre le devis et la facture. Le rapport doit rappeler ces recommandations ; chaque nouvelle recommandation reçoit une priorité, un responsable et une échéance, dans un plan d'action approuvé par le directoire ; son avancement est présenté au conseil de surveillance, par exemple tous les six mois, et un audit de suivi est prévu. Sans ce suivi, l'audit de 2029 n'aura pas plus d'effet que celui de 2025.
2. **Un calendrier et un périmètre réalistes** : le rapport est attendu pour le jeudi 21 juin 2029, alors que la mission se déroule pendant le pic de printemps (de mars à juin), que la chaîne compte six étapes et que le plan d'audit de 2029 comprend déjà deux missions. Il faut concentrer la mission sur les trois motifs de réclamation (délais, modifications sans prévenir, prix), travailler sur un échantillon des réclamations de 2028, et faire décider par le directoire le report d'une des deux autres missions.

**Réponses tolérées**
- Autre second point de vigilance justifié par l'annexe : la perte des journaux de l'automne 2028, si elle n'a pas déjà été traitée au titre de l'accès aux données ; le coût et la durée de l'appui extérieur ; le risque que la mission dérive vers la recherche d'un responsable.
- Mission entièrement confiée au cabinet, ou rattachement de l'audit interne à la présidente du directoire pour cette mission, si l'indépendance est argumentée.
- Mesures différentes, si elles répondent au facteur et au fait de l'annexe.

**Erreurs fréquentes**
- *Audit du SI confondu avec l'audit légal des comptes* ou avec un contrôle de la facturation au sens comptable (`ET-34`).
- *Facteurs de succès énoncés sans application au cas* : morceau de cours (`JUR-T01`, `ET-39`).
- *Démarche complète de la mission ou constats rédigés* à la place des conditions de réussite (`JUR-T07`).
- *Suites des recommandations oubliées*, alors que l'annexe relate l'échec de l'audit de 2025 (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, types, démarche et livrables, facteurs de succès | F10 § 0, § 1.1, § 1.2 et § 7 | notion de cours |

---

### 3.2 – Les deux usages proposés par SYLVANTRACE (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.c` « Typologie des applications : traçabilité, certification, finance décentralisée, NFT ». Limites : aucun développement de registre ni de contrat intelligent ; aucun cryptoactif ; aucune fiscalité ; aucune règle sur les produits de construction ou la certification des bois ; effets énergétiques intégrés à l'analyse.

**Annexes mobilisées** : annexe 3.2 (situation actuelle, proposition de SYLVANTRACE, constat du directeur des achats), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (menuiseries en bois, 380 000 menuiseries en 2028, quatrième objectif de « SOLMÉRAN 2031 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Les deux usages situés (traçabilité d'une filière ; certification et horodatage de documents) ; apport d'un registre distribué par rapport à une base partagée, appliqué à chacun (plusieurs acteurs sans tiers de confiance pour les bois ; émetteur unique pour les attestations) ; réponse au directeur des achats (ISO 22739 est un vocabulaire, non certifiable) | 0,5 |
| a-2 | Recommandation argumentée et différenciée : essai limité pour la traçabilité, sous conditions (saisie par les scieries, marquage des lots, ouverture des nœuds, énergie, coût) ; vérification des attestations par un service de SOLMÉRAN plutôt qu'un registre | 0,5 |

**Réponse attendue**

Un **registre distribué** est répliqué entre plusieurs nœuds et mis à jour selon une règle de consensus, sans administrateur unique ; dans une blockchain, les blocs sont chaînés par des empreintes, ce qui rend toute modification ultérieure pratiquement impossible à dissimuler. Une **base de données partagée** peut être consultée et alimentée par plusieurs partenaires, mais un administrateur unique la contrôle et peut la modifier (F11 § 1) (a-1).

| Usage | Place dans la typologie | Ce que le registre apporterait par rapport à une base partagée sur les serveurs de SOLMÉRAN | Limites propres au cas |
|---|---|---|---|
| 1. Origine des bois certifiés | **traçabilité** d'une filière : plusieurs acteurs (cinq scieries, trois transporteurs, l'usine) inscrivent chacun leur étape, et des tiers (négoces, bailleurs sociaux, organisme de contrôle) doivent pouvoir s'y fier | ici, plusieurs acteurs écrivent et la preuve est destinée à des tiers : dans une base tenue par SOLMÉRAN, partie intéressée, SOLMÉRAN pourrait modifier les inscriptions ; dans le registre, chaque partenaire signe ses inscriptions et l'historique est pratiquement inaltérable, ce qui renforce la preuve (a-1) | le registre garantit l'enregistrement, non la réalité du lot : avec une simple étiquette papier, le lien entre le bois et l'inscription reste fragile (problème de l'« oracle ») ; deux scieries ont peu de moyens informatiques ; tant que SYLVANTRACE fait fonctionner seule les nœuds, un seul acteur contrôle le registre ; coût de 40 k€ par an |
| 2. Attestations de performance thermique | **certification** de documents (preuve d'existence et d'intégrité à une date, par l'inscription de leur empreinte) | ici, un seul émetteur, SOLMÉRAN, en qui les organismes de financement ont déjà confiance : une page de vérification de SOLMÉRAN, où le code imprimé affiche l'attestation d'origine conservée dans sa base, permettrait aussi de repérer les 25 attestations falsifiées ; le registre n'ajoute qu'une vérification indépendante des serveurs de SOLMÉRAN dans la durée (a-1) | 120 000 attestations par an pour un apport limité ; aucune donnée personnelle inscrite, seulement l'empreinte : point favorable au regard du RGPD (annexe 3.6) |

**Réponse au directeur des achats** (a-1) : ISO 22739:2024 est une norme de **vocabulaire** des chaînes de blocs et des registres distribués ; ce n'est pas une norme d'exigences et elle ne donne lieu à aucune certification (annexe 3.6) : un certificat de conformité à cette norme ne peut pas être exigé. Il faut plutôt demander à SYLVANTRACE ses références, les règles de fonctionnement du consortium (qui admet les nœuds, qui fait évoluer les règles, qui paie), ses engagements de réversibilité et une mesure de la consommation d'énergie du registre. Sa seconde question est juste pour les attestations, où une base de SOLMÉRAN suffit ; elle l'est moins pour les bois, où plusieurs acteurs écrivent et où la preuve doit convaincre des tiers (F11 § 2.2).

**Recommandation** (a-2) :
- **Bois certifiés** : un essai limité à une saison, avec les cinq scieries et les trois transporteurs, à quatre conditions : les scieries inscrivent elles-mêmes leurs lots, les deux plus petites étant accompagnées (application sur téléphone, formation) ; chaque lot porte un marquage lisible par une machine, pour relier le bois à son inscription ; les nœuds sont ouverts aux scieries et à SOLMÉRAN dès l'essai, pour que SYLVANTRACE ne contrôle pas seule le registre ; la consommation d'énergie est mesurée. Décision au terme de l'essai, selon les lots non rattachés lors de la visite de l'organisme de contrôle (quinze en 2028) et la satisfaction des négoces et des bailleurs sociaux.
- **Attestations** : ne pas recourir au registre ; mettre en place un code de vérification renvoyant à l'attestation d'origine sur un service de SOLMÉRAN. L'inscription des empreintes pourra être reconsidérée si le registre des bois fait ses preuves.

**Réponses tolérées**
- Rejet des deux usages, s'il est argumenté par la grille d'opportunité (coût, maturité des petites scieries, oracle) et accompagné d'une solution de base partagée pour les bois.
- Adoption des deux usages dans un même essai, si les conditions (ouverture des nœuds, marquage des lots, énergie, coût) sont posées et si le faible apport pour les attestations est reconnu.
- Mention de l'horodatage comme catégorie à part, ou de la preuve d'antériorité, pour le second usage.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée*, ou registre présenté comme nécessaire sans grille d'opportunité (`ET-08`).
- *ISO 22739 présentée comme une norme certifiable* (F11 § 6) ; *référentiels et solutions confondus* (`JUR-S06`).
- *Registre présenté comme garantissant la vérité des données saisies* : il garantit leur enregistrement (F11 § 2.3) ; *consommation d'énergie oubliée* (F11 § 6).
- *Développement du registre, jetons ou cryptoactifs abordés* : hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués | principes, typologie des usages, grille d'opportunité, limites | F11 § 1 et § 2 | notion de cours |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | pas de donnée personnelle dans un registre inaltérable | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – L'analyse d'impact sur l'activité (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » (analyse d'impact sur l'activité, processus critiques et périodes critiques, EBIOS Risk Manager et ISO/IEC 27005 cités comme démarches, sans les ateliers détaillés). Limites : aucune écriture, aucune règle comptable ; aucun atelier détaillé d'EBIOS Risk Manager ; aucun calcul de risque.

**Annexes mobilisées** : annexe 3.3 (récit de l'incident, repères de 2028 par processus, périodes, échelle d'impact du directoire), annexe 3.6 (ISO/IEC 27005:2022, EBIOS Risk Manager, ISO 22301:2019) et annexe 1.1 (chiffre d'affaires de SOLMÉRAN de 205 M€, trois usines, 1 600 artisans, deux pics d'activité, exercice civil).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (processus critiques, impacts d'une interruption dans le temps, durée maximale d'interruption admissible, ressources nécessaires) et placée dans la démarche : elle précède l'appréciation des risques (EBIOS Risk Manager ou ISO/IEC 27005, citées en principe) et fonde les plans de continuité et de reprise (ISO 22301) | 0,5 |
| a-2 | Prise de commande : cotations justifiées (financier 4 pendant les pics, clients et artisans 4, production 3, états financiers 2), périodes critiques (pics de printemps et d'automne), durée maximale d'interruption admissible d'une demi-journée pendant les pics | 0,5 |
| a-3 | Ordonnancement des usines : cotations justifiées (financier 3, clients 3, production 4, états financiers 2, 4 le jour de l'inventaire), périodes critiques (pics, inventaire du 31 décembre), durée maximale d'interruption admissible d'une journée, limitée par la journée d'ordres d'avance | 0,5 |
| a-4 | Facturation : cotations justifiées (financier 3, clients 2, production 1, états financiers 2, et 4 dans la dernière semaine de décembre : chiffre d'affaires et créances de l'exercice, clôture retardée), périodes critiques (fin de mois, fin d'exercice), durée maximale d'interruption admissible de trois jours, d'une journée à la fin de décembre | 0,5 |
| a-5 | Service après-vente : cotations justifiées (financier 1, clients 3 du fait des urgences, production 1, états financiers 1), durée maximale d'interruption admissible distinguant les urgences (le jour même, par un canal de secours) des autres demandes (deux à trois jours) | 0,5 |
| a-6 | Lecture d'ensemble : hiérarchie des processus selon la période, dépendances (la commande alimente l'ordonnancement et la facturation : effet en cascade de l'incident d'octobre), perte de données admissible évoquée (une soixantaine de commandes perdues) | 0,5 |
| a-7 | Trois mesures tirées de l'analyse (mode dégradé écrit et ordres d'avance pendant les pics ; gel et retour arrière des mises à jour pendant les pics et la clôture ; objectifs de rétablissement inscrits dans le contrat de l'ESN et plans exercés), chacune reliée à une durée maximale d'interruption admissible | 0,5 |

**Réponse attendue**

L'**analyse d'impact sur l'activité** identifie les processus de l'organisation, évalue pour chacun, selon des critères fixés à l'avance, les effets d'une interruption à mesure qu'elle dure, repère les périodes où ils sont les plus graves et en déduit la **durée maximale d'interruption admissible** de chaque processus, ainsi que la perte de données qu'il peut supporter et les ressources dont il dépend. Elle ne cherche pas les causes ni les probabilités des incidents : elle dit **ce qui est critique et pour combien de temps**. Elle précède donc l'appréciation des risques, qui recherche les scénarios de menaces et leur vraisemblance, avec une démarche comme EBIOS Risk Manager ou les lignes directrices d'ISO/IEC 27005 (annexe 3.6), et elle fonde les plans de continuité et de reprise, dont ISO 22301:2019 fait la première étape de son système de management de la continuité (F12 § 4). Au groupe, rien de tout cela n'existe : l'incident d'octobre 2028 a été subi sans priorités (a-1).

**Grille d'impact par jour d'interruption** (échelle du directoire, annexe 3.3) :

| Processus | Financier | Clients et artisans | Production | États financiers | Périodes critiques | Durée maximale d'interruption admissible |
|---|---|---|---|---|---|---|
| Prise de commande (a-2) | **4** pendant les pics (environ 1,1 M€ de commandes par jour), 3 en dehors (0,6 M€) | **4** : trois adhérents ont commandé chez un autre fabricant, erreurs de ressaisie (environ 8 % contre 3 %), image du réseau | **3** : au troisième jour, la journée d'ordres de fabrication d'avance une fois consommée, deux usines n'ont plus d'ordre (300 opérateurs sans travail une demi-journée) | **2** : la commande ne touche pas directement les comptes ; décalage de la facturation qui suit | pics de mars à juin et de septembre à octobre, heures ouvrées | **une demi-journée** pendant les pics ; une journée en dehors |
| Ordonnancement des usines (a-3) | **3** : environ 0,9 M€ de production par jour | **3** : retards de livraison en chaîne, alors que les délais sont déjà le premier motif de réclamation (90 sur 180) | **4** : arrêt de plusieurs usines | **2** en cours d'année ; **4** le 31 décembre, l'inventaire des en-cours dépendant du logiciel de pilotage des ateliers | pics ; journée d'inventaire de fin d'exercice | **une journée**, soit la journée d'ordres de fabrication d'avance ; quelques heures le jour de l'inventaire |
| Facturation (a-4) | **3** : environ 0,9 M€ facturés par jour, décalés plutôt que perdus, encaissements retardés d'autant | **2** : factures tardives, risque d'erreurs de prix qui nourrissent les réclamations | **1** | **2** en cours d'année ; **4** dans la dernière semaine de décembre : livraisons non facturées avant le 31 décembre, chiffre d'affaires et créances de l'exercice incomplets, clôture retardée | fins de mois ; fin de décembre et janvier | **trois jours ouvrés** en cours d'année ; **une journée** dans les derniers jours ouvrés de décembre |
| Service après-vente (a-5) | **1** : pas de chiffre d'affaires en jeu à court terme | **3** : environ 10 % d'urgences (logement qui ne ferme plus), image auprès des artisans et des particuliers | **1** | **1** | toute l'année, chaque jour pour les urgences | **le jour même** pour les urgences, par un canal de secours ; **deux à trois jours ouvrés** pour les autres demandes |

**Lecture d'ensemble** (a-6) : pendant les pics, la prise de commande et l'ordonnancement sont les processus les plus critiques ; à la fin de décembre, la facturation et l'inventaire des en-cours le deviennent, parce qu'une interruption touche alors les comptes annuels et le calendrier de clôture, sans qu'aucune écriture ne soit à envisager ici ; le service après-vente est critique pour ses seules urgences. Les processus sont **dépendants** : l'arrêt du configurateur-chiffreur a privé les usines d'ordres de fabrication au troisième jour et a décalé la facturation d'une semaine, parce que le service clients était absorbé par les ressaisies ; la durée admissible de la prise de commande doit donc tenir compte de la journée d'ordres d'avance des usines. Enfin, la perte de la soixantaine de commandes reçues entre la sauvegarde et l'incident montre qu'il faut aussi fixer une **perte de données maximale admissible**, de l'ordre de quelques minutes pour les commandes.

**Trois mesures tirées de l'analyse** (a-7) :
1. **Un mode dégradé écrit pour les pics** : bon de commande de secours fondé sur le catalogue de la saison, avec les options en liste fermée pour limiter les erreurs de ressaisie, équipe de ressaisie renforcée et artisans prévenus par un message commun ; deux journées d'ordres de fabrication d'avance pendant les pics, au lieu d'une ; canal de secours pour les urgences du service après-vente. Il rend tenables la demi-journée et la journée fixées.
2. **Des changements maîtrisés aux périodes critiques** : aucune mise à jour du configurateur-chiffreur pendant les pics, sauf urgence décidée par le DSI, et aucune pendant les derniers jours ouvrés de décembre ; installation hors des heures ouvrées, après des tests, avec un retour à la version précédente prévu. L'incident d'octobre est né d'une mise à jour des prix installée en pleine journée et en plein pic.
3. **Des objectifs de rétablissement contractuels et des plans exercés** : inscrire dans le contrat de l'ESN des délais de rétablissement par application, alignés sur les durées admissibles (une demi-journée pour le configurateur-chiffreur pendant les pics), et des sauvegardes assez fréquentes pour la perte de données admise, au lieu d'une disponibilité mensuelle de 99 %, qui tolère plus de sept heures d'arrêt par mois sans délai de rétablissement ; rédiger les plans de continuité et de reprise et les exercer avant chaque pic et avant la clôture, sur le modèle d'ISO 22301. L'appréciation des risques (EBIOS Risk Manager ou ISO/IEC 27005) pourra ensuite rechercher les scénarios qui menacent ces processus.

**Réponses tolérées**
- Cotations différentes d'un niveau, si elles sont justifiées par les repères de l'annexe 3.3.
- Autres durées admissibles, si elles sont justifiées par les volumes, la journée d'ordres d'avance et les périodes critiques.
- Autres mesures tirées de l'analyse : priorisation des processus dans la reprise, astreinte de la DSI pendant les pics, procédure de clôture de secours (facturation des livraisons de fin d'année sur une liste éditée à l'avance).
- Présentation de la grille en deux colonnes par période (pic, hors pic, clôture).

**Erreurs fréquentes**
- *Analyse d'impact confondue avec l'appréciation des risques* (probabilités, menaces) ou avec le plan de continuité (F12 § 4).
- *Durée maximale d'interruption admissible et perte de données admissible confondues ou omises* (`ET-03`, `JUR-S02`).
- *Impact sur les états financiers limité au coût de l'incident*, sans lien avec le chiffre d'affaires, les créances, les en-cours et la clôture (F10 § 7) ; *écritures ou règles comptables développées* : hors sujet (`JUR-T07`).
- *Ateliers d'EBIOS Risk Manager déroulés* : hors du programme, qui la cite comme démarche (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité | processus critiques, durée maximale d'interruption admissible, perte de données admissible | F12 § 4 | notion de cours |
| Impact sur les états financiers | chiffre d'affaires, créances, en-cours, calendrier de clôture | F10 § 0 et § 4 | notion de cours |
| ISO/IEC 27005:2022 | lignes directrices de gestion des risques, en principe | `iso_27005_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager, version 1.5 (2024) | méthode d'appréciation des risques, citée sans ateliers | `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.4 – Les rôles et les responsabilités de sécurité du groupe (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques » (responsable de la sécurité des SI, son positionnement et son indépendance vis-à-vis du DSI, délégué à la protection des données, direction, utilisateurs, prestataires). Limites : aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification ; aucun assujettissement à un texte sur la cybersécurité ; aucun type de contrat à discuter, aucune analyse juridique ; aucun droit du travail.

**Annexes mobilisées** : annexe 3.4 (rapport d'incident, organisation actuelle), annexe 3.6 (ISO/IEC 27001:2022, RGPD) et annexe 1.1 (filiale PELTRIER détenue à 100 % depuis janvier 2027, 1 350 salariés, 1 600 artisans, DSI de 28 personnes, ESN infogérante, premier objectif de « SOLMÉRAN 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Directoire (fixe les objectifs et le niveau de risque accepté, donne les moyens, suit la sécurité à son ordre du jour, décide en crise) et direction de PELTRIER (fait appliquer les règles du groupe sur son site), appliqués aux faits (« une affaire de la DSI », directoire informé à 11 h, directeur général de PELTRIER informé par son directeur industriel) | 0,5 |
| a-2 | Responsable de la sécurité des SI : missions (pilotage des risques et des règles, sensibilisation, coordination des incidents, contrôle des prestataires) et rattachement discuté (proposition de M. VANDRESSE : conflit d'intérêts avec l'exploitation et la gestion de l'ESN ; rattachement à la présidente du directoire ou, à défaut, droit d'alerte direct) ; un poste à part entière, et non une demi-journée d'un ingénieur réseau | 0,5 |
| a-3 | Articulation avec PELTRIER : responsable de la sécurité du groupe compétent pour la filiale, technicien de PELTRIER correspondant sécurité, avec un lien fonctionnel vers lui ; mêmes règles dans les deux sociétés (identifiants, sauvegardes), au service du premier objectif | 0,5 |
| a-4 | Personne chargée de la protection des données : désignée pour le groupe, conseille et contrôle, tient à jour la connaissance des traitements, consultée dès qu'un incident peut toucher des données personnelles (coordonnées des artisans, adresses de chantier), distincte du responsable de la sécurité des SI | 0,5 |
| a-5 | DSI (met en œuvre et exploite), salariés (règles d'usage, sensibilisation, signalement), ESN (exécute et prouve ses engagements : sauvegarde quotidienne, mises à jour, alerte) et artisans (un identifiant par personne, référent dans chaque entreprise, règles d'usage), appliqués aux faits | 0,5 |
| a-6 | Matrice de responsabilités (un seul acteur qui rend compte par activité) pour la gestion des accès des artisans et la réponse à un incident majeur | 0,5 |
| a-7 | Matrice pour le suivi des engagements de sécurité de l'ESN, cohérente avec les rôles décrits (contrôle par le responsable de la sécurité, distinct de la gestion du contrat par la DSI) | 0,5 |

**Réponse attendue**

La sécurité des systèmes critiques n'est pas l'affaire d'un service : elle repose sur des rôles clairs, depuis la direction, qui en porte la responsabilité, jusqu'aux utilisateurs et aux prestataires. ISO/IEC 27001:2022 demande que la direction s'implique et que les rôles et responsabilités soient définis et attribués (annexe 3.6, F12 § 1). Le rançongiciel de novembre 2028 a montré l'inverse : un ingénieur réseau qui coupe seul l'extranet à 7 h, un directoire informé à 11 h, un directeur général de filiale prévenu par son directeur industriel, des artisans informés au fil des appels et des données personnelles dont personne ne savait qui devait se charger.

**Répartition des rôles** :

| Acteur | Rôle et responsabilités proposés | Faits de l'annexe 3.4 auxquels il répond |
|---|---|---|
| Directoire (a-1) | porte la responsabilité de la sécurité : fixe les objectifs et le niveau de risque accepté, nomme le responsable de la sécurité des SI et lui donne des moyens et un budget identifié, inscrit la sécurité à son ordre du jour (point trimestriel), décide en cas d'incident majeur (coupures, communication) et rend compte au conseil de surveillance | sécurité vue comme « une affaire de la DSI », jamais inscrite à l'ordre du jour ; directoire informé à 11 h, cinq heures après la découverte de l'attaque ; aucun budget |
| Direction de PELTRIER Fermetures (a-1) | fait appliquer les règles de sécurité du groupe dans la filiale, participe à la cellule de crise pour son site, donne au correspondant sécurité le temps nécessaire | M. DAUMERIN informé par son directeur industriel ; usine arrêtée quatre jours |
| Responsable de la sécurité des SI, à recruter (a-2) | pilote l'analyse des risques et les règles de sécurité du groupe, organise la sensibilisation, coordonne la réponse aux incidents, contrôle les engagements de sécurité des prestataires, rend compte au directoire par un tableau de bord ; il conseille et contrôle, il n'exploite pas | aucun responsable ; une demi-journée par semaine d'un ingénieur réseau ; sauvegarde hebdomadaire au lieu de quotidienne, non détectée |
| Personne chargée de la protection des données (a-4) | désignée pour le groupe ; conseille les directions sur le respect des principes du RGPD, tient à jour la connaissance des traitements de données personnelles, contrôle, est consultée dès qu'un incident peut toucher des données personnelles et est l'interlocutrice de l'autorité de contrôle ; distincte du responsable de la sécurité des SI, avec qui elle travaille | personne n'en est chargé ; incertitude sur les coordonnées des artisans et les adresses de chantier des particuliers |
| DSI du groupe (a-5) | met en œuvre les mesures de sécurité dans l'exploitation et les projets, gère les comptes et le contrat de l'ESN, rétablit le SI après un incident | coupure décidée par un ingénieur seul ; contrat de l'ESN non suivi |
| Salariés (a-5) | respectent les règles d'usage (charte), suivent la sensibilisation (courriels piégés), signalent sans délai tout incident | 1 350 salariés jamais sensibilisés |
| ESN infogérante (a-5) | exécute ses engagements de sécurité (sauvegarde quotidienne, copie hors ligne, mises à jour mensuelles), en apporte la preuve par un rapport, alerte le groupe dans un délai fixé, participe à la cellule de crise ; ces engagements sont nommés dans le contrat, sans analyse juridique | sauvegarde devenue hebdomadaire depuis 2027 sans que personne le voie |
| Artisans (a-5) | chaque entreprise artisanale désigne un référent qui demande et ferme les identifiants de ses salariés ; un identifiant par personne ; règles d'usage acceptées à la connexion ; signalement des courriels suspects ; SOLMÉRAN les informe et les accompagne | attaque entrée par un identifiant partagé par six salariés ; aucune règle communiquée |

**Le responsable de la sécurité des SI et son rattachement** (a-2) : M. VANDRESSE propose de le placer « sous [son] autorité ». Ce rattachement crée un conflit d'intérêts : la DSI exploite le SI, mène les projets et gère le contrat de l'ESN, que le responsable de la sécurité doit précisément contrôler ; placé sous le DSI, il pourrait difficilement signaler les manquements de la DSI ou de son prestataire (la sauvegarde hebdomadaire n'a été vue par personne) et ses alertes seraient arbitrées par celui qu'elles concernent. Je propose de le **rattacher à la présidente du directoire**, avec un lien fonctionnel étroit avec la DSI ; à défaut, s'il reste à la DSI, il doit disposer d'un accès direct et d'un droit d'alerte auprès du directoire. C'est un poste à part entière, de pilotage et non de technicien : la demi-journée hebdomadaire de M. PLASSEVENT ne suffit pas pour un groupe de 1 350 salariés, quatre usines et 1 600 artisans connectés ; M. PLASSEVENT peut rester son relais technique à la DSI.

**L'articulation avec PELTRIER** (a-3) : le responsable de la sécurité des SI est compétent pour tout le groupe, filiale comprise ; M. SAULVERON devient le **correspondant sécurité de PELTRIER**, rattaché hiérarchiquement au directeur général de la filiale et fonctionnellement au responsable de la sécurité du groupe, qu'il alerte en premier. Les mêmes règles s'appliquent dans les deux sociétés (identifiants personnels, sauvegardes, gestion des incidents), ce qui sert le premier objectif de « SOLMÉRAN 2031 », l'intégration de PELTRIER : l'attaque est passée de l'extranet aux serveurs de l'usine, et une faille de la filiale menace tout le groupe.

**Matrice de responsabilités** (R : réalise ; A : rend compte et décide, un seul par activité ; C : consulté ; I : informé) (a-6 et a-7) :

| Activité | Directoire | Direction de PELTRIER | Responsable de la sécurité des SI | Personne chargée de la protection des données | DSI | ESN | Direction commerciale | Artisans |
|---|---|---|---|---|---|---|---|---|
| Gestion des accès des artisans aux portails de commande (a-6) | I | C | C (règles : identifiant personnel, second facteur pour les référents, revue annuelle) | C | R (crée, modifie, ferme les comptes) | — | A (valide qui est artisan client et donne la règle d'usage au réseau) | R (référent qui demande et ferme les identifiants de ses salariés) |
| Conduite de la réponse à un incident majeur (a-6) | A (décide des coupures et de la communication) | R (pour son site) | R (coordonne la cellule de crise, qualifie l'incident) | C (données personnelles atteintes ou non, suites) | R (isole, rétablit) | R (investigation, restauration) | R (message commun aux artisans) | I |
| Suivi des engagements de sécurité de l'ESN (a-7) | I (tableau de bord trimestriel) | I | R (contrôle les rapports, fait vérifier les restaurations, signale les manquements) | C (données personnelles confiées à l'ESN) | A (gère le contrat, exige les corrections) | R (exécute et prouve) | — | — |

La matrice sépare celui qui gère le contrat de l'ESN (la DSI) de celui qui contrôle ses engagements de sécurité (le responsable de la sécurité des SI), et place la décision de crise au directoire, et non plus à un ingénieur réseau (a-7).

**Réponses tolérées**
- Responsable de la sécurité des SI rattaché au DSI, si l'indépendance est discutée et compensée (accès direct au directoire, droit d'alerte, rapport présenté au directoire) ; rattachement à un autre membre du directoire que celui dont dépend la DSI.
- Responsable de la sécurité des SI à temps partagé ou externalisé, si le pilotage et l'indépendance sont assurés.
- Autres attributions R ou C, si chaque activité garde un seul A et si la matrice est cohérente avec les rôles décrits ; DSI qui rend compte de la gestion des accès des artisans, la direction commerciale étant consultée.
- Responsable de la sécurité des SI qui rend compte (A) du suivi des engagements de sécurité de l'ESN, la DSI réalisant (R) la gestion du contrat : variante cohérente avec l'indépendance défendue à l'item a-2.
- Mention d'un comité ou d'une cellule de crise réunissant ces acteurs.

**Erreurs fréquentes**
- *Responsable de la sécurité des SI présenté comme un technicien*, ou placé sous la seule autorité du DSI sans discussion de son indépendance (`ET-15`).
- *Personne chargée de la protection des données confondue avec le responsable de la sécurité des SI* (`ET-29`) ; mutualisation dans le groupe non envisagée (`JUR-D05`).
- *Matrice avec plusieurs A, ou aucun, pour une même activité* ; artisans ou ESN oubliés, alors que l'annexe 3.4 les met en cause (`JUR-T08`).
- *Réponse technique* (paramétrage du réseau, outils de détection, tests) ou *assujettissement à un texte sur la cybersécurité recherché* : hors sujet (`JUR-T12`, `JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Acteurs de la sécurité | direction, responsable de la sécurité des SI et son indépendance, délégué à la protection des données, utilisateurs, prestataires | F12 § 1 et § 10 ; F15 | notion de cours |
| ISO/IEC 27001:2022 | rôles et responsabilités définis, implication de la direction, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| RGPD | protection des données des artisans et des particuliers, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.5 – Une stratégie SI responsable pour le groupe (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ». Limites : aucun calcul d'émissions ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; aucune instance de gouvernance générale du SI à créer.

**Annexes mobilisées** : annexe 3.5 (note de la présidente, constats du DSI), annexe 3.6 (RGESN) et annexe 1.1 (quatrième objectif de « SOLMÉRAN 2031 », deux SI, application des volets connectés hébergée en nuage, ESN infogérante, artisans et négoces).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Sobriété numérique (questionner et dimensionner le besoin) distinguée de l'économie d'énergie (efficacité, effet rebond) ; stratégie SI responsable définie (objectifs, axes, responsables, indicateurs, trajectoire, intégrée aux décisions du SI), et non une liste de gestes | 0,5 |
| a-2 | Axe sobriété appliqué : arrêt de l'ancien outil de devis et de ses quatre serveurs, réduction des six exemplaires de la base et durée de conservation des sauvegardes, capacité de l'application des volets ajustée à la demande (20 % d'utilisation), arrêt de chaque application remplacée | 0,5 |
| a-3 | Axe durabilité des équipements appliqué : renouvellement selon l'état et non tous les quatre ans, réparation, reconditionnement, réemploi, filière de fin de vie suivie pour les équipements retirés (250 en 2028) | 0,5 |
| a-4 | Axe écoconception appliqué au configurateur-chiffreur (vue en trois dimensions à la demande, 15 Mo à l'ouverture, compatibilité avec les tablettes anciennes et les faibles débits) selon le RGESN, et exigences d'écoconception pour les évolutions | 0,5 |
| a-5 | Intégration dans le pilotage (portage par la présidente, référent, trajectoire dans « SOLMÉRAN 2031 », indicateurs présentés au directoire et au conseil), dans les achats (critères environnementaux pour les équipements, l'infogérance et l'hébergement, données des fournisseurs) et réponse aux questionnaires (réponse commune fondée sur des données mesurées, mise à la disposition des artisans) | 0,5 |
| a-6 | Deux indicateurs complets (formule, source, fréquence, cible, axe), sur deux axes différents | 0,5 |
| a-7 | Troisième indicateur complet, sur le troisième axe, et usage des indicateurs pour répondre aux questionnaires | 0,5 |

**Réponse attendue**

La **sobriété numérique** consiste à interroger le besoin avant de chercher l'efficacité : renoncer à ce qui n'est pas utile, dimensionner les services et les équipements au juste besoin, les faire durer. L'**économie d'énergie** n'en est qu'une partie : un serveur plus efficace ou une application plus rapide peuvent même conduire à consommer davantage (effet rebond), et l'énergie consommée ne dit rien de la fabrication des équipements (F14 § 3). Une **stratégie SI responsable** fixe des objectifs de réduction de l'empreinte du numérique, les décline en axes d'action appliqués au SI de l'organisation, en confie la responsabilité, les mesure par des indicateurs et les intègre aux décisions du SI (projets, achats, exploitation) ; ce n'est ni une liste de gestes ni une liste d'outils, ce que demande précisément la présidente (a-1).

**Trois axes appliqués au cas** :

| Axe | Constats de l'annexe 3.5 | Actions proposées |
|---|---|---|
| Sobriété (a-2) | ancien outil de devis abandonné en 2024 qui fonctionne encore sur quatre serveurs « par précaution » ; six exemplaires de la base du progiciel, jamais supprimés ; sauvegardes conservées sans limite ; capacité de l'application des volets réservée toute l'année pour le pic du soir en hiver, utilisée en moyenne à 20 % ; deux SI qui fonctionnent en double | arrêter l'ancien outil de devis et libérer ses serveurs, après extraction des données utiles ; limiter les copies de la base (production, test et formation sur un jeu de données réduit ; copies des développeurs supprimées à la fin de chaque projet) et fixer une durée de conservation des sauvegardes ; ajuster la capacité de l'application des volets à la demande, selon l'heure et la saison, plutôt que de la réserver pour le pic toute l'année ; décider, pour chaque application qui sera remplacée, une date d'arrêt, pour que le double fonctionnement des deux SI ne dure pas au-delà du nécessaire |
| Durabilité des équipements (a-3) | 1 000 postes de travail, dont 600 terminaux d'atelier, renouvelés tous les quatre ans qu'ils fonctionnent ou non ; 250 équipements remplacés en 2028, remis à un récupérateur sans suivi | remplacer un équipement selon son état et l'usage, et non selon son âge, avec un objectif de durée d'usage de six ans ; réparer et remplacer les pièces (batterie, écran, disque) ; réemployer en interne ou faire reconditionner les équipements retirés en état de marche ; confier les autres à une filière qui atteste de leur traitement ; acheter des équipements réparables et garantis longtemps, et du reconditionné quand l'usage le permet |
| Écoconception des services numériques (a-4) | configurateur-chiffreur refondu en 2026 : vue en trois dimensions recalculée à chaque option, environ 15 Mo à l'ouverture d'un projet ; artisans équipés de tablettes de plus de cinq ans qui ne peuvent plus s'en servir sur les chantiers à faible réseau | appliquer les critères du RGESN (annexe 3.6) : vue en deux dimensions par défaut et vue en trois dimensions à la demande, en fin de configuration ; alléger les images et les données téléchargées ; garantir l'usage sur des tablettes anciennes et avec un faible débit, ce qui sert aussi les artisans, donc le deuxième objectif de « SOLMÉRAN 2031 » ; inscrire ces critères dans les exigences de toute évolution du configurateur-chiffreur et de l'application des volets |

**Intégration dans le pilotage et les achats** (a-5) :
- **Pilotage** : la stratégie est portée par la présidente du directoire au titre du quatrième objectif de « SOLMÉRAN 2031 » ; un référent numérique responsable, à la DSI, coordonne les actions et collecte les mesures ; une trajectoire pluriannuelle (par exemple jusqu'en 2031) fixe des cibles pour chaque indicateur ; les indicateurs sont présentés chaque année au directoire et au conseil de surveillance avec le suivi du plan ; chaque projet du SI indique ses effets sur ces indicateurs.
- **Achats informatiques** : des critères environnementaux pondérés à côté du prix (durée de garantie, réparabilité, disponibilité des pièces, reconditionné, reprise en fin de vie) pour les équipements ; pour l'infogérance et l'hébergement en nuage, la communication de données environnementales (consommation, localisation et énergie des centres de données), l'ajustement de la capacité et un rapport annuel (F14 § 5).
- **Questionnaires des clients des artisans** : une réponse commune, préparée par le référent et validée par la direction, fondée sur des données mesurées (durée d'usage des équipements, part des équipements réemployés, écoconception du configurateur-chiffreur), mise à jour chaque année et mise à la disposition des artisans pour qu'ils la joignent à leurs propres réponses, au lieu de réponses au cas par cas et sans données.

**Trois indicateurs, un par axe** (a-6 et a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'utilisation de la capacité d'hébergement de l'application des volets connectés (sobriété, a-6) | capacité moyenne effectivement utilisée / capacité réservée chez le fournisseur d'informatique en nuage × 100 | relevés de consommation fournis par le fournisseur d'informatique en nuage | mensuelle | au moins 60 % à la fin de 2030, contre 20 % en 2028 | environnement |
| Part des équipements retirés réemployés ou reconditionnés (durabilité, a-6) | nombre d'équipements retirés dans l'année réemployés en interne ou reconditionnés / nombre d'équipements retirés dans l'année × 100 | inventaire du parc et attestations de la filière de reprise | annuelle | au moins 70 % en 2030, contre aucun suivi en 2028 (250 équipements remis sans suivi) | environnement |
| Poids moyen téléchargé à l'ouverture d'un projet dans le configurateur-chiffreur (écoconception, a-7) | somme des données téléchargées à l'ouverture des projets / nombre de projets ouverts | mesures de la DSI sur le configurateur-chiffreur | mensuelle | 3 Mo au plus à la fin de 2030, contre environ 15 Mo en 2028 | environnement |

Ces trois indicateurs alimentent le suivi du quatrième objectif de « SOLMÉRAN 2031 » et fournissent aux artisans des réponses chiffrées aux questionnaires de leurs clients (a-7).

**Réponses tolérées**
- Autres indicateurs complets et appliqués au cas : durée d'usage moyenne des postes de travail et terminaux d'atelier retirés (cible : au moins six ans en 2031, contre quatre) ; volume stocké par la base du progiciel, copies comprises ; part des critères du RGESN applicables satisfaits par le configurateur-chiffreur ; part des achats informatiques comportant des critères environnementaux.
- Autres actions par axe, si elles s'appuient sur l'annexe 3.5 ; autre cible, si elle est datée et rattachée à la situation de 2028.
- Mention de la distinction entre Green IT et IT for green, si elle est appliquée au cas.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou stratégie réduite à des gestes des utilisateurs (`ET-12`, F14 § 8).
- *Stratégie réduite à une liste d'outils*, sans objectifs, responsables ni indicateurs ; durabilité traitée comme un ajout marginal (F14 § 8).
- *Indicateurs génériques ou incomplets*, sans source, fréquence ou cible (`ET-18`, `JUR-A02`).
- *Chiffre d'étude nationale cité de mémoire, calcul d'émissions tenté ou assujettissement à un cadre de durabilité recherché* : hors sujet (F14 § 8, `JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Numérique responsable | sobriété, Green IT, durée de vie, achats responsables | F14 § 3 et § 5 | notion de cours |
| RGESN, version 2024 | critères d'écoconception, compatibilité avec des équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
| Indicateurs | durée d'usage, mesures du numérique | F14 § 4 | notion de cours |
