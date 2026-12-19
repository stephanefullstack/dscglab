# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 102 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.2, démarche, rapport et traitement des risques ; § 2, contrôles applicatifs et contrôles des interfaces ; § 3.1, séparation des tâches ; § 3.2, piste d'audit ; § 5, note de synthèse d'audit), F11 blockchain et cryptoactifs (§ 1, consensus et énergie ; § 2.1, jetons non fongibles ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.2, ce que MiCA ne régit pas ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 1, CID et acteurs ; § 2, ISO/IEC 27001:2022 ; § 3, Zero Trust, gestion des accès, authentification multifacteur, micro-segmentation), F13 intelligence artificielle (§ 3, risques ; § 4, gouvernance et maîtrise de l'IA ; § 5.2, calendrier de l'AI Act), F14 numérique responsable (§ 1, empreinte et fabrication des équipements ; § 2, loi REEN et RGESN ; § 3, Green IT et sobriété ; § 5, cloud et centres de données), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 2, registre ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1 point, environ 4 minutes et demie), quelques lignes par rubrique suffisent.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La note de synthèse de l'audit flash | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 Des forfaits saison en jetons ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques des installations connectées et du projet de caméras | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA | 2,5 |
| 3.4 Fiabiliser la chaîne des recettes des forfaits | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 1,5 |
| 3.5 La gouvernance et l'architecture de confiance des systèmes critiques | `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ; `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 3,5 |
| 3.6 Un système d'information responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (note de synthèse et rapport d'audit, jeton non fongible, dimensions d'un risque, fiabilisation, système critique, architecture de confiance et modèle Zero Trust, stratégie du SI responsable, loi REEN et RGESN) environ 2 points (la moitié des items 3.1-1, 3.2-1, 3.3-1, 3.4-1, 3.5 a-1, 3.5 b-1, 3.6 a-1 et 3.6 a-3) ; analyse des annexes et recommandations environ 12 points, soit environ 86 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La note de synthèse de l'audit flash (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, responsable, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'audit, ni facteurs de succès, ni diagnostic en tableau ; aucune réglementation technique des remontées mécaniques ; aucun audit légal.

**Annexes mobilisées** : annexe 3.1 (mission, huit constats, appréciation de l'auditrice) et annexe 1.1 (deux stations et 50 remontées, logiciel de gestion de la maintenance, troisième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Note de synthèse définie (document court, hiérarchisé, adressé à un décideur, qui donne l'appréciation d'ensemble, les constats majeurs, leurs risques et les recommandations priorisées) et distinguée du rapport d'audit (exhaustif, détaillé, preuves et constats complets) ; note adressée au directeur général, objet, appréciation d'ensemble qui reconnaît les points forts (planification, fiches de visite), vingt lignes au plus | 0,5 |
| 2 | Constats majeurs choisis et regroupés, et non recopiés un à un (traçabilité : comptes partagés, contrôles quotidiens ressaisis en retard et carnets perdus, historique incomplet ; préventif en retard sans suivi ; stock hors logiciel ; logiciel sans correctif), chacun avec son risque (preuve impossible en cas d'accident ou de litige, défaut non détecté, arrêt d'une remontée en pleine saison, faille exploitable) | 0,5 |
| 3 | Recommandations précises et hiérarchisées (priorité 1 avant l'ouverture du 16 décembre 2028 : comptes nominatifs, contrôles quotidiens saisis le jour même, historique des trois télésièges reconstitué, état des retards revu chaque semaine ; priorité 2 : stock dans le logiciel, mise à jour du logiciel à l'intersaison) | 0,5 |
| 4 | Responsable et échéance pour chaque recommandation, cohérents avec le calendrier (comité du 4 décembre, ouverture le 16 décembre, intersaison 2029) ; responsabilité partagée entre l'exploitation et la DSI ; suite donnée (plan d'action, suivi) | 0,5 |

**Réponse attendue**

*Note de synthèse et rapport d'audit* (item 1). La **note de synthèse d'audit** est un document court, adressé au décideur qui a commandé l'audit, qui donne l'appréciation d'ensemble, les constats majeurs et leurs risques, et des recommandations hiérarchisées assorties d'un responsable et d'une échéance, pour lui permettre de décider. Le **rapport d'audit** est le document complet : il présente le périmètre, la méthode, tous les constats et leurs preuves, et sert de base au plan d'action (F10 § 1.2 et § 5).

La note regroupe les huit constats en trois ensembles, du plus grave au moins urgent, et ne s'attarde pas sur la méthode. Elle reconnaît les points forts (constats 1 et 2) : ils montrent que la faiblesse n'est pas la préparation de la maintenance, mais la **trace** de son exécution. Le critère de priorité est l'ouverture de la saison : ce qui peut se corriger en deux semaines est en priorité 1.

<!-- note -->
Au directeur général – Synthèse de l'audit flash de la maintenance des remontées
Appréciation : maintenance bien préparée (plan annuel complet de 6 000 opérations,
fiches de visite à jour), mais exécution mal tracée : ce qui a été fait, par qui et
quand ne se prouve pas toujours, à deux semaines de l'ouverture.
1. Priorité 1 – Traçabilité : 3 comptes pour 30 techniciens, mots de passe affichés ;
contrôles quotidiens sur papier, un tiers ressaisis après dix jours, 3 carnets perdus ;
inspections de 3 télésièges absentes. Risque : aucune preuve en cas d'accident ou de
litige, anomalie non suivie. Recommandations : comptes nominatifs, contrôles saisis le
jour même, historique reconstitué. Exploitation et DSI ; avant le 16 décembre 2028.
2. Priorité 1 – Préventif en retard : 20 % des opérations, la moitié de plus d'un mois,
sans suivi. Risque : défaut non détecté, arrêt en pleine saison. Recommandation : état
des retards revu chaque semaine, retards critiques arbitrés par le directeur de
l'exploitation. Responsable de la maintenance ; dès décembre 2028.
3. Priorité 2 – Stock hors logiciel (télésiège arrêté deux jours en janvier 2028) et
logiciel de 2021 sans correctif depuis janvier 2026. Risque : arrêts prolongés, faille
exploitable. Recommandations : stock et pièces dans le logiciel ; mise à jour pendant
l'intersaison 2029, sous un responsable désigné. Exploitation et DSI ; mai 2029.
Suite : plan d'action validé le 4 décembre, suivi chaque mois en comité de direction.
<!-- /note -->

Points d'appui de la correction :
- la priorité 1 se justifie par la **sécurité des personnes transportées** et par l'**imputabilité** : sans compte nominatif ni contrôle saisi à temps, ALTEVANE Montagne ne peut pas démontrer que les contrôles ont été faits (critère de traçabilité de la sécurité de l'information, F12 § 1) ;
- les comptes partagés et le logiciel sans correctif relèvent aussi de la DSI : la note doit faire apparaître que la responsabilité du logiciel n'est attribuée à personne (constat 8), ce qui explique les autres faiblesses ;
- la saisie le jour même suppose un moyen simple (tablette ou poste dans chaque gare de départ), sans projet lourd avant la saison.

**Réponses tolérées**
- Autre regroupement (par exemple : preuve et traçabilité ; disponibilité des installations ; obsolescence du logiciel), si chaque ensemble porte un risque, une recommandation, un responsable et une échéance.
- Stock des pièces classé en priorité 1, au vu de l'arrêt de janvier 2028 pendant les vacances, si la priorité est justifiée.
- Note présentée en paragraphes plutôt qu'en liste numérotée, si elle reste dans les vingt lignes et hiérarchisée.
- Recommandation de faire signer les contrôles quotidiens par le conducteur et un chef d'atelier en attendant la saisie électronique.

**Erreurs fréquentes**
- *Liste des huit constats recopiés sans hiérarchie* ni regroupement, ou note qui dépasse les vingt lignes (`JUR-T03`, `JUR-S07`).
- *Recommandations sans responsable ni échéance*, ou échéances incompatibles avec l'ouverture de la saison (`JUR-T01`).
- *Points forts oubliés* : une note d'audit équilibrée reconnaît ce qui fonctionne.
- *Démarche ou méthodologie d'audit décrite* à la place de la note (`JUR-T07`) ; *audit légal* ou réglementation technique des remontées invoqués (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Note de synthèse d'audit | appréciation, constats prioritaires, risque, recommandation, responsable, échéance, suite | F10 § 1.2 et § 5 | notion de cours |
| Traçabilité | imputabilité des actions, quatrième critère de la sécurité avec la confidentialité, l'intégrité et la disponibilité | F12 § 1 | notion de cours |

---

### 3.2 – Des forfaits saison en jetons ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, solution centralisée possible, intégration au SI existant, consommation d'énergie selon le mode de validation). Limites : ni offre de cryptoactifs ni règlement MiCA à développer, ni typologie des applications, ni fonctionnement d'un registre distribué ; aucun jeton à classer dans une catégorie juridique ; aucune règle fiscale ni des comptes ; aucun développement de chaîne de blocs.

**Annexes mobilisées** : annexe 3.2 (proposition de TRAZÉLIS, note du directeur commercial et marketing), annexe 3.7 (ISO 22739:2024, MiCA, RGPD) et annexe 1.1 (420 bornes à puce, logiciel de billetterie de 2014, quatrième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Jeton non fongible défini (jeton unique, non interchangeable, inscrit sur une chaîne de blocs, qui représente un droit ou un objet et peut être transféré ; vocabulaire normalisé par ISO 22739, qui n'est pas une norme d'exigences) ; valeur ajoutée appréciée au regard du besoin réel (revente encadrée et tracée de 9 000 forfaits saison, environ 150 forfaits détournés, image) et de la solution centralisée possible (bourse de revente dans le site et la billetterie existants) | 0,5 |
| 2 | Coûts (150 k€ puis 60 k€ par an pour environ 40 k€ de commissions annoncées ; frais de transaction des skieurs) et limites (photo du titulaire, bornes et billetterie à relier, portefeuille numérique, données personnelles sur une chaîne publique inaltérable, énergie selon le mode de validation non précisé et multiplication des jetons « souvenirs », dépendance envers une jeune pousse) ; conclusion motivée (projet à ne pas retenir en l'état, besoin traité autrement) | 0,5 |

**Réponse attendue**

*Le jeton non fongible et la valeur ajoutée* (item 1). Un **jeton non fongible** est un jeton numérique **unique**, qui ne peut pas être remplacé par un autre jeton équivalent, inscrit sur une chaîne de blocs : il représente un droit ou un objet (ici un forfait saison nominatif) et peut être transféré d'un détenteur à un autre, chaque transfert étant enregistré de façon pratiquement inaltérable (F11 § 1 et § 2.1). La norme ISO 22739:2024 en fixe le vocabulaire ; elle n'impose aucune exigence (annexe 3.7). La valeur ajoutée se juge au **besoin réel** (grille d'opportunité, F11 § 2.2) :
- le projet répond à un usage qui existe déjà hors de la société : environ 150 forfaits saison utilisés par d'autres que leur titulaire ; une revente encadrée, tracée et rémunérée (commission de 10 %) ferait entrer ce marché parallèle dans le circuit de la société ; il donne aussi une image innovante auprès des jeunes skieurs ;
- mais un seul acteur, ALTEVANE Montagne, émet et contrôle les forfaits, et c'est un tiers de confiance accepté par tous les skieurs : rien n'exige un registre partagé entre des acteurs qui ne se font pas confiance. Une **bourse de revente** proposée dans le site et l'application actuels, qui réaffecte le forfait au nouveau titulaire dans le logiciel de billetterie, atteindrait le même but sans chaîne de blocs.

*Coûts, limites et conclusion* (item 2).
- **Coûts** : 150 k€ de mise en place puis 60 k€ par an, pour environ 40 k€ de commissions annoncées par TRAZÉLIS elle-même : le projet ne couvre pas son abonnement, sans compter l'adaptation du logiciel de billetterie ; les frais de transaction, refacturés aux skieurs à chaque revente et à chaque jeton émis, renchérissent le service.
- **Intégration** : les 420 bornes ne lisent que des cartes à puce ; le jeton resterait rattaché à une carte et le logiciel de billetterie de 2014 devrait être relié à la chaîne de blocs, ce que son éditeur n'a jamais fait.
- **Contrôle du titulaire** : la photo, comparée à l'œil par les agents, devrait changer à chaque revente ; l'inscrire, ou inscrire le nom, sur une chaîne de blocs publique et inaltérable exposerait des données personnelles à tous, sans durée de conservation possible, contrairement au RGPD (annexe 3.7 ; F11 § 2.3) : seule une empreinte pourrait y figurer, la photo restant dans la billetterie.
- **Usages** : beaucoup de clients (familles, skieurs âgés) n'ouvriront pas de portefeuille numérique ; la perte du téléphone ou de la clé du portefeuille pose la question du service après-vente.
- **Énergie et sobriété** : la consommation dépend du mode de validation, non précisé ; une validation par preuve de travail serait très consommatrice, une preuve d'enjeu bien moins (F11 § 1). Surtout, un jeton « souvenir » chaque soir pour chaque skieur multiplie les transactions, les données et les notifications sans besoin réel, à rebours du quatrième objectif.
- **Dépendance** : une jeune pousse créée en 2026 porterait la place de marché et l'historique des forfaits.

**Conclusion** : la chaîne de blocs n'apporte ici ni confiance supplémentaire ni gain qui justifie ses coûts et ses risques : je recommande de **ne pas retenir le projet en l'état**. Le besoin réel, une revente encadrée des forfaits saison, peut être étudié dans le site et la billetterie existants ; les « souvenirs numériques » sont à abandonner au nom de la sobriété.

**Réponses tolérées**
- Conclusion favorable à un essai limité (quelques centaines de forfaits, sans jeton « souvenir », chaîne validée par preuve d'enjeu, aucune donnée personnelle inscrite), si les coûts et les limites sont discutés.
- Mention, en une phrase, de ce que le règlement MiCA ne régit pas les cryptoactifs uniques et non fongibles (annexe 3.7), sans classer le jeton.
- Analyse présentée en tableau (valeur ajoutée, coûts, limites, conclusion).

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme nécessaire sans examen d'une solution centralisée (`ET-08`).
- *Avantages sans limites* ou énergie oubliée alors que le directeur commercial la demande (`ET-19`).
- *Jeton classé dans une catégorie juridique*, analyse du règlement sur les cryptoactifs, règle fiscale ou des comptes — non attendus (`JUR-T07`).
- *ISO 22739 présentée comme une norme d'exigences* ou permettant une reconnaissance formelle.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Jetons non fongibles, grille d'opportunité, limites | unicité, transfert, tiers de confiance, solution centralisée, énergie, données personnelles sur un registre inaltérable | F11 § 1, § 2.1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| MiCA | cryptoactifs uniques et non fongibles hors de son champ, en principe | `mica` ; F11 § 3.2 | applicable depuis le 30/12/2024 |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques des installations connectées et du projet de caméras (2,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (identification, évaluation par probabilité et gravité, traitement : réduire, éviter, transférer, accepter). Limites : ni typologie seule, ni analyse d'impact, ni règlement sur la résilience du secteur financier, ni règlement sur la cyber-résilience des produits ; aucune reconnaissance des personnes ; aucun droit de la vidéoprotection ; aucun test technique de sécurité ; l'architecture du réseau relève de la question 3.5.

**Annexes mobilisées** : annexe 3.3 (note du chef d'équipe des automaticiens, projet de caméras, échelle d'évaluation), annexe 3.7 (RGPD, AI Act) et annexe 1.1 (900 enneigeurs, logiciel de supervision fourni par l'intégrateur, 130 écrans, troisième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Dimensions définies (réglementaire : manquement à une règle applicable ; éthique : atteinte aux personnes, à leur autonomie ou à leur confiance, au-delà de ce que la règle impose ; technologique : défaillance, obsolescence, intrusion ou dépendance d'un système) ; risque formulé comme un événement redouté, avec sa cause et sa conséquence ; échelle appliquée correctement (niveau = probabilité × gravité) ; les trois dimensions couvertes par les quatre risques | 0,5 |
| 2 | Premier risque identifié, dimension, évaluation justifiée par l'annexe et traitement organisationnel (par exemple l'accès permanent du constructeur : technologique, 3 × 4 = 12, critique) | 0,5 |
| 3 | Deuxième risque, même exigence (par exemple les postes de supervision sans correctif : technologique, 3 × 3 = 9, élevé) | 0,5 |
| 4 | Troisième risque, même exigence (par exemple les images conservées sans durée ni information : réglementaire, 4 × 3 = 12, critique) | 0,5 |
| 5 | Quatrième risque, même exigence (par exemple un temps d'attente faux affiché aux skieurs : éthique, 4 × 2 = 8, élevé ; ou la dépendance envers un seul intégrateur : technologique, 3 × 3 = 9) | 0,5 |

Les items 2 à 5 rémunèrent quatre risques, dans n'importe quel ordre, parmi les cinq ci-dessous ou d'autres tirés de l'annexe. Une évaluation différente d'un niveau est acceptée si elle est justifiée ; un risque sans traitement ou sans évaluation vaut au plus la moitié de l'item.

**Réponse attendue**

*Les trois dimensions* (item 1). Un risque lié au SI est un événement redouté, défini par sa cause, sa probabilité et sa gravité. Il est **réglementaire** quand il naît d'un manquement à une règle applicable (ici le RGPD) ; **éthique** quand il touche les personnes, leur autonomie ou leur confiance au-delà de ce que la règle impose (information loyale, surveillance ressentie, décision fondée sur une IA présentée comme infaillible) ; **technologique** quand il tient à la défaillance, à l'obsolescence, à l'intrusion ou à la dépendance d'un système. Un même risque peut avoir plusieurs dimensions : on retient la principale. L'échelle de l'annexe 3.3 multiplie la probabilité et la gravité.

| Risque (cause → événement → conséquence) | Dimension | Probabilité | Gravité | Niveau | Traitement organisationnel |
|---|---|---|---|---|---|
| **R1 – Accès permanent du constructeur** : accès ouvert jour et nuit aux automates de 20 remontées, identifiant unique inchangé depuis 2019, connu de tous les techniciens de CORVAZIN → modification non annoncée ou intrusion par un identifiant divulgué → arrêt ou fonctionnement anormal d'une remontée (item 2) | technologique | 3 : une modification non annoncée est probable, personne ne sait quand le constructeur se connecte | 4 : les automates commandent des installations qui transportent des personnes | **12, critique** | **réduire** : accès ouvert seulement à la demande, après accord de l'exploitation et information des automaticiens, pour une durée limitée ; compte rendu des modifications remis après chaque intervention ; engagement écrit de CORVAZIN dans son contrat (l'authentification des accès à distance relève de la question 3.5) |
| **R2 – Postes de supervision sans correctif** : système d'exploitation non corrigé depuis 2020, postes utilisés aussi pour la messagerie et les clés USB → infection par un logiciel malveillant → arrêt de la production de neige avant l'ouverture ou un week-end (item 3) | technologique | 3 : postes exposés chaque jour par la messagerie et les clés USB | 3 : arrêt d'un secteur, pistes non ouvertes un jour de pointe | **9, élevé** | **réduire** en attendant la version de 2030 : postes réservés à la supervision (ni messagerie ni clé USB), sauvegarde de leur configuration, procédure de production en mode manuel ; date de remplacement fixée avec FRIMAZEL ; le cloisonnement du réseau relève de la question 3.5 |
| **R3 – Dépendance envers un seul intégrateur** : paramétrage des 900 enneigeurs connu du seul technicien de FRIMAZEL, sans document → indisponibilité de ce technicien → production arrêtée (déjà trois nuits en novembre 2027) | technologique | 3 : l'événement s'est produit en novembre 2027 | 3 : pistes non enneigées un jour de pointe, surtout à Combrelaz | **9, élevé** | **réduire** : documentation du paramétrage remise à ALTEVANE Montagne, formation de deux automaticiens, délai d'intervention et suppléance du technicien inscrits au contrat ; **transférer** une partie du risque par ces engagements |
| **R4 – Images conservées sans durée ni information** : images des skieurs, où une personne peut être reconnue même si le logiciel ne la reconnaît pas, gardées « au cas où » chez le fournisseur, sans information des skieurs ni avis du délégué → manquement aux principes du RGPD (finalité, minimisation, durée limitée, information, protection dès la conception) → mise en cause par l'autorité de contrôle ou par les skieurs (item 4) | réglementaire | 4 : le projet, tel qu'il est conçu, ne respecte pas ces principes dès sa mise en service (3, soit 3 × 3 = 9, élevé, est accepté si l'événement retenu est la mise en cause de la société) | 3 : atteinte aux données personnelles et à la confiance | **12, critique** | **réduire, voire éviter** : ne conserver que les comptages, les images étant supprimées aussitôt après le comptage ou floutées ; si une conservation est justifiée, durée courte fixée ; information des skieurs aux départs et dans l'application ; avis du délégué à la protection des données avant le lancement ; inscription au registre ; contrat avec le fournisseur sur la localisation, la réutilisation interdite des images et leur suppression |
| **R5 – Temps d'attente faux affiché aux skieurs** : comptage par IA qui se trompe sous la neige et à contre-jour (cinq minutes affichées pour vingt minutes réelles) → skieurs envoyés vers des files pleines par une information présentée comme exacte → files mal réparties, défiance, sentiment d'être surveillé sans le savoir (item 5) | éthique | 4 : l'erreur se reproduira chaque jour de neige ou de contre-jour | 2 : gêne et réclamations, sans atteinte à la sécurité | **8, élevé** | **réduire** : afficher une estimation en fourchette, signalée comme produite automatiquement ; contrôle humain par les agents des remontées, qui peuvent corriger ou masquer l'affichage ; nouvel essai par mauvais temps avant la généralisation ; formation des agents (maîtrise de l'IA, annexe 3.7) ; information des skieurs sur le dispositif |

Le traitement de R1 et R4, critiques, est à engager avant l'ouverture de la saison ; R4 conditionne le lancement du projet de caméras. L'IA de comptage n'est **pas infaillible** : elle reste une aide à l'information, sous contrôle humain (F13 § 3 et § 4).

**Réponses tolérées**
- Autres risques tirés de l'annexe et justifiés : par exemple la réutilisation des images par le fournisseur pour entraîner son logiciel (réglementaire ou éthique) ; la saturation du réseau des stations par les flux vidéo (technologique) ; l'absence de maîtrise de l'IA par les agents (réglementaire, annexe 3.7).
- Dimension différente, si elle est argumentée (par exemple R4 présenté comme éthique, la surveillance des skieurs, avec sa dimension réglementaire mentionnée).
- Pour R1, comptes nominatifs et enregistrement des connexions cités en renvoi à la question 3.5, sans pénalité ni double rémunération.
- Traitements présentés selon les quatre options (réduire, éviter, transférer, accepter), si chacun est appliqué au risque.

**Erreurs fréquentes**
- *Typologie récitée sans application* ni évaluation, ou risques sans cause ni conséquence (`JUR-T01`, `JUR-T03`).
- *IA de comptage présentée comme fiable par principe* (`ET-19`).
- *Reconnaissance des personnes ou droit de la vidéoprotection développés* ; *analyse d'impact rédigée* ; *test technique de sécurité proposé* — non attendus (`JUR-T07`).
- *Traitement purement technique* (paramétrage, architecture détaillée) à la place d'un traitement organisationnel ; *catégorie de risque de l'AI Act déterminée* alors que l'annexe l'exclut.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du SI, évaluation et traitement | événement redouté, probabilité, gravité, options de traitement ; dépendance envers un prestataire | F10 § 1.2 (étape 3) ; F12 § 0 (4.1.b), § 2 (ISO/IEC 27005) et § 5 | notion de cours |
| Risques de l'IA | erreurs, contrôle humain, dépendance, confidentialité | F13 § 3 et § 4 | notion de cours |
| RGPD | finalité, minimisation, durée limitée, information, protection dès la conception, registre, délégué | `rgpd` ; F15 § 1, § 2 et § 4 | applicable depuis le 25/05/2018 |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, transparence depuis le 02/08/2026, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |

---

### 3.4 – Fiabiliser la chaîne des recettes des forfaits (1,5 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (contrôles applicatifs, intégrité des interfaces, séparation des tâches, piste d'audit). Limites : aucune écriture, aucune règle comptable, aucun audit légal ; ni comptes de tiers à analyser ; la billetterie actuelle est conservée.

**Annexes mobilisées** : annexe 3.4 (note de la directrice administrative et financière) et annexe 1.1 (chiffre d'affaires de 62 M€ dont 87 % de forfaits, 45 % vendus en ligne, logiciel de billetterie de 2014, progiciel de gestion intégré hébergé par une entreprise de services du numérique).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Fiabilisation définie (ensemble des contrôles qui garantissent que les données de gestion sont exhaustives, exactes, autorisées et traçables, de l'opération à sa restitution) ; mesure de contrôle applicatif justifiée par l'annexe (gratuité et annulation soumises à un motif, au nom du bénéficiaire et à une validation ; plafonds ; état quotidien des gratuités et des annulations) | 0,5 |
| 2 | Mesure sur l'interface : transfert automatisé des ventes de la billetterie vers le progiciel, sans retraitement dans un tableur, avec totaux de contrôle, rejets tracés et corrigés à la source ; rapprochement quotidien, par canal, des ventes et des encaissements (caisses, prestataire de paiement, revendeurs) pour expliquer l'écart de 150 k€ | 0,5 |
| 3 | Mesure de séparation des tâches (paramétrage des tarifs retiré aux chefs de caisse, confié à une personne qui n'encaisse pas et validé par une autre ; comptes nominatifs à la place du compte d'administration partagé) et mesure de piste d'audit (journal horodaté et nominatif des changements de tarif, des gratuités et des annulations ; conservation des fichiers d'export ; lien de chaque vente à son encaissement et à sa saisie dans le progiciel) | 0,5 |

**Réponse attendue**

*La fiabilisation* (item 1). Fiabiliser un SI comptable et de gestion, c'est mettre en place les contrôles qui garantissent que les données produites sont **exhaustives, exactes, autorisées et traçables**, depuis l'opération (la vente d'un forfait) jusqu'à sa restitution dans le progiciel de gestion intégré (F10 § 2 et § 3). Les recettes des forfaits pèsent environ 54 M€ et passent par trois canaux, trois tableurs et une saisie manuelle : chaque rupture de la chaîne est une occasion d'erreur ou de fraude.

| Nature | Mesure proposée | Constat de l'annexe 3.4 qui la justifie |
|---|---|---|
| **Contrôle applicatif** (item 1) | dans le logiciel de billetterie : tarif « gratuit » et annulation soumis à un motif choisi dans une liste, au nom du bénéficiaire et du demandeur, et à la validation du chef de caisse ; justificatif pour les enfants ; plafond quotidien d'annulations par caisse ; état quotidien des gratuités et des annulations, revu par le responsable de la billetterie | environ 30 000 forfaits gratuits par hiver sans justificatif ni nom ; tout caissier peut annuler une vente sans validation ni motif : une vente encaissée puis annulée disparaît des recettes |
| **Interface** (item 2) | transfert automatisé quotidien des ventes de la billetterie vers le progiciel, par tarif et par canal, sans retraitement dans un tableur ; totaux de contrôle (nombre et montant des ventes) comparés à chaque transfert ; rejets tracés et corrigés dans la billetterie, à la source ; **rapprochement quotidien** par canal des ventes et des encaissements (comptage des caisses, reversements du prestataire de paiement, factures et règlements des revendeurs) | export retravaillé dans un tableur, « corrections » faites hors du logiciel, saisie à la main, fichiers non conservés ; rapprochement mensuel seulement ; environ 150 k€ d'écart inexpliqué au 30 septembre 2028 |
| **Séparation des tâches** (item 3) | le paramétrage des tarifs et des promotions est retiré aux chefs de caisse et confié au service commercial ou à la billetterie, une autre personne validant chaque changement avant sa mise en vente ; un compte nominatif par personne, aux droits limités à sa fonction ; le compte d'administration commun est supprimé | les trois chefs de caisse paramètrent les tarifs **et** encaissent ; un compte d'administration partagé ; un forfait de six jours vendu au prix d'une journée sans qu'on sache qui avait modifié le tarif |
| **Piste d'audit** (item 3) | journal horodaté et nominatif des changements de tarif, des gratuités et des annulations, conservé et revu chaque mois ; conservation des exports et des états de rapprochement ; chaque vente rattachée à son encaissement et à sa ligne dans le progiciel, pour pouvoir remonter de l'écart à ses causes | fichiers retravaillés non conservés ; auteur des changements inconnu ; écart que « personne ne sait expliquer » |

Ces mesures, simples à mettre en œuvre avec le logiciel actuel, permettent de **réduire puis d'expliquer l'écart** et donnent à la directrice administrative et financière des chiffres vérifiables à présenter au conseil d'administration.

**Réponses tolérées**
- Rapprochement quotidien présenté comme une mesure de contrôle applicatif ou de piste d'audit, si chacune des quatre natures est couverte par une mesure.
- Revue périodique des droits d'accès à la billetterie au titre de la séparation des tâches.
- Contrôle des caisses par un tiers (comptage en présence du chef de caisse, écarts de caisse suivis par caissier) au titre des contrôles applicatifs ou de la séparation des tâches.

**Erreurs fréquentes**
- *Écritures ou règles comptables proposées* (`JUR-T07`) — non attendues ; *audit légal invoqué* (`ET-34`).
- *Mesures génériques sans lien avec les constats* (« sécuriser la billetterie ») (`JUR-T01`).
- *Changement de logiciel de billetterie proposé* alors que l'annexe le conserve.
- *Séparation des tâches réduite à un changement de mot de passe* : le cumul des fonctions incompatibles (paramétrer et encaisser) demeure.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôles applicatifs et des interfaces | contrôles à la saisie, au traitement, aux interfaces (totaux de contrôle, rejets tracés), en sortie | F10 § 2 | notion de cours |
| Séparation des tâches et habilitations | fonctions incompatibles, comptes nominatifs, moindre privilège | F10 § 3.1 | notion de cours |
| Piste d'audit | reconstitution du chemin d'une donnée de l'opération au progiciel ; faiblesses typiques (retraitements sous tableur, comptes partagés) | F10 § 3.2 | notion de cours |

---

### 3.5 – La gouvernance et l'architecture de confiance des systèmes critiques (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques » (direction, responsable de la sécurité du SI et son indépendance, délégué à la protection des données, utilisateurs, prestataires) ; `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre, authentification multifacteur, segmentation contre les mouvements latéraux, chiffrement). Limites : ni politique de sécurité complète, ni gestion détaillée des identités, ni plans de continuité, ni surveillance ; aucun paramétrage d'équipement ; aucun test technique de sécurité ; aucune démarche de certification ; aucun assujettissement à déterminer ; ni organisation générale de la DSI.

**Annexes mobilisées** : annexe 3.5 (chronologie, constats, compte rendu du comité de direction), annexe 3.3 (accès permanent de CORVAZIN, postes de supervision, dépendance envers FRIMAZEL, projet de caméras), annexe 3.7 (ISO/IEC 27001:2022, modèle Zero Trust, RGPD) et annexe 1.1 (DSI de 11 personnes, 9 automaticiens rattachés à l'exploitation, troisième objectif d'« ALTEVANE 2032 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Système critique défini (système dont l'arrêt, l'altération ou la prise de contrôle porterait une atteinte grave à la sécurité des personnes, à la continuité de l'activité ou à la confiance) et identifié dans le cas (automates des remontées, supervision de la neige, billetterie et bornes) ; sécurité présentée comme une responsabilité de direction, partagée entre informatique de gestion et systèmes industriels, et non comme un sujet technique | 0,5 |
| a-2 | Direction générale (fixe la politique de sécurité commune, arbitre entre exploitation et DSI, donne les moyens, accepte les risques résiduels, rend compte au conseil d'administration chaque année) et directeur de l'exploitation (propriétaire des systèmes industriels, répond de la sécurité des installations et des personnes, autorise toute intervention sur un automate, fixe avec le responsable de la sécurité les exigences de disponibilité) | 0,5 |
| a-3 | DSI (réseau commun, comptes et accès, point d'accès à distance, sécurité de l'informatique de gestion, appui aux automaticiens) et responsable de la sécurité du SI : rattachement au directeur général, indépendant de la DSI et de l'exploitation, compétent pour les deux mondes ; analyse des risques, règles communes, contrôle des accès des prestataires, gestion des incidents, compte rendu au comité de direction | 0,5 |
| a-4 | Automaticiens (exploitent, tiennent l'inventaire des automates et des postes, appliquent les règles, demandent et accompagnent les interventions), constructeur et intégrateur (interventions planifiées, autorisées et tracées, comptes nominatifs, information préalable, engagements de sécurité dans les contrats) et délégué à la protection des données (avis sur les caméras et tout traitement de données personnelles, registre, moyens suffisants ; il n'est pas responsable de la sécurité des automates) ; instance ou procédure de coordination (comité de sécurité, autorisation des changements) | 0,5 |
| b-1 | Architecture de confiance définie et modèle Zero Trust présenté comme un cadre d'architecture, non comme un produit (aucune confiance implicite liée à la place dans le réseau ; chaque accès authentifié, autorisé selon le besoin, contrôlé) ; appliquée au réseau unique où tout poste de bureau joint un automate | 0,5 |
| b-2 | Segmentation : zones séparées (bureautique, caisses et bornes, supervision de la neige, automates des remontées), échanges limités aux seuls flux nécessaires, automates inaccessibles depuis la bureautique ; postes obsolètes isolés ; principe du moindre privilège | 0,5 |
| b-3 | Authentification des accès à distance (point d'entrée unique contrôlé par la DSI, accès ouvert à la demande et pour une durée limitée après accord de l'exploitation, comptes nominatifs, authentification multifacteur, connexions enregistrées) et chiffrement (connexions à distance chiffrées, échanges entre zones et sauvegardes des programmes des automates protégés) ; fin des comptes et mots de passe communs | 0,5 |

**Réponse attendue**

*3.5 a) – Les rôles et les responsabilités*

**Système critique** (a-1). Un **système critique** est un système dont l'arrêt, l'altération ou la prise de contrôle porterait une atteinte grave à la sécurité des personnes, à la continuité de l'activité ou à la confiance des clients. Chez ALTEVANE Montagne, ce sont d'abord les **automates des remontées** (ils commandent des installations qui transportent des personnes), puis la **supervision de la production de neige** (sans elle, des pistes n'ouvrent pas) et la **billetterie avec ses 420 bornes** (sans elle, on ne vend ni ne contrôle les forfaits). L'incident du 19 février 2028 montre que leur sécurité ne relève ni de la seule DSI ni de la seule exploitation : la mise à jour venait d'un prestataire, passait par le réseau commun et n'était connue de personne. La gouvernance de ces systèmes est une **responsabilité de direction** (F12 § 1 ; annexe 3.7 : ISO/IEC 27001:2022 exige l'engagement de la direction et des rôles définis).

| Acteur | Rôle et responsabilités proposés |
|---|---|
| **Direction générale et comité de direction** (a-2) | fixe une **politique de sécurité commune** à l'informatique de gestion et aux systèmes industriels ; désigne le responsable de la sécurité du SI et lui donne autorité et moyens ; arbitre entre l'exploitation et la DSI ; accepte formellement les risques résiduels ; présente chaque année la sécurité des systèmes industriels au conseil d'administration, comme décidé le 6 mars 2028 |
| **Directeur de l'exploitation, M. CASTELVOIX** (a-2) | **propriétaire** des systèmes industriels : il répond de la sécurité des installations et des personnes transportées (fait donné) ; il **autorise** toute intervention sur un automate ou un poste de supervision, en particulier les mises à jour, et décide de l'arrêt ou de la remise en service ; il fixe avec le responsable de la sécurité les exigences de disponibilité. Sa crainte qu'une « décision prise au siège » arrête un télésiège est levée : la DSI ne décide pas sur les automates, elle sécurise les accès |
| **DSI** (a-3) | administre le **réseau commun**, les comptes et le **point d'accès à distance** des prestataires ; sécurise l'informatique de gestion (billetterie, caisses, bornes, progiciel) ; apporte son appui aux automaticiens (comptes, sauvegardes, remplacement des postes) ; applique les règles fixées par la politique de sécurité ; ne modifie jamais un automate |
| **Responsable de la sécurité du SI, à désigner** (a-3) | **rattaché au directeur général**, et non à la DSI ni à l'exploitation, pour pouvoir arbitrer et contrôler les deux sans conflit d'intérêts ; compétent pour l'informatique de gestion et les systèmes industriels ; il conduit l'analyse des risques, rédige les règles communes, tient l'inventaire des systèmes critiques et de leurs accès, contrôle les accès des prestataires, organise la gestion des incidents et le retour d'expérience, et rend compte au comité de direction ; il anime un **comité de sécurité** mensuel (exploitation, DSI, chef d'équipe des automaticiens, délégué à la protection des données) |
| **Automaticiens** (a-4) | exploitent et maintiennent les automates et les postes de supervision ; tiennent l'**inventaire** à jour ; appliquent les règles (comptes nominatifs, aucune clé USB, aucune messagerie sur les postes de supervision) ; demandent, préparent et accompagnent chaque intervention d'un prestataire ; signalent tout incident au responsable de la sécurité |
| **Constructeur et intégrateur, CORVAZIN et FRIMAZEL** (a-4) | n'interviennent que sur **demande ou autorisation préalable** de l'exploitation, dans un créneau convenu, avec un compte nominatif par technicien ; informent des mises à jour avant de les installer et remettent un compte rendu ; s'engagent par contrat sur la sécurité des accès, l'information en cas d'incident et la documentation des installations |
| **Délégué à la protection des données, M. SALVENTAZ** (a-4) | conseille et contrôle la conformité des traitements de données personnelles (caméras, billetterie, jetons) : avis avant le lancement du projet de caméras, inscription au registre ; il n'est pas responsable de la sécurité des automates. Son mi-temps doit lui laisser des moyens suffisants pour ces projets |

Un circuit d'**autorisation des changements** formalise ces rôles : toute intervention sur un système critique fait l'objet d'une demande, d'un accord de l'exploitation, d'une ouverture d'accès par la DSI et d'une trace conservée.

*3.5 b) – Les principes d'une architecture de confiance*

**Le principe** (b-1). Une **architecture de confiance** organise le SI pour que chaque accès à une ressource soit justifié, vérifié et tracé. Le **modèle Zero Trust** en est un cadre, et non un produit à acheter : aucune confiance n'est accordée par défaut du seul fait de la place dans le réseau ; chaque accès est authentifié, autorisé selon le besoin et contrôlé ; il complète la défense en profondeur (annexe 3.7 ; F12 § 3). ALTEVANE Montagne est à l'opposé : un **réseau unique** où, depuis n'importe quel poste de bureau, on joint l'automate d'un télésiège, des comptes communs et des accès à distance permanents. Un logiciel malveillant arrivé par la messagerie d'un poste de bureau pourrait atteindre les automates.

**Segmentation** (b-2). Découper le réseau en **zones** séparées selon leur criticité : bureautique ; caisses et bornes ; supervision de la neige ; automates des remontées, la plus protégée. Entre les zones, seuls les échanges nécessaires sont autorisés et contrôlés : aucun accès de la bureautique aux automates ; les postes de supervision obsolètes, isolés dans leur zone en attendant leur remplacement ; le Wi-Fi public reste séparé. Chaque utilisateur et chaque prestataire n'accèdent qu'à ce dont ils ont besoin (**moindre privilège**). La segmentation limite la propagation d'une attaque d'une zone à l'autre.

**Authentification des accès à distance et chiffrement** (b-3).
- Les accès à distance de CORVAZIN et de FRIMAZEL passent par un **point d'entrée unique**, géré par la DSI, ouvert **à la demande** et pour une durée limitée, après accord de l'exploitation ; chaque technicien dispose d'un **compte nominatif** protégé par une **authentification multifacteur** ; chaque connexion est **enregistrée**. Les comptes et mots de passe communs des automates et des postes de supervision sont remplacés par des comptes individuels.
- Les connexions à distance sont **chiffrées**, pour qu'un tiers ne puisse ni lire ni modifier ce qui transite ; les échanges entre zones qui le permettent et les sauvegardes des programmes des automates sont protégés de la même façon.

Ainsi, la mise à jour du 18 février 2028 n'aurait pu être installée qu'après accord de l'exploitation, par un technicien identifié, à un moment connu des automaticiens et de la DSI.

**Réponses tolérées**
- Responsable de la sécurité du SI rattaché au directeur général par un lien fonctionnel tout en étant placé auprès de la DSI, si son indépendance vis-à-vis de l'exploitation et de la DSI est discutée.
- Mention de la norme ISO/IEC 27001:2022 comme cadre possible de la politique de sécurité commune, en principe et sans démarche de certification.
- Présentation des rôles sous forme de matrice des responsabilités (qui décide, qui exécute, qui est consulté, qui est informé), si chaque acteur demandé y figure.
- Chiffrement présenté comme un principe général de protection des échanges et des données sensibles, sans détail technique.

**Erreurs fréquentes**
- *Responsable de la sécurité du SI rattaché à la DSI sans discussion* de son indépendance, ou présenté comme un technicien (`ET-15`).
- *Délégué à la protection des données chargé de la sécurité des automates* ou confondu avec le responsable de la sécurité (`ET-29`).
- *Zero Trust présenté comme un produit* (`ET-04`, `JUR-S03`) ; *norme, référentiel et solution confondus* (`JUR-S06`).
- *Authentification réduite à un mot de passe complexe* (`ET-28`) ; *paramétrage d'équipement ou test technique de sécurité détaillés* — non attendus (`JUR-T07`).
- *Organisation générale de la DSI ou rattachement des automaticiens rediscutés* au lieu des rôles de sécurité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Acteurs de la sécurité | direction, responsable de la sécurité du SI et son indépendance, délégué à la protection des données, prestataires | F12 § 1 ; F15 § 1 | notion de cours |
| ISO/IEC 27001:2022 | engagement de la direction, rôles et responsabilités, relations avec les fournisseurs, contrôle des accès, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Modèle Zero Trust | cadre d'architecture : aucune confiance implicite, accès authentifiés et contrôlés, moindre privilège, segmentation | `zero_trust_anssi` ; F12 § 3 | en vigueur (avis de 2021) |
| Authentification multifacteur, micro-segmentation | au moins deux facteurs de nature différente ; cloisonnement contre les mouvements latéraux | F12 § 3 | notion de cours |
| RGPD | délégué à la protection des données, registre, en principe | `rgpd` ; F15 § 1 et § 2 | applicable depuis le 25/05/2018 |

---

### 3.6 – Un système d'information responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (choix d'hébergement : énergie, localisation, mutualisation, dépendance ; trajectoire de transition). Limites : ni bonnes pratiques Green IT en liste, ni état de durabilité, ni gouvernance de la RSE, ni mesure d'impact ; aucun chiffre d'étude nationale ; aucun calcul d'empreinte ; aucune procédure de choix d'un prestataire.

**Annexes mobilisées** : annexe 3.6 (note de la responsable RSE et positions, inventaire, trois options d'hébergement), annexe 3.7 (loi REEN, RGESN) et annexe 1.1 (société publique locale détenue par des collectivités, 130 écrans, quatrième objectif d'« ALTEVANE 2032 », saisonnalité des deux stations).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Stratégie du SI responsable définie (orientations du SI qui intègrent la durabilité et la sobriété à la gouvernance, aux choix d'architecture, d'achat et d'usage, et non un ajout marginal ; sobriété distincte de la seule économie d'énergie) ; premier principe appliqué (sobriété : questionner le besoin, par exemple écrans allumés toute l'année, salle de secours jamais éprouvée mais toujours allumée, contenus vidéo en boucle) | 0,5 |
| a-2 | Deux autres principes appliqués (durabilité des équipements et cycle de vie : postes de caisse renouvelés tous les trois ans par lot complet, réemploi au lieu de la collecte ; mutualisation et hébergement efficace : un tiers de serveurs peu ou pas utilisés, petite salle mal refroidie) | 0,5 |
| a-3 | Exigences mobilisables en principe : loi REEN (sensibiliser, limiter le renouvellement des terminaux, écoconcevoir, centres de données moins énergivores) et RGESN (utilité, juste dimensionnement, contenus allégés, équipements anciens) appliquées aux écrans, aux caisses et aux services ; stratégie portée par le comité de direction et présentée aux élus | 0,5 |
| b-1 | Options 1 et 2 appréciées (rénovation : maîtrise complète mais petite salle moins efficace, travaux, salle de secours jamais éprouvée ; hébergeur mondial : efficacité et résilience, mais empreinte déplacée et peu transparente, données soumises aussi au droit d'un pays hors de l'Union, dépendance) | 0,5 |
| b-2 | Option 3 appréciée (centre récent et mutualisé, chaleur récupérée, consommations publiées, opérateur public proche, cohérent avec les attentes des élus ; mais capacité limitée et réservation jusqu'au printemps 2029, un seul site, pas de support la nuit, liaison avec les stations à renforcer) | 0,5 |
| b-3 | Recommandation motivée (par exemple l'option 3 avec ses conditions : réserver la place avant le printemps 2029, consolider et réduire les serveurs avant la migration, garder une solution de secours éprouvée, engagements de service et de support, liaison réseau renforcée) | 0,5 |
| b-4 | Transition de l'affichage dynamique : extinction programmée la nuit et pendant la fermeture des stations, nombre d'écrans réduit aux emplacements utiles, luminosité et contenus allégés, écrans de 2017 gardés et réparés plutôt que remplacés, contenus utiles aux skieurs ; tension avec la vitrine commerciale et les partenaires traitée | 0,5 |

**Réponse attendue**

*3.6 a) – Stratégie du SI responsable, principes et exigences*

**Définition** (a-1). Une **stratégie du système d'information responsable** intègre la durabilité et la sobriété à toutes les décisions du SI (gouvernance, architecture, achats, usages), au même titre que la sécurité ou le coût, au lieu d'en faire un ajout marginal. Elle vise à réduire l'empreinte environnementale du SI sur tout le cycle de vie des équipements et des services, dont la **fabrication**, qui pèse lourd pour les équipements, et ne se réduit pas à une économie d'énergie (F14 § 1 et § 3). Chez ALTEVANE Montagne, elle découle du quatrième objectif d'« ALTEVANE 2032 », qui vise explicitement les ressources numériques.

| Principe | Application au cas |
|---|---|
| **1. Sobriété : questionner le besoin avant d'équiper** (a-1) | 130 écrans allumés jour et nuit toute l'année, même quand les stations sont fermées, en luminosité maximale, avec des vidéos en boucle ; 8 serveurs de secours allumés en permanence pour une copie jamais éprouvée ; à appliquer aussi aux projets (les jetons « souvenirs » de la question 3.2 ne répondent à aucun besoin) |
| **2. Durabilité des équipements et cycle de vie** (a-2) | les 20 postes de caisse sont renouvelés tous les trois ans par lot complet, quel que soit leur état : passer à un renouvellement au cas par cas, viser cinq à six ans, réparer, et confier les postes retirés au réemploi ou au reconditionnement plutôt qu'à un collecteur de déchets ; même logique pour les écrans de 2017 |
| **3. Mutualiser et héberger efficacement** (a-2) | un tiers des 25 serveurs du siège est peu ou pas utilisé, dans une petite salle à la climatisation d'origine : consolider, retirer les serveurs inutiles, puis héberger dans un centre plus efficace (question b) |

**Exigences mobilisables en principe** (a-3) : la **loi REEN** porte la sensibilisation au numérique responsable, la limitation du renouvellement des terminaux (postes de caisse), l'écoconception des services numériques et des centres de données moins énergivores (hébergement) ; le **RGESN** fournit des critères d'écoconception applicables au site, à l'application et aux contenus des écrans : vérifier l'utilité, dimensionner au juste besoin, alléger les contenus, rester utilisable sur des équipements anciens (annexe 3.7 ; F14 § 2). Ces textes sont mobilisés comme cadre de référence, sans analyse juridique. La stratégie est portée par le comité de direction, intégrée au schéma d'évolution du SI et présentée chaque année aux élus, ce qui répond à la présidente qui refuse « un choix de façade ».

*3.6 b) – Hébergement et affichage dynamique*

**Les trois options** (b-1 et b-2) :

| Option | Atouts | Limites |
|---|---|---|
| **1. Rénover la salle du siège** (b-1) | maîtrise complète des données et des serveurs ; pas de dépendance nouvelle ; la consolidation par virtualisation réduit le nombre de machines | une petite salle reste refroidie moins efficacement qu'un grand centre ; nouveaux équipements à fabriquer (climatisation) ; compétences d'exploitation à garder à la DSI ; résilience qui repose sur une salle de secours jamais éprouvée depuis 2022 |
| **2. Hébergeur en nuage de dimension mondiale** (b-1) | centres très efficaces, mutualisés ; plusieurs sites avec bascule automatique : meilleure résilience ; plus de salle à entretenir | empreinte **déplacée et non supprimée**, mal connue (électricité « majoritairement renouvelable » sans détail, rien sur la fabrication des serveurs) ; données soumises aussi au droit d'un pays hors de l'Union : un hébergement dans l'Union ne suffit pas à garantir la souveraineté ; dépendance aux conditions et aux prix ; applications à adapter ; choix peu cohérent avec l'ancrage public et territorial de la société |
| **3. Centre public mutualisé du Département** (b-2) | centre récent et efficace, mutualisé entre collectivités ; **chaleur récupérée** pour chauffer une piscine ; **consommations publiées** chaque année, donc une empreinte connue ; opérateur public, à 50 km, dans le territoire : maîtrise et cohérence avec les attentes des élus actionnaires | capacité limitée, place réservée seulement jusqu'au printemps 2029 ; un seul site : il faut une solution de secours ; pas de support la nuit, alors que la billetterie doit être disponible tôt le matin, sept jours sur sept pendant la saison ; liaison réseau avec les stations à renforcer |

**Recommandation** (b-3) : je recommande l'**option 3**, sous conditions. Elle concilie l'efficacité d'un centre mutualisé, une empreinte transparente et réduite par la récupération de chaleur, et la maîtrise des données par un opérateur public du territoire. Ce n'est pas un choix de façade si :
- la place est **réservée avant le printemps 2029** et la migration faite à l'automne 2029, en dehors de la saison ;
- les serveurs sont **consolidés et le tiers inutile retiré avant la migration**, pour n'héberger que le nécessaire ;
- une **solution de secours éprouvée** est prévue : la salle d'Altevane 1800, réduite au strict nécessaire et essayée chaque année, ou un second site ; la liaison réseau avec les stations est doublée ;
- un **engagement de service** précise la disponibilité, l'astreinte de nuit et du week-end pendant la saison, et la réversibilité.

L'option 2 reste envisageable pour un service ponctuel, si la souveraineté et la transparence de l'empreinte sont garanties ; l'option 1 n'est qu'une solution d'attente.

**La transition de l'affichage dynamique** (b-4), en trois temps :
1. **Dès cet hiver** : extinction programmée des 130 écrans la nuit et pendant la fermeture des stations (Altevane 1800 de fin avril à début décembre ; à Combrelaz, seuls les écrans utiles aux activités d'été restent allumés l'été) ; luminosité adaptée à l'éclairage ambiant ; contenus allégés (images fixes plutôt que vidéos en boucle), selon les critères du RGESN.
2. **À la prochaine saison** : réduire le nombre d'écrans aux emplacements où l'information sert vraiment les skieurs (départs des remontées, caisses), en s'appuyant sur l'application pour le reste ; les écrans retirés servent de pièces ou sont réemployés.
3. **Ensuite** : garder et réparer les écrans de 2017 tant qu'ils fonctionnent, sans renouvellement par lot ; tout achat futur intègre des critères de durabilité et de consommation.

La tension avec le directeur commercial et marketing se traite par les contenus : l'ouverture des pistes, la météo et les temps d'attente sont utiles et restent affichés aux heures d'ouverture ; les publicités des partenaires sont regroupées et diffusées seulement quand les stations sont ouvertes. L'image d'une station sobre répond aussi aux habitants et aux élus.

**Réponses tolérées**
- Option 1 recommandée à titre transitoire, puis option 3 lorsque la capacité du centre le permettra, si la rénovation reste limitée et la consolidation faite.
- Option 2 recommandée pour la résilience, si la dépendance, la souveraineté et la transparence de l'empreinte sont discutées et si la cohérence avec les attentes des élus est traitée.
- Autres principes justifiés : écoconception des services numériques (site, application, contenus des écrans), achats responsables, sensibilisation des salariés et des saisonniers.
- Transition de l'affichage en deux temps, si elle comporte extinction, réduction du parc et durée de vie.

**Erreurs fréquentes**
- *Sobriété réduite à l'extinction des écrans*, ou confondue avec la seule économie d'énergie (`ET-12`).
- *Empreinte réduite à l'électricité*, fabrication des équipements oubliée (`ET-38`).
- *Hébergement dans l'Union présenté comme souverain par nature* (`ET-37`) ; *empreinte supposée nulle* après le passage dans le nuage.
- *Stratégie réduite à une liste d'outils* ou durabilité traitée comme un ajout marginal (`JUR-T01`) ; *chiffre d'étude nationale ou calcul d'empreinte introduits* sans source dans l'énoncé — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété | distinction, cycle de vie, fabrication des équipements, actions par domaine | F14 § 1 et § 3 | notion de cours |
| Loi REEN | sensibiliser, limiter le renouvellement des terminaux, écoconception, centres de données moins énergivores | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN | utilité, juste dimensionnement, contenus allégés, équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur (version 2, 17/05/2024) |
| Cloud et centres de données | mutualisation, empreinte déplacée, localisation, chaleur récupérée, transparence | F14 § 5 | notion de cours |
