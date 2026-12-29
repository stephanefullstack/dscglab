# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 132 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.2, constat, risque, recommandation, priorité, responsable et échéance ; § 3.1 et § 3.2, séparation des tâches, habilitations, revue des droits et piste d'audit ; § 5, note de synthèse d'audit), F11 blockchain et cryptoactifs (§ 1, registre distribué, consensus, distinction avec une base de données ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 0, typologie des risques ; § 1, critères de sécurité ; § 2, ISO/IEC 27001:2022 ; § 3, Zero Trust, gestion des identités et des accès, authentification multifacteur, micro-segmentation, appareils personnels et gestion de flotte mobile, indicateurs d'efficacité ; § 4, continuité ; § 5, menaces), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 3, risques ; § 4, gouvernance et maîtrise de l'IA ; § 5.2, calendrier de l'AI Act), F14 numérique responsable (§ 2, CSRD et ESRS côté SI, rôle de la DSI), F15 RGPD opérationnel (§ 4, protection des données dès la conception ; § 5, prestataires qui traitent des données pour le compte du groupe), F06 connaissances (§ 5, signature électronique et niveaux du règlement eIDAS), `commun/fiches/CSRD_ESRS_omnibus.md` (§ 1, § 2 et § 5), `ue4/fiches/F12_reporting_durabilite_ESRS.md` (§ 7, chaîne de valeur ; § 14, estimations, hypothèses et limites ; § 17, représentation fidèle et caractéristiques qualitatives ; § 19, cohérence des indicateurs dans le temps et erreurs), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 58 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1 point, environ 4 minutes et demie), quelques lignes par item suffisent.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la chaîne du pointage à la paie | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 Un registre distribué des bons d'intervention ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques qui remontent du terrain | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 3,5 |
| 3.4 Une architecture de confiance | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 3,5 |
| 3.5 Des données de durabilité fiables et traçables | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3 |
| **Dossier 3 – Auditer, sécuriser et fiabiliser le système d'information et ses données de durabilité** |  | **13** |

Répartition indicative : connaissances (plan et règles de rédaction d'une note de synthèse ; registre distribué et base centralisée ; quatre types de risques et cartographie ; principes du modèle Zero Trust ; exigences de collecte, de traçabilité et de fiabilité d'un état de durabilité) environ 2 points (la moitié des items 3.1-4 et 3.2-1, les items 3.3-1, 3.4-1 et 3.5-1) ; analyse des annexes et recommandations environ 11 points, soit environ 85 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 58 minutes.

---

### 3.1 – L'audit de la chaîne du pointage à la paie (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'évaluation, ni facteurs de succès d'un audit ; aucun calcul de paie, aucun droit du travail ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit.

**Annexes mobilisées** : annexe 3.1 (chaîne du pointage à la paie, point fort, six constats de Mme ESCALVIN sur un échantillon de 2 000 journées pointées en 2028, demande de la présidente) et annexe 1.1 (11 000 salariés, 9 900 agents, logiciel de planification et de paie d'HORVELIA, deux outils de planification régionaux, troisième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Trois constats choisis, établis par les faits et les chiffres de l'annexe (part de l'échantillon, nombre de comptes, de lignes ou de bulletins), chacun assorti du risque qu'il fait courir (heures payées sans travail, fraude ou complaisance indétectable, erreurs de paie, accès indus aux données des agents, insatisfaction des agents) | 0,5 |
| 2 | Recommandations précises qui traitent la cause et non le symptôme (journal des corrections avec valeur d'origine, auteur, date et motif obligatoire, validation et revue mensuelle ; retrait immédiat des comptes d'anciens chefs d'équipe, retrait automatique au départ et revue périodique des droits ; contrôle des totaux à chaque transfert puis suppression de la ressaisie) | 0,5 |
| 3 | Priorité et échéance justifiées par l'enjeu et la facilité de correction, cohérentes avec le calendrier (mai 2029, comité exécutif de juin 2029, paies des mois suivants) ; la désignation d'un responsable est appréciée, sans être exigée | 0,5 |
| 4 | Plan de la note de synthèse (en-tête et destinataire, contexte et périmètre, appréciation d'ensemble, constats prioritaires, recommandations avec responsable et échéance, suites et décisions attendues) et règles de rédaction (deux pages au plus, conclusion en tête, hiérarchie et non inventaire, faits chiffrés, neutralité, langage accessible, recommandations actionnables, constats validés avec les audités, aucune donnée nominative d'agent) | 0,5 |

Les items 1 à 3 sont acquis pour trois constats quelconques de l'annexe, isolés ou regroupés, dès lors que chacun porte ses cinq rubriques. Un constat sans risque ou sans échéance vaut au plus la moitié de sa part d'item.

**Réponse attendue**

*Le diagnostic de trois constats* (items 1 à 3). Un **diagnostic d'audit** présente, pour chaque faiblesse, le **constat** établi sur des faits vérifiables, le **risque** qu'il fait courir, la **recommandation** qui en traite la cause, la **priorité** et l'**échéance**, avec un responsable (F10 § 1.2 et § 5).

| | Constat (annexe 3.1) | Risque | Recommandation | Priorité, responsable et échéance |
|---|---|---|---|---|
| **D1 – Des heures corrigées sans trace, sans motif et sans revue** (constats 2 et 6) | environ **400** journées de l'échantillon sur 2 000 (**20 %**) corrigées par un chef d'équipe ; **trois corrections sur quatre ajoutent des heures** ; le logiciel ne garde que la dernière valeur : ni heure d'origine, ni auteur, ni date, ni motif ; **aucune revue** ni par les directeurs d'agence ni par le service de la paie, aucun état des corrections | heures payées sans travail effectué, par erreur, complaisance ou fraude, **indétectables** faute de trace ; celui qui corrige n'est contrôlé par personne (séparation des tâches absente) ; impossible de répondre à un agent qui conteste son bulletin | **journal des corrections** dans le logiciel : heure pointée d'origine conservée, auteur, date et **motif obligatoire** choisi dans une liste ; **validation par le directeur d'agence** des corrections qui ajoutent des heures au-delà d'un seuil ; **état mensuel** des corrections par chef d'équipe et par agent, revu par le directeur d'agence avant la paie, et sondage par le service de la paie (F10 § 3.1 et § 3.2) ; demande correspondante à HORVELIA | **priorité 1** (une journée sur cinq corrigée, risque de fraude) ; responsable de la paie, directeurs d'agence, DSI pour les réglages du logiciel ; revue mensuelle à partir d'un export dès la paie de juin 2029 ; journal et motif obligatoire pour la paie de septembre 2029 |
| **D2 – Des droits d'anciens chefs d'équipe toujours actifs** (constat 5) | **90** des **600** comptes autorisés à corriger les heures (**15 %**) appartiennent à des chefs d'équipe partis ou qui ont changé de fonction ; **deux** ont servi après le départ de leur titulaire ; les agences ne signalent pas les départs | corrections faites sous l'identité d'un absent, donc non imputables ; accès indu aux heures, aux plannings et aux éléments de paie des agents, données personnelles que le RGPD impose de protéger (annexe 3.6) | **désactivation immédiate** des 90 comptes et examen des deux utilisations après départ ; **procédure arrivées, mobilités et départs** : le départ ou le changement de fonction enregistré dans la paie déclenche le retrait des droits ; **revue semestrielle** des droits par les directeurs d'agence ; droits limités aux équipes de chaque chef d'équipe | **priorité 1** (correction rapide, risque immédiat) ; DSI et directeurs d'agence ; désactivation en mai 2029 ; procédure en septembre 2029 ; première revue en décembre 2029 |
| **D3 – Un transfert manuel des heures et des bulletins corrigés après coup** (constats 3 et 4) | dans les deux directions régionales dotées de leur propre outil, **export et import** hebdomadaires d'un tableur **retouché à la main** ; environ **1 500 lignes rejetées** en 2028, ressaisies à la main ; **aucun rapprochement** des totaux ; environ **4 000 bulletins sur 132 000 (3 %)** corrigés le mois suivant, **deux sur trois** à la suite d'une erreur d'heures | heures perdues, doublées ou modifiées hors de tout contrôle ; erreurs de paie et réclamations des agents, à rebours de l'objectif « rendre les métiers des agents plus attractifs » ; charge de régularisation pour le service de la paie | **contrôle des totaux** à chaque transfert (nombre de lignes et d'heures exportées et importées), rejets tracés et traités avant la paie, fichier non retouché entre l'export et l'import ; à terme, **suppression de la ressaisie** (liaison automatique ou abandon des outils régionaux, à arbitrer par la direction générale) ; suivi mensuel du taux de bulletins corrigés | **priorité 2** (enjeu limité à deux directions, solution durable plus longue) ; directeurs régionaux concernés, service de la paie, DSI ; contrôle des totaux pour la paie de juillet 2029 ; décision sur la ressaisie fin 2029 |

Points d'appui de la correction :
- la priorité se justifie par l'enjeu et par la facilité de correction : retirer 90 comptes prend quelques jours ; tracer et revoir les corrections touche toutes les paies ; supprimer la ressaisie suppose un projet ;
- le **point fort** (chaque heure payée provient du logiciel) est à reconnaître : le problème n'est pas l'absence d'outil, mais l'absence de trace et de contrôle des modifications ;
- les recommandations ne demandent ni calcul de paie ni analyse du temps de travail : elles portent sur la trace, les droits et les contrôles du SI.

*Le plan et les règles de rédaction de la note de synthèse* (item 4).

**Plan proposé** (deux pages au plus) :
1. **En-tête** : destinataire (Mme FERVALOUX, présidente-directrice générale), émetteur, date, objet (« Audit de la chaîne du pointage à la paie »), diffusion (comité exécutif de juin 2029).
2. **Contexte, objectif et périmètre** (trois lignes) : la paie des 11 000 salariés repose sur les heures pointées ; périmètre : pointage, corrections, transfert depuis les outils régionaux, paie, droits ; méthode : échantillon de 2 000 journées de 2028 dans les seize agences et revue des droits.
3. **Appréciation d'ensemble** (une phrase, en tête) : la chaîne fonctionne, mais une heure payée ne peut pas être prouvée, car ses modifications ne laissent pas de trace et ne sont revues par personne.
4. **Constats prioritaires**, hiérarchisés (trois à cinq), chacun avec son risque et un chiffre clé.
5. **Recommandations et plan d'action** : un tableau (recommandation, priorité, responsable, échéance).
6. **Suites** : décisions attendues du comité exécutif, suivi trimestriel des actions, audit de suivi fin 2029 ; renvoi au rapport détaillé.

**Règles de rédaction** : deux pages au plus ; **la conclusion d'abord** (la présidente lit la première phrase) ; **hiérarchiser** au lieu de recopier les six constats ; des **faits chiffrés** et vérifiables (« 20 % des journées corrigées »), sans adjectifs ; un ton **neutre**, qui vise les dispositifs et non les personnes, **sans nom d'agent ni de chef d'équipe** ; un vocabulaire accessible à un comité exécutif, sans jargon informatique ; des recommandations **actionnables** (un verbe d'action, un responsable, une échéance) ; des constats **validés au préalable avec les audités** ; titres courts et un tableau lisible ; le détail renvoyé au rapport.

**Réponses tolérées**
- Tout autre choix ou regroupement de trois constats (par exemple les pointages acceptés à deux kilomètres du site et le même téléphone utilisé pour deux agents : rayon ajusté à chaque site, téléphone lié à un seul agent, pointage de secours validé par le chef d'équipe), si chaque diagnostic porte ses cinq rubriques et s'appuie sur les chiffres de l'annexe.
- Diagnostic présenté en paragraphes plutôt qu'en tableau, si les cinq rubriques sont identifiables.
- Priorités différentes, si elles sont justifiées.
- Note de synthèse rédigée en partie (premières lignes) en plus de son plan, si le plan et les règles restent identifiables.

**Erreurs fréquentes**
- *Constats recopiés sans risque ni hiérarchie* ; note qui reprend les six constats dans l'ordre de l'annexe (`JUR-T03` analyser et argumenter, ne pas décrire ; `JUR-S07` note de synthèse concise).
- *Recommandations qui traitent le symptôme* (« rappeler les règles aux chefs d'équipe ») sans traiter la cause, ou sans responsable ni échéance (`JUR-T01` contextualiser chaque notion).
- *Démarche d'audit décrite* à la place du diagnostic et du plan demandés (`JUR-T07` répondre à la seule question posée) ; *audit du SI confondu avec l'audit légal* ou calcul de rappels de paie (`ET-34` audit du SI confondu avec l'audit légal).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit et note de synthèse | constat, risque, recommandation, priorité, responsable, échéance ; note bornée, hiérarchisée, adressée à un destinataire | F10 § 1.2 et § 5 | notion de cours |
| Séparation des tâches, habilitations et piste d'audit | validation par une autre personne, revue des droits, journal des modifications | F10 § 3.1 et § 3.2 | notion de cours |
| RGPD | sécurité des données des agents | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.2 – Un registre distribué des bons d'intervention ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, solution centralisée, intégration au SI existant, données personnelles). Limites : ni cryptoactifs ni jetons, ni typologie des applications ; aucun développement de chaîne de blocs ; aucune écriture.

**Annexes mobilisées** : annexe 3.2 (note du directeur commercial, proposition de NODALISSE, solution centralisée du service des systèmes d'information), annexe 3.6 (ISO 22739:2024, RGPD, eIDAS) et annexe 1.1 (portail des clients, progiciel de gestion intégré qui émet les factures).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Registre distribué distingué d'une base centralisée (registre répliqué entre les nœuds de plusieurs participants, mis à jour par consensus, inscriptions horodatées, chaînées, pratiquement inaltérables, sans administrateur unique ; ISO 22739 n'en fixe que le vocabulaire) ; valeur ajoutée appréciée au regard du besoin réel (un seul acteur écrit les bons, les clients lisent ; le portail horodate déjà ; deux contestations par an réglées avec les bons) et de la solution centralisée | 0,5 |
| 2 | Coûts comparés sur une même durée (sur trois ans, environ 310 k€ contre environ 45 k€, face à environ 20 k€ de factures contestées par an) ; deux limites justifiées (nœuds tous exploités par NODALISSE ; intégrité de l'inscription et non vérité du bon ; données personnelles dans un registre inaltérable ; pas de lien avec le PGI qui facture) ; recommandation motivée | 0,5 |

**Réponse attendue**

*Registre distribué et valeur ajoutée* (item 1). Un **registre distribué** est **répliqué entre les nœuds** de plusieurs participants et mis à jour selon une règle de **consensus**, sans administrateur unique : chaque inscription est horodatée et chaînée aux précédentes, donc pratiquement inaltérable ; une **base de données centralisée** est tenue par un administrateur qui peut la corriger, et suppose que ses utilisateurs lui fassent confiance (F11 § 1). ISO 22739:2024 en fixe le **vocabulaire**, sans exigence ni certification (annexe 3.6). La valeur ajoutée se juge au **besoin réel** (F11 § 2.2) :
- **un seul acteur écrit** les bons, CLAIRVESSE ; les trois clients ne font que les lire : la condition première d'un registre distribué, plusieurs acteurs qui écrivent sans se faire confiance, n'est pas remplie ;
- la confiance existe déjà : en 2028, **deux contestations** seulement, d'environ 10 k€ chacune, réglées en un mois avec les bons du portail, qui **horodate déjà** chaque bon et les conserve depuis 2026 ;
- le vrai besoin des clients est de **vérifier eux-mêmes** les prestations facturées, ce qu'un accès en consultation au portail, un journal des modifications et un rapprochement avec les factures satisfont.

*Coûts, limites et recommandation* (item 2).
- **Coûts sur trois ans** : registre, 40 + 3 × 90 = **310 k€** environ ; solution centralisée, 30 + 3 × 5 = **45 k€** environ, soit près de sept fois moins ; à comparer à environ **20 k€** de factures contestées par an, qui ne sont pas perdues.
- **Limites** (deux attendues) :
  - **une décentralisation de façade** : NODALISSE exploiterait elle-même les quatre nœuds sur ses serveurs ; le registre serait de fait centralisé chez un tiers, sans la confiance répartie qui justifie la technologie, et le groupe dépendrait d'une jeune entreprise ;
  - **l'intégrité n'est pas la vérité** : la chaîne garantit qu'un bon n'a pas été modifié après son inscription, non qu'il est juste ; un bon « signé » d'un trait de doigt, avec un nom saisi librement, deviendrait inaltérable même s'il est faux (F11 § 2.3) ;
  - **les données personnelles** : les noms des agents et des chefs d'équipe et l'image de la signature seraient inscrits dans un registre inaltérable partagé avec des tiers, à rebours de la minimisation et de la durée de conservation limitée (annexe 3.6) ;
  - **l'intégration** : sans raccordement au progiciel de gestion intégré qui émet les factures, le registre ne prouve pas que la facture correspond aux bons.

**Recommandation** : **ne pas retenir** le registre de NODALISSE et adopter la **solution centralisée** du service des systèmes d'information, renforcée par la **signature électronique avancée** des bons et l'horodatage (question 3.4) : elle répond au besoin de vérification des clients pour un coût bien moindre. Un registre distribué serait à réexaminer si plusieurs acteurs devaient écrire (par exemple des sous-traitants et les clients qui valident eux-mêmes les bons), si chaque participant exploitait son nœud et si seules des empreintes, sans donnée personnelle, étaient inscrites.

**Réponses tolérées**
- Essai limité à un client, si le candidat le conditionne à des nœuds exploités par les participants, à l'absence de données personnelles inscrites et à une comparaison avec la solution centralisée.
- Coûts comparés sur une autre durée, si le calcul est juste et la durée identique pour les deux solutions.
- Mention, en une phrase, d'un consensus économe en énergie (validation entre membres identifiés, sans calcul intensif) comme point non bloquant.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la vérité des bons inscrits (`ET-08` blockchain confondue avec une base de données distribuée).
- *Avantages sans limites*, « argument commercial » accepté sans examen du besoin (`ET-19` opportunités sans risques).
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* ; développement technique ou jetons — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, grille d'opportunité, limites | nœuds, consensus, inaltérabilité ; plusieurs acteurs qui écrivent sans se faire confiance ; base centralisée ; données saisies, données personnelles, intégration | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques qui remontent du terrain (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (évaluation par probabilité et impact, traitement, apport et limite d'un outil d'apprentissage automatique de détection, contrôle humain) ; `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » (classement, cartographie probabilité × impact, mesure de traitement). Limites : aucune qualification pénale, aucun droit du travail, aucune analyse juridique ; aucun système d'IA classé dans une catégorie de risque ; aucun développement d'apprentissage automatique ; ni analyse d'impact sur l'activité, ni orientation stratégique de l'IA ; l'architecture des accès relève de la question 3.4.

**Annexes mobilisées** : annexe 3.3 (téléphones des agents, groupes de messagerie, capteurs, service d'HORVELIA, appel du samedi 17 mars 2029, outil d'IA, échelle de cotation et zones de la cartographie), annexe 3.6 (RGPD, AI Act) et annexe 1.1 (9 900 agents, application de pointage sur le téléphone personnel, capteurs chez quarante clients pilotes, logiciel de planification et de paie d'HORVELIA, troisième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Quatre types de risques présentés (cybermenace : acte malveillant contre le SI ou ses utilisateurs ; défaillance opérationnelle : panne, erreur, dépendance à un prestataire qui interrompt le service ; risque réglementaire : manquement à une règle applicable, ici le RGPD ou l'AI Act ; risque métier : atteinte à l'activité, aux clients ou à la réputation née de l'usage du SI) ; cartographie expliquée (probabilité et impact cotés de 1 à 4, zones rouge, orange et verte) ; les quatre types couverts par les cinq risques | 0,5 |
| 2 | Premier risque : cause, événement, conséquence, type, position justifiée par l'annexe et mesure de traitement (par exemple la voix imitée qui obtient l'ouverture d'un site : cybermenace, P 3 × I 4, zone rouge) | 0,5 |
| 3 | Deuxième risque, même exigence (par exemple les codes d'alarme et les photographies de clés dans des groupes de messagerie grand public : risque métier, P 4 × I 3, zone rouge) | 0,5 |
| 4 | Troisième risque, même exigence (par exemple la dépendance au service unique d'HORVELIA : défaillance opérationnelle, P 3 × I 4, zone rouge) | 0,5 |
| 5 | Quatrième risque, même exigence (par exemple les téléphones personnels anciens ou partagés : risque réglementaire, P 4 × I 3, zone rouge) | 0,5 |
| 6 | Cinquième risque, même exigence (par exemple les capteurs reliés au réseau interne des clients : cybermenace, P 2 × I 3, zone orange) | 0,5 |
| 7 | Apport de l'outil d'IA apprécié avec les chiffres de l'essai (examen de tous les pointages, douze cas d'heures payées sans travail révélés, environ 150 alertes confirmées) ; une limite justifiée (environ cinq alertes sur six non confirmées ; angle mort des outils régionaux ; « score de fiabilité » inexpliqué et surveillance des agents) et la condition qui en découle (contrôle humain avant toute suite) ; une confusion avec l'IA générative coûte l'item | 0,5 |

Les items 2 à 6 rémunèrent cinq risques, dans n'importe quel ordre, parmi ceux du tableau ou d'autres tirés de l'annexe, dès lors que les quatre types sont représentés. Une position différente d'un niveau est acceptée si elle est justifiée ; un risque sans mesure ou sans position vaut au plus la moitié de l'item.

**Réponse attendue**

*Les quatre types de risques et la cartographie* (item 1). Un risque lié au SI est un événement redouté, défini par sa cause et sa conséquence, apprécié par sa **probabilité** et son **impact** pour le traiter (réduire, éviter, transférer ou accepter). On distingue (F12 § 0 et § 5) :
- la **cybermenace** : un acte malveillant contre le SI ou ses utilisateurs (usurpation d'identité, hameçonnage, intrusion, rançongiciel), aujourd'hui augmenté par l'IA ;
- la **défaillance opérationnelle** : une panne, une erreur ou la défaillance d'un prestataire qui interrompt ou fausse le service ;
- le **risque réglementaire** : un manquement à une règle applicable, ici le RGPD ou l'AI Act (annexe 3.6) ;
- le **risque métier** : une atteinte à l'activité, aux clients, à la réputation ou aux résultats, née de l'usage du SI.
La **cartographie** de l'annexe 3.3 place chaque risque selon sa probabilité et son impact (de 1 à 4) : zone rouge si les deux sont au moins égaux à 3, orange si l'un des deux l'est, verte sinon.

| Risque (cause → événement → conséquence) | Type | Probabilité | Impact | Zone | Mesure de traitement |
|---|---|---|---|---|---|
| **R1 – Une voix imitée obtient l'ouverture d'un site** (item 2) : voix du responsable des services généraux d'un client imitée par un outil d'IA, aucune procédure de vérification → le chef d'équipe d'astreinte fait ouvrir le site le dimanche 18 mars et communique le code d'alarme → ordinateurs portables volés pour environ 60 k€, client qui envisage de partir | cybermenace (usurpation par ingénierie sociale, augmentée par l'IA générative) | 3 : déjà arrivé dans le groupe | 4 : perte possible d'un grand client d'environ 1,2 M€ de chiffre d'affaires par an, sûreté d'un site atteinte | **rouge** | **réduire** : aucune ouverture ni aucun code donnés sur un simple appel ; **contre-appel** au numéro enregistré pour le client, ou validation par le directeur d'agence ; liste des interlocuteurs habilités de chaque client ; sensibilisation des chefs d'équipe d'astreinte aux voix et aux messages imités |
| **R2 – Des codes d'alarme et des clés qui circulent** (item 3) : environ 400 groupes d'une messagerie grand public, dont un sur trois compte d'anciens salariés, où circulent codes d'alarme et photographies de clés → codes accessibles à des personnes qui ne devraient plus les connaître ou à un voleur de téléphone → intrusion chez un client, perte de sa confiance | risque métier (sûreté des sites des clients et confiance) | 4 : l'événement se produit déjà : les codes sont accessibles en continu à d'anciens salariés, et un voleur de téléphone y a eu accès en janvier 2029 | 3 : 25 sites dont les codes ont dû être changés, sûreté de plusieurs sites atteinte | **rouge** | **réduire** : interdire les codes et les photographies de clés dans la messagerie ; codes rangés dans un **coffre numérique** du groupe, consultables nominativement par les seules personnes affectées au site, avec journal des consultations et retrait au départ ; messagerie professionnelle gérée par le groupe pour les équipes ; purge des groupes et des anciens membres |
| **R3 – La planification et la paie arrêtées par la défaillance d'un seul prestataire** (item 4) : planification, pointages et paie sur le seul service d'HORVELIA, sans copie ni procédure de repli → interruption pendant la période de paie, comme le 27 mars 2029 → paie de 11 000 salariés versée en retard, sites mal planifiés | défaillance opérationnelle (dépendance à un prestataire) | 3 : déjà arrivé (dix heures d'interruption) | 4 : paie de tous les salariés interrompue ou retardée | **rouge** | **réduire** : **copie quotidienne** des plannings et des heures pointées chez CLAIRVESSE ; **procédure de fonctionnement dégradé** (plannings consultables hors ligne, calendrier de paie avec une marge, qui alerte qui) ; suivi par le groupe de la disponibilité du service ; exigences à porter auprès de l'éditeur |
| **R4 – Des téléphones personnels anciens ou partagés** (item 5) : environ 3 000 téléphones de plus de six ans sans mise à jour de sécurité, téléphones partagés en famille, application qui reste connectée → planning de l'agent, adresses et horaires des sites accessibles à des tiers ou à un logiciel malveillant → manquement à l'obligation de protéger les données personnelles des agents par des mesures adaptées, informations utiles à une intrusion | risque réglementaire (RGPD : sécurité des données personnelles) | 4 : l'événement se produit déjà : plannings et adresses des sites accessibles en continu à des membres des familles, pour environ 30 % des agents | 3 : atteinte aux données personnelles de nombreux agents et à la sûreté des sites | **rouge** | **réduire** : application protégée par une authentification propre et déconnectée automatiquement, données de l'application cloisonnées et effaçables à distance, version minimale du système exigée ; pour les agents dont le téléphone est trop ancien ou partagé, pointage de secours (borne sur site ou validation par le chef d'équipe) ou téléphone simple fourni (renvoi à la question 3.4) |
| **R5 – Des capteurs branchés sur le réseau interne des clients** (item 6) : capteurs reliés au réseau interne de quinze clients pilotes, jamais mis à jour, comptages transmis en partie en clair → un capteur compromis sert de porte d'entrée dans le réseau du client → atteinte au SI du client, mise en cause de CLAIRVESSE | cybermenace (objets connectés) | 2 : déjà arrivé chez d'autres entreprises de services aux bâtiments, jamais chez CLAIRVESSE (annexe 3.3 C) | 3 : SI de plusieurs clients exposé, confiance atteinte, demande de preuve restée sans réponse | **orange** | **réduire** : capteurs placés sur un **réseau séparé** chez chaque client, qui ne permet que l'envoi des comptages vers la plateforme ; échanges chiffrés ; mises à jour exigées de la jeune entreprise ; réponse écrite au client pilote |
| **R6 – Des heures payées sans travail effectué** (toléré) : pointages acceptés à deux kilomètres du site, même téléphone pour deux agents, corrections sans trace (annexe 3.1) → heures payées à tort → perte financière et iniquité entre agents | risque métier | 3 : douze cas révélés par l'essai dans une seule agence | 2 : perte limitée par agence | **orange** | **réduire** : rayon de pointage ajusté au site, téléphone lié à un seul agent, journal et revue des corrections (question 3.1), outil d'IA sous contrôle humain |

R1 à R4, en zone rouge, sont à traiter sans délai ; R1 et R2 se corrigent en quelques semaines par des règles de travail, R3 et R4 demandent des moyens. Les mesures ne se réduisent pas à des outils : contre-appel, interdiction des codes dans la messagerie, procédure dégradée et sensibilisation sont des mesures organisationnelles et humaines.

*L'outil d'IA de détection des pointages anormaux* (item 7).
- **Apport** : c'est un outil d'**apprentissage automatique** qui apprend le comportement habituel des pointages et signale les écarts ; il **n'est pas** une IA générative, contrairement à l'outil qui a imité la voix du client (F13 § 1). Il examine **tous les pointages**, quand l'auditrice n'a pu examiner qu'un échantillon de 2 000 journées ; lors de l'essai, environ **150 alertes confirmées** et **douze cas d'heures payées sans travail** que personne n'avait vus.
- **Une limite** (au choix) :
  - **les fausses alertes** : environ 750 des 900 alertes, **cinq sur six**, n'étaient pas confirmées (parkings en sous-sol, gares, remplacements) ; généralisées aux seize agences, elles noieraient les directeurs d'agence et jetteraient le soupçon sur des agents de bonne foi : une alerte est une corrélation, non une preuve ;
  - **l'angle mort** : l'outil ne voit pas les heures reprises des deux outils régionaux, précisément les plus exposées aux erreurs (annexe 3.1) ;
  - **le « score de fiabilité »** : une note individuelle inexpliquée, transmise au directeur d'agence, à partir de données de géolocalisation, fait de l'outil un instrument de surveillance des agents ; elle se heurte à la minimisation des données et à l'information des personnes (annexe 3.6) et ne peut fonder aucune décision.
- **Condition** : **contrôle humain** de chaque alerte avant toute suite, pas de score individuel, information des agents, formation des directeurs d'agence à l'outil et à ses limites (maîtrise de l'IA, annexe 3.6 ; F13 § 4).

**Réponses tolérées**
- Autres risques tirés de l'annexe et justifiés : décisions fondées sur le « score de fiabilité » (risque réglementaire ou éthique) ; dépendance à la jeune entreprise pour les capteurs (défaillance opérationnelle).
- Type différent, s'il est argumenté (R2 présenté comme cybermenace, fuite de données confidentielles ; R4 comme cybermenace).
- Traitements présentés selon les quatre options (réduire, éviter, transférer, accepter), si chacun est appliqué au risque ; mention de la cyberassurance comme transfert du risque résiduel de R1.
- Mention d'une analyse d'impact relative à la protection des données pour l'outil d'IA, en principe, sans la conduire.
- Mention, en principe, que la notation des salariés par un système d'IA relèvera des règles applicables aux systèmes à haut risque à partir du 02/12/2027 (F13 § 5.2) : non pénalisée, sans classement attendu.

**Erreurs fréquentes**
- *Typologie récitée sans cartographie ni mesure*, ou risques formulés comme des thèmes (« la sécurité ») plutôt que comme des événements (`JUR-T01` contextualiser chaque notion ; `JUR-T03` analyser et argumenter, ne pas décrire).
- *IA présentée comme infaillible* ou outil recommandé sans limite (`ET-19` opportunités sans risques) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09` IA générative confondue avec l'apprentissage automatique).
- *Appareils personnels réduits à un problème de virus* (`ET-16` BYOD réduit à un problème de virus).
- *Qualification pénale de l'usurpation*, analyse du droit du travail ou système d'IA classé dans une catégorie de risque de l'AI Act — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI, cotation et traitement | cybermenaces, défaillances, risques réglementaires et métiers ; probabilité, impact, options de traitement ; menaces augmentées par l'IA | F12 § 0, § 4 et § 5 | notion de cours |
| Intelligence artificielle | apprentissage automatique et IA générative ; fausses alertes, biais, contrôle humain ; gouvernance | F13 § 1, § 3 et § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, en principe ; aucun système classé | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | sécurité des données des agents, minimisation, information | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.4 – Une architecture de confiance (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre d'architecture, authentification forte, accès conditionnel, segmentation, chiffrement, signature électronique au sens du règlement eIDAS, indicateur d'efficacité). Limites : aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; ni politique de sécurité fondée sur une analyse des risques, ni rôles de sécurité.

**Annexes mobilisées** : annexe 3.4 (architecture actuelle, résumé de la doctrine Zero Trust, demande de M. QUERVANIL), annexe 3.6 (Zero Trust, eIDAS, ISO/IEC 27001:2022, RGPD) et annexe 1.1 (9 900 agents et application de pointage sur le téléphone personnel, portail des clients, capteurs chez quarante clients pilotes, seize agences, troisième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Principes du modèle Zero Trust présentés comme un cadre d'architecture, et non un produit (aucune confiance par défaut liée à la place dans le réseau ; chaque accès authentifié, autorisé selon le besoin et le contexte, contrôlé ; moindre privilège ; zones aux échanges limités ; surveillance continue ; démarche progressive qui complète la défense en profondeur), appliqués à la demande du DSI | 0,5 |
| 2 | Agents : authentification propre à l'application, téléphone enregistré et lié à un seul agent, accès conditionnel (téléphone enregistré, version du système à jour, proximité du site), données de l'application chiffrées et effaçables, pointage de secours ; risque : code à quatre chiffres jamais changé, téléphones partagés, même téléphone pour deux agents | 0,5 |
| 3 | Chefs d'équipe : comptes nominatifs et authentification forte sur les tablettes, fin du compte d'agence, verrouillage et sessions courtes, gestion de flotte (chiffrement, effacement à distance), droits limités à l'équipe ; risque : compte unique au mot de passe connu de tous, session ouverte, corrections non imputables | 0,5 |
| 4 | Portail des clients : comptes nominatifs gérés par un référent du client, deuxième facteur, accès conditionnel (nouvel appareil, consultation massive), revue des comptes ; risque : comptes partagés, simple mot de passe, ancien salarié d'un client qui consulte trois mois | 0,5 |
| 5 | Capteurs : segmentation (réseau séparé du réseau interne du client, qui ne permet que l'envoi des comptages), chiffrement des échanges, identité propre de chaque capteur ; risque : capteurs sur le réseau interne, comptages en clair ; l'extension des zones au réseau des agences est appréciée, sans être exigée | 0,5 |
| 6 | Signature électronique des bons d'intervention : signature avancée au sens du règlement eIDAS (signataire identifié, lien univoque, modification ultérieure détectable), horodatage, bon scellé et non modifiable sans trace ; risque : trait de doigt et nom saisi librement, une quarantaine de bons contestés | 0,5 |
| 7 | Ordre de mise en œuvre justifié (chefs d'équipe et portail d'abord, en lien avec l'audit et les incidents ; capteurs et réseaux ensuite ; agents et signature des bons par une évolution de l'application de pointage) et un indicateur d'efficacité complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les principes du modèle Zero Trust* (item 1). Le **modèle Zero Trust** est un **cadre d'architecture**, et non un produit qu'on achète : il n'accorde **aucune confiance par défaut** à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; **chaque accès** est authentifié, autorisé selon le besoin et selon le **contexte** (identité, état de l'équipement, sensibilité de la ressource), puis contrôlé ; il applique le **moindre privilège**, découpe le système en **zones** aux échanges limités et **surveille en continu** ; il se construit **progressivement** et complète la défense en profondeur sans la remplacer (annexes 3.4 B et 3.6 ; F12 § 3). Il répond à la demande de M. QUERVANIL : aujourd'hui, détenir un code à quatre chiffres, une tablette d'agence ou un capteur branché chez un client suffit pour être cru.

| Situation | Architecture de confiance proposée | Risque traité (annexe 3.4) |
|---|---|---|
| **M1 – Les agents** (item 2) | **authentification** propre à l'application, plus forte que le code actuel (code personnel renouvelé associé au **téléphone enregistré**, facteur de possession, ou déverrouillage biométrique du téléphone) ; **un téléphone lié à un seul agent** ; **accès conditionnel** : pointage accepté depuis le téléphone enregistré, avec une version du système encore mise à jour et à proximité du site ; données de l'application **chiffrées**, cloisonnées et effaçables à distance, déconnexion automatique ; **pointage de secours** pour les téléphones trop anciens ou partagés (borne sur site ou validation par le chef d'équipe), pour ne pas bloquer les agents ; un espace de l'agent dans l'application pour recevoir plannings et consignes, à la place des SMS et des groupes de messagerie | matricule et code à quatre chiffres jamais changé ; téléphones partagés en famille ; même téléphone pour deux agents (annexe 3.1) ; plannings et consignes par SMS ou messagerie grand public |
| **M2 – Les chefs d'équipe** (item 3) | **comptes nominatifs** sur les tablettes, fin du compte unique par agence ; **authentification forte** (deuxième facteur : badge personnel ou code à usage unique) ; verrouillage automatique et **sessions courtes** ; **gestion de flotte mobile** des 600 tablettes (inventaire, chiffrement du stockage, verrouillage et effacement à distance) ; **moindre privilège** : chaque chef d'équipe ne corrige que les heures de son équipe, retrait des droits au départ (question 3.1) | compte unique par agence dont le mot de passe, connu de tous, n'a pas changé depuis 2026 ; session du logiciel de paie ouverte toute la journée : corrections non imputables |
| **M3 – Le portail des clients** (item 4) | **comptes nominatifs** pour chaque salarié du client, gérés par un **référent désigné chez le client**, qui retire les comptes de ses salariés partis ; **deuxième facteur** ; **accès conditionnel** : nouvel appareil, consultation massive ou export inhabituel déclenchent une nouvelle authentification ; chaque compte ne voit que les sites de son client ; revue annuelle des comptes avec chaque client | environ 5 000 comptes protégés par un simple mot de passe et souvent partagés ; ancien salarié d'un client qui a consulté trois mois les bons et les contrôles de son ancien employeur |
| **M4 – Les capteurs** (item 5) | **segmentation** : chez chaque client, les capteurs sont placés sur un **réseau séparé** de son réseau interne, qui ne leur permet que d'envoyer leurs comptages à la plateforme ; **identité propre** de chaque capteur vérifiée par la plateforme ; échanges **chiffrés** ; mises à jour exigées de la jeune entreprise ; prolongement apprécié, non exigé, dans les **agences** : zones séparées pour les postes, les tablettes et l'accès des visiteurs, et accès au progiciel de gestion intégré selon l'identité de l'utilisateur et l'état de son équipement, non selon sa présence dans le réseau | capteurs sur le réseau interne de quinze clients, comptages en partie en clair ; réseau unique dans chaque agence, d'où l'on joint le progiciel de gestion intégré et les serveurs du siège |
| **M5 – La signature électronique des bons d'intervention** (item 6) | **signature électronique avancée** au sens du règlement eIDAS : signataire **identifié** (code reçu sur son téléphone ou compte nominatif du portail, M3), signature liée au bon de manière univoque, **toute modification ultérieure détectable** ; **horodatage électronique** ; bon scellé, puis non modifiable sans trace ; la signature qualifiée, équivalente à une signature manuscrite, n'est pas nécessaire pour un bon courant | trait de doigt enregistré comme une image, nom saisi librement, rien ne relie la signature au signataire ; une quarantaine de bons contestés en 2028 |

*Ordre de mise en œuvre et indicateur* (item 7).
1. **De juin à septembre 2029, M2 et M3** : comptes nominatifs et deuxième facteur pour les chefs d'équipe et le portail ; ils répondent aux constats de l'audit (corrections non imputables) et à l'accès de l'ancien salarié d'un client, et se déploient vite.
2. **Au second semestre 2029, M4** : réseaux séparés pour les capteurs, d'abord chez les quinze clients où ils sont sur le réseau interne, puis zones dans les seize agences.
3. **En 2029-2030, M1 et M5**, par une évolution de l'application de pointage : authentification renforcée, accès conditionnel et signature avancée des bons, avec un pointage de secours pour les téléphones anciens.

La démarche est **progressive**, pilotée par l'ingénieur chargé de la sécurité, et suppose l'adhésion des agents (aucun agent bloqué par un téléphone ancien) et des clients (référents désignés, réseau séparé). Elle s'inscrit dans une démarche de management de la sécurité conforme, en principe, à ISO/IEC 27001:2022, dont les mesures couvrent le contrôle des accès, l'authentification, la cryptographie et la sécurité des réseaux (annexe 3.6), sans démarche de certification.

**Indicateur d'efficacité** (un seul attendu) : **taux de comptes nominatifs protégés par un deuxième facteur** = nombre de comptes actifs des chefs d'équipe et du portail des clients, nominatifs et protégés par un deuxième facteur / nombre total de comptes actifs des chefs d'équipe et du portail ; source : annuaires des comptes du logiciel de planification et de paie et du portail ; fréquence mensuelle ; cible 100 % fin 2029 ; axe processus.

**Réponses tolérées**
- Autre indicateur complet qui mesure l'efficacité d'une mesure : **taux de bons d'intervention signés électroniquement** = nombre de bons signés par une signature électronique avancée / nombre de bons enregistrés ; source : portail des clients ; mensuelle ; cible 90 % fin 2030 ; axe client ; ou **part des clients pilotes dont les capteurs sont sur un réseau séparé** = nombre de clients pilotes dont les capteurs sont isolés de leur réseau interne / 40 ; source : inventaire des capteurs tenu par le service des systèmes d'information ; trimestrielle ; cible 100 % fin 2029 ; axe processus.
- Fourniture de téléphones professionnels simples à tous les agents, si le candidat en mesure la portée et maintient l'accès conditionnel.
- Signature électronique simple pour les bons courants, si le candidat explique sa force probante plus faible et maintient l'horodatage et l'identification du signataire.
- Ordre différent, s'il est justifié par les risques.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* à acheter ou comme une réponse à tous les risques (`JUR-S03` Zero Trust, cadre architectural et non solution logicielle ; `ET-04` Zero Trust présenté comme un produit).
- *Authentification forte confondue avec un mot de passe complexe* (`ET-28` identification, authentification et autorisation confondues) ; *gestion de flotte mobile confondue avec la gestion des données de référence* (`ET-13` MDM sans précision).
- *Mesures sans risque ni indicateur*, ou indicateur incomplet (`JUR-S05` mesures opérationnelles cohérentes ; `ET-18` indicateurs génériques).
- *Paramétrage d'équipements, test technique de sécurité ou démarche de certification* — non attendus (`JUR-T07` répondre à la seule question posée) ; *norme, référentiel et solution confondus* (`JUR-S06` confondre référentiels, normes et solutions techniques).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle Zero Trust | cadre d'architecture, aucune confiance implicite, accès authentifié et autorisé en contexte, zones, défense en profondeur | `zero_trust_anssi` ; F12 § 3 | avis de 2021 |
| Architecture de confiance | authentification multifacteur, accès conditionnel, gestion de flotte mobile, segmentation, chiffrement, appareils personnels, indicateurs d'efficacité | F12 § 3 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; mesures sur les accès, l'authentification, la cryptographie, les réseaux | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Règlement eIDAS | services de confiance ; signature simple, avancée, qualifiée ; horodatage | `eidas_910_2014`, `eidas2` ; F06 § 5 | en vigueur |
| RGPD | sécurité des données des agents et des clients | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Des données de durabilité fiables et traçables (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données ESG ; rôle du SI et de la DSI ; publication volontaire donnée par l'énoncé). Limites : aucun assujettissement à déterminer ; aucun code d'exigence ni point de données des ESRS ; aucun calcul d'émissions ; aucune donnée de santé individuelle ; ni Green IT, ni stratégie SI responsable, ni observations d'un vérificateur.

**Annexes mobilisées** : annexe 3.5 (chiffres publiés pour 2028 et leurs sources, observations de M. PRAVELOT, demande du gestionnaire d'immeubles de bureaux), annexe 3.6 (CSRD et ESRS révisées) et annexe 1.1 (état de durabilité publié volontairement depuis l'exercice 2026, seize agences, 5 800 sites, nombreux tableurs, quatrième objectif de « CLAIRVESSE 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Exigences présentées en principe : un état conforme aux ESRS, même publié volontairement, en respecte les exigences ; collecte (sources identifiées, périmètre complet, définitions communes, chaîne de valeur dans la mesure nécessaire) ; traçabilité (piste du chiffre publié à sa source, corrections tracées, versions figées) ; fiabilité (information pertinente et fidèle, comparable, vérifiable, compréhensible ; indicateurs cohérents dans le temps ; estimations aux hypothèses et limites expliquées) | 0,5 |
| 2 | Application aux données environnementales : eau estimée par une dose fixée en 2026 et non mesurée ; produits comptés par les achats, stocks ignorés ; carburant ressaisi, trois mois estimés dans deux agences ; formules modifiées dans cinq tableurs sur seize ; quatrième objectif du plan impossible à piloter | 0,5 |
| 3 | Application aux données sociales : accidents du travail (410 ou 440 selon l'extraction, chiffre le plus favorable publié sans explication) ; heures de formation prévues et non suivies dans trois agences ; temps partiel calculé de deux façons (dix et six agences) ; données agrégées, sans donnée de santé | 0,5 |
| 4 | Application à la demande du grand client : CLAIRVESSE dans sa chaîne de valeur ; données par site et par trimestre impossibles à fournir quand tout est suivi par agence ; méthode à expliquer et cohérente avec les chiffres publiés par le groupe ; données limitées aux sites du client | 0,5 |
| 5 | Trois mesures relevant du SI, chacune rattachée à un constat (collecte automatisée à la source et rattachée aux sites dans une base unique ; piste d'audit et contrôles automatiques ; fiche de définition et de méthode de chaque indicateur, restitution par site au client) | 0,5 |
| 6 | Rôle de la DSI précisé : architecte de la chaîne de collecte, garante de la qualité, de la sécurité et de la traçabilité des données ; responsabilité du contenu et des méthodes laissée à la RSE et aux propriétaires des données sources (paie, achats) ; DSI associée à la RSE dès maintenant | 0,5 |

**Réponse attendue**

*Les exigences* (item 1). Le groupe **publie volontairement** un état de durabilité **conforme aux ESRS** (fait donné, aucun assujettissement à déterminer) : se dire conforme, c'est en respecter les exigences. Les **ESRS** sont des **normes de publication** : normes transversales et normes thématiques environnementales (notamment le climat pour le carburant, l'eau, la pollution pour les produits chimiques), sociales (le personnel de l'entreprise pour les accidents du travail, la formation et le temps partiel) et de gouvernance ; l'état repose sur la **double matérialité** et couvre la **chaîne de valeur** dans la mesure nécessaire (annexe 3.6 ; fiche commune § 1, § 2 et § 5 ; `ue4/fiches/F12` § 7). Pour le SI, trois exigences en découlent :
- **collecte** : chaque donnée a une **source identifiée**, une **définition commune** à toutes les entités et une **méthode stable** ; le périmètre est **complet** (seize agences, douze mois) ;
- **traçabilité** : on peut **remonter de chaque chiffre publié à ses sources** (achats, relevés, extractions de la paie) et savoir **qui a corrigé quoi et pourquoi** : c'est la piste d'audit des données de durabilité (F10 § 3.2) ;
- **fiabilité** : l'information est **pertinente** et **fidèle** (complète, neutre, précise), **comparable** (même définition partout et d'une année à l'autre), **vérifiable** et **compréhensible** ; une **estimation** est admise si ses principales hypothèses et ses limites sont expliquées (`ue4/fiches/F12` § 14, § 17 et § 19).

*Les données environnementales* (item 2).
- **Eau** : elle n'est pas mesurée, mais **estimée** à partir des achats de produits et d'une dose d'eau par litre fixée en 2026 ; l'estimation est admissible si elle est expliquée, mais elle ne suit pas l'usage réel : une baisse de l'eau consommée sur les sites ne se verrait pas, alors que réduire l'usage de l'eau est un objectif du plan « CLAIRVESSE 2032 » ;
- **produits chimiques** : les **achats** ne sont pas la **consommation** (stocks des agences ignorés) : chiffre inexact et non comparable d'une année à l'autre ;
- **carburant des 900 véhicules** : relevés reçus par courriel puis **ressaisis** ; deux agences ont **oublié trois mois**, remplacés par une estimation non documentée : périmètre incomplet ;
- **tableurs** : formules modifiées ou remplacées par des valeurs dans **cinq tableurs sur seize**, aucune piste du chiffre à sa source : aucun chiffre n'est vérifiable.

*Les données sociales* (item 3).
- **Accidents du travail** : **410** selon l'extraction de janvier, **440** selon celle de mars, soit un écart de 30 ; le chiffre le plus favorable a été publié **sans explication** : l'information n'est ni neutre ni vérifiable ; il faut une **date d'arrêté** de l'extraction et une règle écrite pour les accidents déclarés tardivement ;
- **heures de formation** : trois agences comptent les heures **prévues** et non les heures **suivies** : définition hétérogène, chiffre surévalué ;
- **temps partiel** : **72 %** publiés, mais calculés **au 31 décembre** dans dix agences et **en moyenne annuelle** dans six : le chiffre mélange deux définitions et n'est pas comparable ;
- ces données restent **agrégées** : aucune donnée de santé individuelle n'a à figurer dans l'état ni dans la chaîne de collecte.

*La demande du grand client* (item 4). Le gestionnaire d'immeubles inclut CLAIRVESSE dans sa **chaîne de valeur** : il lui faut des données **par site** (120 sites) et **par trimestre**, avec leur **méthode**. Le groupe ne peut pas répondre, puisque l'eau et les produits ne sont connus que **par agence** : il faut rattacher les consommations aux sites (produits livrés ou dosés sur chaque site). La réponse doit être **cohérente** avec les chiffres publiés par le groupe (mêmes définitions, même méthode d'estimation, expliquée), limitée aux **sites de ce client** et transmise par un canal sécurisé ; une estimation est acceptable si ses hypothèses sont données. Y répondre fiabilise aussi le pilotage de l'objectif de réduction de l'eau et des produits.

*Trois mesures relevant du SI* (item 5).

| Mesure | Contenu | Constats traités |
|---|---|---|
| **M1 – Une collecte automatisée, à la source et par site** | une **base unique des données de durabilité** remplace les seize tableurs ; elle est alimentée automatiquement par le progiciel de gestion intégré (achats et livraisons de produits **rattachées au site**), par l'import des relevés des cartes de carburant et par une **extraction de la paie unique, arrêtée à une date fixe** | ressaisies, tableurs envoyés par courriel, mois oubliés, consommations connues par agence seulement, écart entre deux extractions |
| **M2 – Une piste d'audit et des contrôles automatiques** | chaque chiffre publié est relié à ses sources (fichier, extraction, date, version) ; **journal** des corrections (qui, quand, pourquoi) ; calculs verrouillés ; extractions figées et conservées ; **contrôles** de complétude (seize agences, douze mois), de cohérence (carburant par véhicule, eau par litre de produit) et d'écart entre deux extractions, expliqué avant publication | formules modifiées à la main, chiffres impossibles à rapprocher de leurs sources, 410 ou 440 accidents |
| **M3 – Une fiche de définition et de méthode par indicateur** | pour chaque indicateur : définition (heures suivies ; temps partiel au 31 décembre), périmètre, source, méthode d'estimation et ses limites, propriétaire, fréquence ; restitution **par site** au client, dans le portail des clients, limitée à ses sites et accompagnée de la méthode | définitions hétérogènes (formation, temps partiel), estimation de l'eau non expliquée, demande du client |

*Le rôle de la DSI* (item 6). La DSI devient **architecte de la chaîne de collecte**, des sources à la restitution, et **garante de la qualité, de la sécurité et de la traçabilité** des données (F14 § 2) ; la **RSE** reste **propriétaire des indicateurs et des méthodes**, et les services de la **paie** et des **achats** répondent de leurs données sources. La DSI est associée **dès maintenant**, alors qu'elle n'a jamais été consultée et que les tableurs sont sur le poste du responsable de la RSE ; un calendrier de collecte trimestriel, compatible avec la demande du client et la publication annuelle, est fixé avec elle. Les deux personnes de la RSE qui consacrent huit semaines par an à recopier des tableurs pourront se consacrer à l'analyse.

**Réponses tolérées**
- Mention des informations supplémentaires qu'un groupe peut fournir à la demande d'un utilisateur précis, signalées comme telles, en principe.
- Autres mesures pertinentes rattachées à un constat : contrôle des données de durabilité par une personne indépendante de leur production ; formation des correspondants des agences ; outil de reporting choisi avec la DSI et alimenté par la base unique.
- Vocabulaire des ESRS de 2023 (« double importance », « déclaration relative à la durabilité ») accepté.

**Erreurs fréquentes**
- *CSRD réduite à un rapport annuel*, ou rôle de la DSI confondu avec celui d'un vérificateur (`ET-17` CSRD réduite à un rapport annuel).
- *Détermination de l'assujettissement*, codes d'exigences ou points de données des ESRS, calcul d'émissions — non attendus (`JUR-T07` répondre à la seule question posée) ; statut réglementaire affirmé sans renvoi à l'annexe datée (`ET-41` statut réglementaire affirmé sans date).
- *Mesures limitées à l'achat d'un outil de reporting*, sans collecte à la source, piste d'audit ni définitions (`JUR-T01` contextualiser chaque notion) ; Green IT ou empreinte du SI traités à la place des données de l'état de durabilité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | cadre de l'état de durabilité ; publication volontaire donnée par l'énoncé, aucun assujettissement à déterminer | `csrd`, `csrd_omnibus` ; fiche commune § 3 et § 5 | en vigueur ; directive (UE) 2026/470 non transposée en France |
| ESRS révisées | normes transversales et thématiques ; double matérialité ; chaîne de valeur ; représentation fidèle, comparabilité, vérifiabilité ; estimations expliquées ; cohérence dans le temps | `esrs_2026` ; fiche commune § 2 ; `ue4/fiches/F12` § 7, § 14, § 17 et § 19 | applicable aux exercices ouverts à compter du 01/01/2027 |
| Rôle de la DSI dans les données de durabilité | architecte de la collecte, garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |
| Piste d'audit | remonter du chiffre publié à la source, corrections tracées | F10 § 3.2 | notion de cours |
