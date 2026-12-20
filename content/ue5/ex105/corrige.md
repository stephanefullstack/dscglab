# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 105 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0, § 1.1 et § 1.2, définition et démarche d'audit ; § 2, contrôles généraux et applicatifs ; § 3.1, séparation des tâches ; § 3.2, piste d'audit ; § 4, impact des risques du SI sur les états financiers, sans calcul), F11 blockchain et registres distribués (§ 1, principes, consensus, typologie ; § 2.1, certification et horodatage ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 0, analyse d'impact ; § 1, CID et traçabilité, politique de sécurité, acteurs ; § 2, ISO/IEC 27001:2022, ISO/IEC 27005:2022, EBIOS Risk Manager ; § 4, analyse d'impact sur l'activité et continuité ; § 5, rançongiciel, chaîne d'approvisionnement, gestion de crise), F13 intelligence artificielle (§ 1, apprentissage automatique ; § 2, détection d'anomalies et de fraude ; § 3, risques ; § 4, gouvernance et maîtrise de l'IA ; § 5.2, calendrier de l'AI Act), F14 numérique responsable (§ 0 et § 2, CSRD et ESRS côté SI, gouvernance orientée RSE ; § 3, sobriété et durée de vie), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 4, protection des données dès la conception), fiche commune `commun/fiches/CSRD_ESRS_omnibus.md` (§ 2 et § 5) et `ue4/fiches/F12_reporting_durabilite_ESRS.md` (§ 4, § 29 et § 31, norme volontaire et plafond de la chaîne de valeur), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La méthodologie de l'audit de l'intégrité des résultats | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 Le registre distribué des rapports d'essais | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) | 2 |
| 3.3 Le scénario de rançongiciel et l'outil d'IA de détection | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 La révision et le pilotage de la politique de sécurité | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3,5 |
| 3.5 Des données de durabilité fiables et une gouvernance responsable du SI | `4.3.b` Cadres réglementaires : CSRD, ESRS ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété | 3 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (audit du SI, registre distribué, empreinte et consensus, analyse d'impact sur l'activité, politique de sécurité, cadres de durabilité, gouvernance orientée RSE) environ 2 points (l'item 3.2-1 et la moitié des items 3.1-1, 3.2-2, 3.3 a-1, 3.4 a-1, 3.5 a-1 et 3.5 b-1) ; analyse des annexes et recommandations environ 12 points, soit environ 86 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La méthodologie de l'audit de l'intégrité des résultats (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » (cadrage, prise de connaissance, cartographie, analyse des risques, programme de travail, tests de conception et d'efficacité, restitution, suivi). Limites : ni note de synthèse, ni critères d'audit développés, ni facteurs de succès, ni diagnostic rédigé ; aucune exigence d'accréditation ; aucun audit légal ; aucun test technique de sécurité.

**Annexes mobilisées** : annexe 3.1 (lettre de mission, parcours d'un résultat, six éléments recueillis) et annexe 1.1 (neuf laboratoires, trois logiciels de gestion de laboratoire, environ 400 instruments, portail, troisième objectif de « VELMORANE 2031 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Audit du SI défini (examen indépendant et méthodique du SI au regard d'un référentiel, qui apprécie la maîtrise des risques et débouche sur des recommandations) ; cadrage de la mission appliqué au cas : mandant, objectif (intégrité et traçabilité des résultats), périmètre (neuf laboratoires, trois logiciels, instruments, portail et courriel), référentiel, étapes et livrables jusqu'à la restitution du 15 mai 2028 | 0,5 |
| 2 | Cartographie du processus en étapes ordonnées, de l'acquisition par l'instrument à la diffusion et à la réédition, avec pour chaque étape l'acteur, l'application et la donnée produite, et les variantes des trois groupes de laboratoires (liaison automatique, clé USB, ressaisie) | 0,5 |
| 3 | Risques évalués étape par étape (événement redouté, appréciation qualitative de sa probabilité et de sa gravité), chacun justifié par un élément de l'annexe, et étapes prioritaires pour le programme de travail (modification après validation, validation par l'analyste, transfert hors liaison automatique) | 0,5 |
| 4 | Trois contrôles internes à tester, chacun relié à un risque, avec la façon de le tester (conception, puis efficacité sur un échantillon de 2027 : extraction, rapprochement, observation) | 0,5 |

**Réponse attendue**

*L'audit du SI et le cadrage de la mission* (item 1). Un **audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel, si les risques liés au SI (ici l'atteinte à l'intégrité et à la traçabilité des résultats) sont maîtrisés par des contrôles conçus et appliqués, et qui débouche sur des constats et des recommandations (F10 § 1.1). L'audit ne se confond pas avec le contrôle interne : il l'évalue.

La lettre de mission fixe déjà le mandant (la présidente), l'auditrice, indépendante des opérations et rattachée à la présidente, et le calendrier. La méthodologie proposée la complète :
- **objectif** : apprécier si chaque résultat diffusé est exactement celui que l'instrument a mesuré et qu'un second regard a validé, et si toute modification est autorisée, motivée et retrouvable ; critères : intégrité, traçabilité (qui a fait quoi, quand), séparation des tâches ;
- **périmètre** : les neuf laboratoires et les trois logiciels de gestion de laboratoire, les liaisons avec les instruments, la validation, l'édition et la diffusion (portail, courriel), les corrections et rééditions ; un échantillon de laboratoires représentatif des trois groupes ;
- **référentiel** : les règles internes de validation de la direction qualité et, en principe, les mesures de contrôle des accès et de journalisation de la norme ISO/IEC 27001:2022 (annexe 3.6) ; aucune exigence d'accréditation n'est analysée ;
- **étapes et livrables** : cadrage (janvier-février 2028 : lettre de mission validée, programme) ; prise de connaissance et cartographie du processus (début mars) ; analyse des risques par étape et programme de travail ; tests des contrôles (mars-avril : feuilles de constats) ; restitution contradictoire aux laboratoires puis au comité de direction le **15 mai 2028** (rapport, plan d'action) ; suivi des recommandations.

*La cartographie du processus* (item 2).

| Étape | Acteur | Application | Donnée produite | Variantes relevées |
|---|---|---|---|---|
| 1. Mesure et calcul | technicien | instrument et son logiciel, poste relié | valeur brute et valeur calculée | session commune sur le poste, mot de passe affiché (élément 6) |
| 2. Transfert vers le logiciel de gestion de laboratoire | automatique ou technicien | liaison instrument → logiciel de gestion de laboratoire | résultat rattaché à l'échantillon | liaison automatique dans la plupart des laboratoires ; clé USB pour une douzaine d'instruments et ressaisie pour trois au laboratoire racheté en 2027 (élément 5) |
| 3. Validation technique | second technicien ou responsable du poste | logiciel de gestion de laboratoire | résultat validé techniquement | validation par l'analyste lui-même le soir et le samedi dans quatre petits laboratoires, environ 15 % de leurs résultats (élément 4) |
| 4. Validation finale | cadre habilité | logiciel de gestion de laboratoire | rapport validé | — |
| 5. Édition et diffusion | logiciel, puis client | logiciel de gestion de laboratoire, portail clients ou courriel | rapport PDF | portail ou courriel selon les laboratoires |
| 6. Correction et réédition | technicien, cadre | logiciel de gestion de laboratoire | résultat modifié, rapport réédité | 85 utilisateurs sur 120 peuvent modifier un résultat validé chez les laboratoires ex-SOLVÉRIC, sans historique (élément 2) ; journal tenu mais jamais lu dans les laboratoires historiques (élément 3) ; même numéro, sans version (élément 1) |

*L'évaluation des risques par étape* (item 3).

| Étape | Risque pour l'intégrité | Probabilité | Gravité | Priorité d'audit |
|---|---|---|---|---|
| 1 | résultat produit ou modifié sous une identité inconnue | moyenne (session commune partout) | moyenne | 2 |
| 2 | résultat altéré, perdu ou affecté à un autre échantillon lors d'une copie ou d'une ressaisie | forte au laboratoire racheté en 2027 | forte | 1 |
| 3 | erreur non détectée faute de second regard | forte dans quatre laboratoires (15 % des résultats) | forte | 1 |
| 4 | rapport validé par une personne non habilitée | faible (aucun élément) | forte | 3 |
| 5 | rapport diffusé différent du rapport validé ; rapport falsifié après diffusion (annexe 3.2) | faible pour l'édition, réelle après diffusion | forte | 2 |
| 6 | résultat validé modifié sans autorisation, sans motif ni trace ; deux versions d'un même rapport en circulation | forte (signalement d'octobre 2027, 2 000 modifications non revues, droits larges) | critique : confiance des clients et accréditation en jeu | 1 |

Le programme de travail porte d'abord sur les étapes 6, 3 et 2, puis 1 et 5.

*Trois contrôles internes à tester* (item 4).

| Contrôle attendu | Risque couvert | Comment l'auditrice le teste |
|---|---|---|
| **C1 – Séparation de l'analyse et de la validation** : le logiciel interdit à l'auteur d'une analyse de la valider ; à défaut, une validation différée par un second technicien le jour ouvré suivant | erreur non détectée (étape 3) | conception : examen des règles des trois logiciels et des plannings des quatre petits laboratoires ; efficacité : extraction des résultats validés de 2027, rapprochement de l'identifiant de l'analyste et de celui du validateur, analyse des cas identiques sur un échantillon de soirs et de samedis |
| **C2 – Modification d'un résultat validé encadrée et tracée** : droit réservé à quelques responsables, motif obligatoire, ancienne valeur conservée, rapport réédité sous un nouveau numéro de version qui annule le précédent, revue mensuelle du journal par la direction qualité | modification sans autorisation ni trace (étape 6) | conception : revue de la matrice des droits des trois logiciels (les 85 utilisateurs ex-SOLVÉRIC) ; efficacité : sélection d'un échantillon des 2 000 modifications de 2027 dans le journal des laboratoires historiques, puis vérification du motif, de l'autorisation, de la réédition et de la revue ; reconstitution du cas d'octobre 2027 |
| **C3 – Intégrité du transfert des résultats** : liaison automatique ou, à défaut, contrôle de concordance entre la valeur de l'instrument et celle du logiciel (double saisie, comptage des résultats importés) | résultat altéré ou perdu (étape 2) | conception : inventaire des instruments sans liaison au laboratoire racheté en 2027 ; efficacité : rapprochement, sur un échantillon de résultats, des valeurs enregistrées par l'instrument et des valeurs du logiciel ; observation d'un transfert par clé USB |

**Réponses tolérées**
- Méthodologie présentée sous la forme d'un échéancier en diagramme de Gantt, si les étapes, les livrables et la restitution du 15 mai 2028 y figurent.
- Cartographie sous forme de schéma (flux entre l'instrument, le logiciel, la validation et le client), si les variantes sont repérées.
- Autres contrôles justifiés : sessions nominatives sur les postes des instruments (étape 1) ; contrôle de concordance entre le rapport publié et le rapport validé (étape 5) ; revue semestrielle des habilitations.
- Évaluation sur une échelle de un à quatre ou en « forte, moyenne, faible », si elle est justifiée par l'annexe.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou calendrier oubliés (`JUR-A01`).
- *Démarche générale d'audit récitée* sans cartographie du processus des résultats ni application aux éléments de l'annexe (`JUR-T01`, `JUR-T03`).
- *Contrôle interne confondu avec l'audit*, ou contrôles proposés sans dire comment ils seront testés.
- *Audit légal ou exigences d'accréditation développés* ; *test technique de sécurité proposé* comme diligence — non attendus (`ET-34`, `JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, démarche et livrables | définition, cadrage, prise de connaissance, analyse des risques, programme, tests, restitution, suivi | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôles internes du SI | contrôles d'accès, applicatifs, d'interface ; séparation des tâches ; piste d'audit | F10 § 2, § 3.1 et § 3.2 | notion de cours |
| ISO/IEC 27001:2022 | contrôle des accès, journalisation, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Le registre distribué des rapports d'essais (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » (registre partagé et synchronisé, empreinte, horodatage, consensus, immuabilité, registres publics, privés et permissionnés ; distinction avec une base de données distribuée). Limites : ni typologie des applications, ni grille de valeur ajoutée développée, ni jeton, ni cryptoactif, ni règlement sur les cryptoactifs ; aucun développement ; aucune analyse juridique.

**Annexes mobilisées** : annexe 3.2 (constat du service clients, proposition d'EMPRÉVIA, note du directeur commercial) et annexe 3.6 (ISO 22739:2024, RGPD).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Registre distribué défini (registre d'enregistrements copié sur plusieurs nœuds, mis à jour selon une règle de consensus, sans administrateur unique, en ajout seul ; vocabulaire fixé par ISO 22739, qui n'est pas une norme d'exigences) ; empreinte expliquée (calcul à sens unique propre à un fichier, toute modification la change, le PDF n'est pas inscrit) et horodatage (date et heure de l'inscription, preuve d'existence du rapport à cette date) | 0,5 |
| 2 | Réplication entre les nœuds, consensus et immuabilité expliqués et appliqués au dispositif (chaque nœud garde une copie ; une inscription n'est acceptée qu'après validation commune ; les blocs sont chaînés par leurs empreintes, une inscription passée ne peut être modifiée sans que cela se voie) ; vérification d'un rapport décrite | 0,5 |
| 3 | Chaîne de blocs publique et registre de consortium comparés pour cet usage (confiance, gouvernance, confidentialité, coûts, énergie, dépendance) et option recommandée de façon motivée | 0,5 |
| 4 | Ce que le registre garantit (intégrité du rapport depuis sa validation, existence à une date, preuve vérifiable par un tiers sans appeler le laboratoire) et ce qu'il ne garantit pas (justesse du résultat, sort d'un rapport corrigé sans règle de version, identité de l'émetteur sans signature, protection des données inscrites) ; refus de la suggestion d'inscrire le client, le lieu et le résultat | 0,5 |

**Réponse attendue**

*Le registre distribué, l'empreinte et l'horodatage* (item 1). Un **registre distribué** est un registre d'enregistrements dont une copie est tenue par chacun de plusieurs ordinateurs, les **nœuds**, qui s'accordent selon une règle de **consensus** sur chaque nouvel enregistrement, sans administrateur unique capable de le modifier ; on y ajoute des enregistrements, on n'en efface pas. La chaîne de blocs est un registre distribué dont les enregistrements sont regroupés en blocs chaînés (F11 § 1). La norme ISO 22739:2024 en fixe le **vocabulaire** ; ce n'est pas une norme d'exigences (annexe 3.6).

Dans le dispositif d'EMPRÉVIA :
- l'**empreinte** est le résultat d'un calcul appliqué au PDF : une courte suite de caractères, propre à ce fichier, à partir de laquelle on ne peut pas reconstituer le rapport ; la moindre modification du fichier (un chiffre changé par un fournisseur) donne une empreinte entièrement différente. Seule l'empreinte est inscrite, jamais le rapport ;
- l'**horodatage** associe à l'empreinte la date et l'heure de son inscription, au moment de la validation finale : il prouve que ce rapport existait, sous cette forme exacte, à cette date.

*Réplication, consensus, immuabilité et vérification* (item 2).
- **Réplication** : chaque nœud (cinq dans le consortium, des milliers sur une chaîne publique) garde une copie complète du registre ; la disparition ou la falsification d'une copie ne suffit pas à altérer le registre.
- **Consensus** : une nouvelle inscription n'est ajoutée qu'après validation par les nœuds selon la règle du registre (preuve d'enjeu pour la chaîne publique ; validation par des participants identifiés dans le consortium) ; aucun participant, VELMORANE Analyses comprise, ne peut seul inscrire ou réécrire.
- **Immuabilité** : chaque bloc contient l'empreinte du précédent ; modifier une inscription passée changerait toutes les empreintes suivantes et serait rejeté par les autres nœuds. L'immuabilité est **pratique**, non absolue : elle tient au nombre et à l'indépendance des nœuds.
- **Vérification** : le destinataire dépose le PDF reçu sur la page de vérification ; l'empreinte est recalculée et comparée à celle du registre : identique, le rapport est celui que le laboratoire a validé, à la date indiquée ; différente ou absente, il a été modifié ou n'a jamais été émis. Les six falsifications de 2027 auraient été détectées par le client lui-même, et les 1 500 appels de vérification évités pour la plupart.

*Chaîne de blocs publique ou registre de consortium* (item 3).

| Critère | Option 1 : chaîne de blocs publique | Option 2 : registre de consortium |
|---|---|---|
| Confiance | maximale : des nœuds nombreux et indépendants, qu'aucun laboratoire ne contrôle | limitée à cinq nœuds, dont quatre laboratoires concurrents et EMPRÉVIA ; un tiers doit croire que ces participants ne s'entendront pas pour réécrire le registre |
| Gouvernance | règles fixées par la communauté du réseau, que VELMORANE Analyses ne maîtrise pas | règles à écrire (admission, coûts, sortie) entre concurrents : la question du directeur commercial (« qui décidera ? ») est centrale |
| Confidentialité | toute inscription est lisible par tous : n'y inscrire que des empreintes | lecture réservée aux membres ; les données restent tout de même partagées avec des concurrents |
| Coûts et exploitation | 30 k€, puis 20 k€ par an ; frais réglés par EMPRÉVIA ; rien à exploiter | 80 k€, puis 25 k€ par an, et un nœud à exploiter par la DSI |
| Énergie | validation par preuve d'enjeu, sobre, et inscriptions regroupées toutes les heures | quelques nœuds identifiés, peu consommateurs |
| Dépendance | envers EMPRÉVIA (page de vérification), mais les empreintes restent sur un réseau qu'elle ne contrôle pas | envers EMPRÉVIA et la survie du consortium |

**Recommandation** : pour prouver l'authenticité de rapports à des tiers qui ne connaissent pas VELMORANE Analyses, la **chaîne de blocs publique** apporte la confiance la plus large, pour un coût et une exploitation moindres, à condition de n'y inscrire que des empreintes. Le consortium ne se justifierait que si les quatre laboratoires voulaient partager d'autres informations et s'accordaient d'abord sur une gouvernance.

*Ce que le registre garantit et ne garantit pas* (item 4).
- **Il garantit** que le rapport présenté est identique, au caractère près, à celui que le laboratoire a validé, et qu'il existait à la date inscrite ; cette preuve est vérifiable par n'importe quel destinataire, sans dépendre du laboratoire ni de sa base.
- **Il ne garantit pas** :
  - la **justesse du résultat** : une erreur de mesure, de transfert ou de saisie, ou une modification avant la validation (annexe 3.1), est inscrite telle quelle et devient « authentique » ; le registre fige ce qu'on lui donne, il ne le vérifie pas : l'intégrité en amont relève des contrôles internes ;
  - le sort d'un **rapport corrigé** : l'ancienne empreinte ne s'efface pas ; il faut inscrire la nouvelle version et signaler, dans le logiciel et sur la page de vérification, que la précédente est annulée ;
  - l'**identité de l'émetteur** : le registre dit qu'une empreinte a été inscrite par le compte d'EMPRÉVIA ; une signature électronique du PDF par le laboratoire reste utile ;
  - la **confidentialité** et la **protection des données** de ce qui serait inscrit : la suggestion d'EMPRÉVIA d'inscrire le nom du client, le lieu du prélèvement et le résultat est à **refuser** ; ces informations seraient lisibles par tous et impossibles à effacer, contraires au secret attendu par les clients et, pour les données des préleveurs, aux principes de minimisation et de durée limitée du RGPD (annexe 3.6) ;
  - la **disponibilité** de la page de vérification, qui dépend d'EMPRÉVIA.

**Réponses tolérées**
- Recommandation du registre de consortium, si la confidentialité entre membres et une gouvernance écrite sont posées comme conditions et si la confiance plus étroite est discutée.
- Mention d'une solution centralisée (signature électronique des PDF par le laboratoire et page de vérification sur le portail), présentée comme complément ou comme alternative, sans en faire le cœur de la réponse.
- Présentation du fonctionnement sous forme de schéma (validation → empreinte → inscription → réplication → vérification).

**Erreurs fréquentes**
- *Registre distribué confondu avec une base de données partagée* administrée par un seul acteur (`ET-08`).
- *Immuabilité présentée comme une garantie de la justesse des résultats*, ou comme absolue.
- *Rapport ou données des clients inscrits sur le registre*, sans examen de la confidentialité ni du RGPD.
- *Jeton, cryptoactif ou règlement sur les cryptoactifs développés*, *ISO 22739 présentée comme une norme d'exigences* ou permettant une reconnaissance formelle — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués | réplication, empreinte et chaînage, consensus, typologie publique, privée et de consortium, distinction avec une base distribuée ; certification et horodatage ; limites (données justes en entrée, RGPD) | F11 § 1, § 2.1 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Le scénario de rançongiciel et l'outil d'IA de détection (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » (analyse d'impact sur l'activité, processus critiques, impacts dans le temps, durée d'interruption admissible ; EBIOS Risk Manager et ISO/IEC 27005 cités comme démarches) ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection d'anomalies et de comportements inhabituels ; limites : fausses alertes, biais, explicabilité). Limites : aucune écriture, aucune règle comptable, aucun chiffrage d'impact au-delà des ordres de grandeur fournis (UE 4) ; aucun paramétrage d'équipement ; aucun test technique de sécurité ; aucun développement d'algorithme ; aucun système d'IA à classer.

**Annexes mobilisées** : annexe 3.3 (scénario, échantillons, clients, estimation du DAF, échelle d'impact, proposition de KALVÉDIS et réactions), annexe 3.6 (AI Act, RGPD, ISO/IEC 27005, EBIOS Risk Manager) et annexe 1.1 (neuf laboratoires, 1,4 million d'échantillons, 92 M€, logiciels, entrepôt, troisième objectif de « VELMORANE 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (processus critiques, conséquences d'une interruption selon sa durée, durée maximale d'interruption admissible, priorités de reprise) et appliquée au scénario (actifs touchés, ce qui fonctionne encore, horizons d'un jour, d'une semaine et de trois semaines) | 0,5 |
| a-2 | Impacts sur les processus et sur la continuité de service, évalués aux trois horizons avec l'échelle fournie et justifiés (délais des échantillons périssables, laboratoires sans mode dégradé, lots bloqués chez 300 industriels, résultats sans traçabilité non émis sous accréditation) | 0,5 |
| a-3 | Impacts sur les états financiers évalués aux trois horizons (environ 0,5, 2,6 et 8 M€ cumulés) et postes ou rubriques exposés identifiés sans écriture : chiffre d'affaires non facturé, créances et trésorerie, pénalités et litiges, coûts de reprise, comptes 2027 retardés, continuité de l'exploitation en cas d'arrêt prolongé ; distinction entre prestations retardées et prestations perdues | 0,5 |
| a-4 | Conclusion (impact critique dès la première semaine, grave dès le premier jour) et activités à rétablir en priorité, justifiées par les délais et les clients : enregistrement et traçabilité des échantillons périssables, microbiologie des aliments et des eaux, rendu aux industriels, puis facturation, entrepôt en dernier ; durée d'interruption admissible de l'ordre de quelques heures pour l'enregistrement | 0,5 |
| b-1 | Apports de l'outil sur les résultats (valeurs aberrantes, séries recopiées, modifications inhabituelles : trois modifications sans motif trouvées) et sur le réseau (connexion non annoncée d'un fabricant, chiffrement ou copie massive), avec le lien aux risques des annexes 3.1 et 3.3 ; apprentissage automatique et non IA générative | 0,5 |
| b-2 | Limites : environ 90 % de fausses alertes lors de l'essai, aucune personne pour les traiter, alerte sans explication, promesse de fiabilité à 99 % non démontrée, copie de dix ans de données chez l'éditeur, classement des techniciens, dépendance, coût ; l'outil détecte, il ne remplace ni les contrôles ni les sauvegardes | 0,5 |
| b-3 | Conditions pour le retenir : contrôle humain et responsable désigné du traitement des alertes, essai prolongé avec un objectif mesuré de fausses alertes, aucun classement ni évaluation individuelle des techniciens, données minimisées et non réutilisées par l'éditeur, information des salariés et avis du délégué à la protection des données, maîtrise de l'IA (AI Act en principe), complément des mesures de sécurité et des contrôles internes | 0,5 |

**Réponse attendue**

*a) L'analyse d'impact du scénario de rançongiciel (2 points)*

*Définition et démarche* (item a-1). L'**analyse d'impact sur l'activité** recense les processus de l'organisation, mesure pour chacun ce que coûte son interruption à mesure qu'elle se prolonge (sur les activités, les clients, la conformité et les finances), en déduit la **durée maximale d'interruption admissible** et l'ordre de reprise (F12 § 4). Elle complète l'appréciation des risques (ISO/IEC 27005:2022, EBIOS Risk Manager, annexe 3.6) : celle-ci estime la probabilité d'un scénario, l'analyse d'impact en mesure les conséquences. Ici, le scénario touche les trois logiciels de gestion de laboratoire et l'entrepôt ; les instruments, la messagerie et la bureautique fonctionnent ; la facturation, qui dépend des logiciels de gestion de laboratoire, s'arrête avec eux ; le retour à la normale prendrait au moins deux semaines.

*Processus et continuité de service* (item a-2).

| Horizon | Processus | Niveau | Continuité de service | Niveau |
|---|---|---|---|---|
| **1 jour ouvré** | enregistrement des échantillons sur papier dans les laboratoires historiques pendant quelques heures, arrêté dans les quatre laboratoires rachetés ; résultats non transmis aux logiciels ; validation, édition et diffusion des rapports arrêtées ; facturation arrêtée : plusieurs processus métiers arrêtés dans tous les laboratoires | 3 | environ 5 500 échantillons reçus, dont 40 % de microbiologie des aliments (environ 2 200) à mettre en analyse dans les 24 heures : une partie devra être prélevée à nouveau ; les 300 industriels bloquent leurs lots dès le premier jour sans résultat | 3 |
| **1 semaine** | tous les laboratoires sont paralysés ; les résultats produits sur papier ou dans les instruments ne pourront pas être rattachés de façon traçable à leurs échantillons : leur intégrité est en cause et ils ne pourront pas être émis sous accréditation | 4 | du lundi au lundi, sept jours calendaires (cinq jours ouvrés), au-delà des « un à cinq jours » du niveau 3 : microbiologie des aliments et des eaux perdue jour après jour, contaminants et allergènes à la limite de leur délai, pénalités des 40 grands comptes, confiance des clients en jeu | 4 |
| **3 semaines** | arrêt de tous les processus métiers ; reprise longue (ressaisies, rattachement des résultats, rééditions) | 4 | seuls les sols et l'air peuvent attendre ; départ possible de grands comptes ; accréditation en jeu pour les résultats non tracés | 4 |

*États financiers* (item a-3). L'estimation du DAF, cumulée, donne environ **0,5 M€ à un jour** (niveau 2), environ **2,6 M€ à une semaine** (niveau 3) et environ **8 M€ à trois semaines** (niveau 4, au-delà de 5 M€). Sans aucune écriture, l'analyse identifie les postes et rubriques exposés (F10 § 4) :
- **chiffre d'affaires** : environ 370 k€ de prestations par jour ouvré ne sont pas facturées ; elles sont **retardées** si l'analyse a été faite et tracée, **perdues** si l'échantillon a dépassé son délai ou si le résultat ne peut être émis ;
- **créances clients et trésorerie** : facturation et encaissements décalés de plusieurs semaines, à anticiper avec le DAF ;
- **charges** : nouveaux prélèvements aux frais du laboratoire, prestataires de reprise, heures supplémentaires (environ 1 M€ à trois semaines) ;
- **risques et litiges** : pénalités et gestes commerciaux (environ 1,5 M€ à trois semaines), réclamations des clients dont les lots ont été bloqués ;
- **production des comptes** : le scénario se situe pendant l'établissement des comptes 2027 ; les données de facturation et d'activité de fin 2027 deviennent inaccessibles, ce qui retarde l'arrêté des comptes et sa présentation au fonds ;
- **continuité de l'exploitation** : un arrêt prolongé, avec la perte de grands comptes, poserait la question de la poursuite normale de l'activité ; son appréciation et la traduction dans les comptes relèvent du DAF et de l'UE 4.

*Conclusion et priorités* (item a-4). L'impact est **grave dès le premier jour et critique dès la première semaine** : la durée d'interruption admissible se compte en **heures** pour l'enregistrement et la traçabilité des échantillons périssables, en jours pour le reste. Ordre de reprise :
1. **dans les premières heures**, l'enregistrement et l'étiquetage traçables des échantillons dans les neuf laboratoires, en mode dégradé (fiches papier numérotées, à créer pour les quatre laboratoires rachetés), pour ne perdre aucun échantillon de microbiologie ni d'eaux ;
2. **en premier**, le logiciel de gestion de laboratoire et la chaîne acquisition, validation, diffusion pour la microbiologie des aliments et des eaux, dont dépendent les 300 industriels et les 40 grands comptes ; information des clients dès le premier jour ;
3. **ensuite**, les contaminants et allergènes, puis la facturation, retardée mais récupérable si les analyses sont tracées ;
4. **en dernier**, l'entrepôt de données et les sols et l'air, qui peuvent attendre.
L'analyse justifie d'isoler et d'éprouver les sauvegardes et de préparer ces procédures : c'est l'objet de la politique de sécurité révisée (question 3.4).

*b) L'outil d'IA de KALVÉDIS (1,5 point)*

*Apports* (item b-1). L'outil relève de l'**apprentissage automatique** (non supervisé) : il apprend ce qui est habituel et signale les écarts ; ce n'est pas une IA générative (F13 § 1).
- **Sur les résultats** : il détecte ce que personne ne regarde aujourd'hui (journal de 2 000 modifications jamais lu, annexe 3.1) : valeurs aberrantes pour un même client et un même point de prélèvement, séries recopiées, modifications après validation inhabituelles ; l'essai a déjà révélé trois modifications sans motif. Il agit sur l'intégrité des résultats, troisième objectif de « VELMORANE 2031 ».
- **Sur le réseau** : il a repéré la connexion nocturne non annoncée d'un fabricant ; il pourrait signaler tôt un chiffrement ou une copie massive de fichiers et réduire le délai de détection d'un rançongiciel, donc son impact.

*Limites* (item b-2).
- **Fausses alertes** : environ 360 des 400 alertes de l'essai, soit environ 90 %, étaient injustifiées ; « moins de 5 % après six mois » et « fiable à 99 % » sont des promesses commerciales non démontrées ; l'IA n'est **pas infaillible** : elle se trompe dans les deux sens et peut manquer une fraude discrète.
- **Charge et organisation** : personne n'est désigné pour examiner les alertes ; à l'échelle des neuf laboratoires, le volume deviendrait ingérable et les alertes finiraient ignorées.
- **Explicabilité** : une alerte sans raison ne permet ni de corriger ni de justifier une décision.
- **Données** : copier dix ans de résultats et de journaux chez l'éditeur expose des données confidentielles des clients et des données personnelles des salariés (identifiants des techniciens) ; minimisation et durée limitée du RGPD (annexe 3.6) ; dépendance envers l'éditeur.
- **Éthique** : le classement des techniciens par nombre d'alertes transformerait un outil de contrôle des résultats en outil de surveillance des personnes, injuste (une alerte n'est pas une faute) et rejeté par les techniciens.
- **Prévention** : l'outil détecte ; il ne remplace ni la séparation des tâches, ni les droits limités, ni des sauvegardes isolées et éprouvées.

*Conditions* (item b-3). Je retiendrais l'outil, après un essai prolongé, aux conditions suivantes :
- un **contrôle humain** organisé : un responsable désigné par laboratoire examine les alertes sur les résultats, la DSI celles du réseau ; aucune décision automatique ;
- un **objectif mesuré** : taux de fausses alertes et alertes justifiées suivis pendant six mois sur deux laboratoires, avant toute extension ;
- **aucun classement ni évaluation individuelle** des techniciens ; information des salariés et des représentants du personnel sur la finalité de l'outil ;
- **minimisation des données** : historique limité au nécessaire, pseudonymisation des identifiants, aucune réutilisation par l'éditeur pour ses autres clients, suppression en fin de contrat ; avis du délégué à la protection des données dès la conception ;
- **maîtrise de l'IA** : formation des personnes qui traitent les alertes, obligation en vigueur depuis le 2 février 2025 (AI Act, annexe 3.6) ; validation de l'usage par une instance désignée (question 3.5) ;
- l'outil vient **en complément** des contrôles internes (question 3.1) et de la politique de sécurité révisée (question 3.4).

**Réponses tolérées**
- Niveaux différents d'un cran, s'ils sont justifiés par l'échelle et par l'annexe (par exemple continuité au niveau 2 à un jour, si les nouveaux prélèvements sont discutés ; niveau 3 à une semaine pour la continuité, cinq jours ouvrés étant à la limite de l'échelle).
- Analyse présentée par processus (réception, analyse, validation, diffusion, facturation) plutôt que par horizon, si les trois dimensions et les durées sont couvertes.
- Mention, en une phrase, d'une durée de perte de données admissible ou d'un plan de continuité à formaliser, sans développement technique.
- Conclusion défavorable à l'outil en l'état, si les apports sont reconnus et les conditions d'un nouvel essai indiquées.

**Erreurs fréquentes**
- *Impact réduit au coût de l'attaque* ou à la seule perte de chiffre d'affaires, sans postes exposés ni continuité de l'exploitation (F10 § 7).
- *Écritures ou règles comptables développées*, chiffrage refait à la calculatrice — non attendus (`JUR-T07`).
- *Échelle non appliquée* ou impacts non datés, sans priorités de reprise (`JUR-T03`).
- *IA présentée comme infaillible* ou opportunités sans limites (`ET-19`) ; *IA générative confondue avec l'apprentissage automatique* (`ET-09`).
- *Surveillance des techniciens acceptée sans examen éthique* ; *système d'IA classé dans une catégorie de risque* alors que l'annexe l'exclut.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité | processus critiques, impacts dans le temps, durée d'interruption admissible, priorités de reprise ; rançongiciel | F12 § 0, § 4 et § 5 | notion de cours |
| Impact des risques du SI sur les états financiers | postes exposés, production des comptes, continuité de l'exploitation, sans calcul | F10 § 4 | notion de cours |
| ISO/IEC 27005:2022 ; EBIOS Risk Manager | gestion des risques ; méthode en cinq ateliers, citées comme démarches | `iso_27005_2022`, `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| IA de détection | apprentissage automatique, détection d'anomalies, risques (erreurs, biais, explicabilité, confidentialité, dépendance), contrôle humain | F13 § 1 à § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | minimisation, durée limitée, sécurité, protection dès la conception, délégué | `rgpd` ; F15 § 1 et § 4 | applicable depuis le 25/05/2018 |

---

### 3.4 – La révision et le pilotage de la politique de sécurité (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (confidentialité, intégrité, disponibilité, traçabilité ; objectifs, périmètre, principes, organisation, mesures ; indicateurs d'efficacité) ; `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ». Limites : aucune mise en œuvre technique, aucun paramétrage d'équipement, aucune démarche de certification, aucun test technique de sécurité ; ni dispositifs techniques de surveillance et de reprise développés, ni répartition détaillée des rôles dans des systèmes critiques ; NIS 2 non mobilisé.

**Annexes mobilisées** : annexe 3.4 (extraits de la politique de 2021, état de son application, échelle d'évaluation) et annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27005:2022, EBIOS Risk Manager, RGPD).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe, à partir des risques, les objectifs, le périmètre, les principes, l'organisation et les règles de sécurité, et qui se décline en charte et en procédures) ; trois insuffisances de la politique de 2021 relevées et justifiées (sans analyse des risques ni objectifs ; périmètre limité aux cinq laboratoires historiques ; aucune responsabilité ni revue ; prestataires ignorés ; règles techniques non appliquées) | 0,5 |
| a-2 | Trois risques identifiés (cause, événement, conséquence), évalués avec l'échelle de l'annexe 3.4 en justifiant probabilité et gravité (par exemple : accès à distance des prestataires, 3 × 4 = 12, critique ; rançongiciel par une clé USB ou la messagerie, 3 × 4 = 12, critique ; compromission de comptes de messagerie, 3 × 3 = 9, élevé) | 0,5 |
| a-3 | Objectifs (intégrité, disponibilité, confidentialité, traçabilité des résultats, reliés au troisième objectif de « VELMORANE 2031 ») et principes de la politique révisée (fondée sur les risques et revue, responsabilités désignées, moindre privilège et comptes nominatifs, sécurité des prestataires, protection des sauvegardes, gestion des incidents, sensibilisation ; règles techniques renvoyées à des procédures) | 0,5 |
| a-4 | Périmètre étendu : neuf laboratoires et siège, applications, postes des instruments, données ; laboratoires rachetés intégrés (diffusion, correspondant, calendrier) ; accès des prestataires encadrés (autorisation préalable, comptes nominatifs, trace, clauses de sécurité dans les contrats) | 0,5 |
| b-1 | Instances et responsabilités : présidente et comité de direction qui approuvent ; responsable de la sécurité du SI à désigner, rattaché à la présidente et distinct de l'exploitation de la DSI ; comité de sécurité ; correspondants dans chaque laboratoire ; rôle de la DSI, de la direction qualité, du délégué à la protection des données ; compte rendu annuel au comité stratégique où siège le fonds | 0,5 |
| b-2 | Revue (annuelle, après chaque incident majeur ou rachat ; revue de direction au sens d'ISO/IEC 27001:2022, en principe, sans démarche de certification) et résilience organisationnelle (cellule de crise, procédures de fonctionnement dégradé dans les neuf laboratoires, exercice sur table annuel, retours d'expérience, sensibilisation, réponse aux questionnaires des clients) | 0,5 |
| b-3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés à la politique révisée | 0,5 |

**Réponse attendue**

*a) De la politique de 2021 à la politique révisée (2 points)*

*Définition et insuffisances* (item a-1). Une **politique de sécurité du système d'information** est le document de référence, approuvé par la direction, qui fixe, à partir de l'analyse des risques, les **objectifs** de sécurité (confidentialité, intégrité, disponibilité et traçabilité de l'information), le **périmètre**, les **principes**, l'**organisation** (rôles et responsabilités) et le **dispositif de contrôle** ; elle se décline en charte opposable aux utilisateurs et en procédures (F12 § 1). La politique de 2021 en présente trois insuffisances majeures :
- **elle ne repose sur aucune analyse des risques** : rédigée à partir d'un modèle, elle aligne des règles techniques sans objectifs ni priorités ; rien sur l'intégrité des résultats, enjeu principal d'un laboratoire ;
- **son périmètre est dépassé** : cinq laboratoires et le siège, alors que neuf laboratoires existent ; les quatre laboratoires rachetés (environ 250 salariés) ne l'ont jamais reçue ; les prestataires, qui accèdent pourtant aux serveurs et aux instruments, en sont absents ;
- **personne n'en répond** : aucun responsable de la sécurité, aucune revue depuis 2021, jamais présentée au comité de direction ; « appliquée par l'ensemble du personnel », elle ne l'est pas (dérogations USB sur environ 60 % des postes, sans liste ni décideur), et elle ne prévoit rien en cas d'incident.

*Trois risques évalués* (item a-2).

| Risque (cause → événement → conséquence) | Probabilité | Gravité | Niveau |
|---|---|---|---|
| **R1 – Accès à distance des prestataires non maîtrisés** : une vingtaine de fabricants et l'éditeur se connectent avec leurs propres outils, sans autorisation ni trace, un mot de passe commun à tous les clients d'un fabricant → intrusion par un prestataire compromis ou modification non annoncée d'un poste d'instrument ou d'un serveur → résultats faux ou arrêt de laboratoires | 3 : accès quotidiens et non contrôlés ; une connexion non annoncée a déjà été vue | 4 : résultats faux diffusés ou arrêt de plusieurs laboratoires | **12, critique** |
| **R2 – Rançongiciel introduit par une clé USB ou la messagerie** : dérogations USB sur 60 % des postes, deux postes infectés en 2027, sauvegardes sur le serveur du siège → chiffrement des logiciels de gestion de laboratoire et des sauvegardes → arrêt des neuf laboratoires pendant des jours (annexe 3.3) | 3 : deux postes infectés en 2027, mais aucun chiffrement des serveurs à ce jour | 4 : arrêt de plusieurs laboratoires plusieurs jours | **12, critique** |
| **R3 – Compromission de comptes de messagerie** : hameçonnage, aucune protection supplémentaire des comptes → compte utilisé contre les clients ou lecture de rapports confidentiels → données confidentielles exposées, confiance des clients atteinte | 3 : un compte piraté en 2027 | 3 : données confidentielles exposées, 300 clients touchés | **9, élevé** |

*Objectifs et principes de la politique révisée* (item a-3).
- **Objectifs**, tirés du troisième objectif de « VELMORANE 2031 » : garantir l'**intégrité** et la **traçabilité** des résultats (aucun résultat modifié sans trace), la **disponibilité** des laboratoires (fonctionnement dégradé possible, reprise dans un délai fixé par l'analyse d'impact) et la **confidentialité** des données des clients et des données personnelles (RGPD, annexe 3.6).
- **Principes** :
  - **fondée sur l'analyse des risques**, mise à jour chaque année avec une démarche reconnue (ISO/IEC 27005:2022 ou EBIOS Risk Manager, annexe 3.6) ;
  - **approuvée et portée par la direction**, avec des responsabilités nommées ;
  - **moindre privilège et comptes nominatifs** : chacun n'a que les droits utiles, aucune session ni aucun mot de passe partagé ;
  - **aucune confiance par défaut** envers un prestataire ou un support amovible : tout accès est autorisé, limité dans le temps et tracé ;
  - **protection et essai des sauvegardes**, isolées des serveurs ;
  - **gestion des incidents** : signalement, traitement, retour d'expérience ;
  - **sensibilisation** de tous les salariés, y compris dans les laboratoires ;
  - une politique **courte et stable**, qui renvoie les règles techniques (mots de passe, verrouillage) à des procédures et à une charte d'utilisation.

*Périmètre étendu* (item a-4).
- **Tous les sites et tous les actifs** : le siège et les **neuf laboratoires** ; les trois logiciels de gestion de laboratoire, les deux progiciels, le portail, l'entrepôt, la messagerie et la bureautique en nuage ; les **postes reliés aux instruments** ; les données des clients et des salariés.
- **Laboratoires rachetés** : la politique s'applique dès son adoption ; un correspondant sécurité est désigné dans chacun ; diffusion et sensibilisation dans les trois mois ; un état des écarts (règles de l'ancien propriétaire) et un calendrier de mise en conformité ; tout futur rachat intègre la sécurité dès la reprise.
- **Prestataires** (fabricants d'instruments, éditeur, consultants) : accès à distance ouverts sur demande et après autorisation de la DSI et du laboratoire, pour une durée limitée, avec un compte nominatif propre à VELMORANE Analyses et un mot de passe unique ; interventions tracées et compte rendu remis ; aucun outil installé sans accord ; clauses de sécurité et d'information préalable ajoutées aux contrats de maintenance au renouvellement ; relations avec les fournisseurs et contrôle des accès sont des mesures prévues par la norme ISO/IEC 27001:2022 (annexe 3.6), mobilisée sans démarche de certification.

*b) Le pilotage de la politique révisée (1,5 point)*

*Instances et responsabilités* (item b-1).
- **Présidente et comité de direction** : approuvent la politique et le niveau de risque accepté, arbitrent les moyens ; un **compte rendu annuel au comité stratégique**, où siège ARDESCAL Partenaires, répond à sa demande d'une politique « à jour et pilotée ».
- **Responsable de la sécurité du SI**, à désigner : pilote la politique, l'analyse des risques, les incidents et la sensibilisation ; **rattaché à la présidente** et non au responsable de l'exploitation de la DSI, pour garder son indépendance envers ceux qui administrent les systèmes qu'il contrôle.
- **Comité de sécurité** trimestriel : responsable de la sécurité du SI, DSI, directeur des opérations des laboratoires, directrice qualité (intégrité des résultats), délégué à la protection des données, un directeur de laboratoire racheté.
- **Correspondants sécurité** dans chaque laboratoire ; la **DSI** met en œuvre les mesures ; les **prestataires** s'engagent par contrat ; chaque **salarié** applique la charte.

*Revue et résilience organisationnelle* (item b-2).
- **Revue** : chaque année et après tout incident majeur, tout rachat ou tout changement important du SI ; revue de direction qui examine les risques, les incidents, les indicateurs et l'avancement du plan de traitement (logique d'amélioration continue d'ISO/IEC 27001:2022, en principe).
- **Résilience organisationnelle** : cellule de crise définie (présidente, DSI, responsable de la sécurité du SI, opérations, qualité, commercial, communication) avec un annuaire hors du SI ; procédures de **fonctionnement dégradé** dans les neuf laboratoires (enregistrement papier traçable des échantillons, priorités de l'analyse d'impact de la question 3.3) ; information des clients prête à l'emploi ; **exercice sur table chaque année**, suivi d'un retour d'expérience ; sensibilisation de tous les salariés ; réponse aux questionnaires des vingt grands clients à partir de la politique révisée.

*Deux indicateurs* (item b-3).

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'interventions à distance des prestataires autorisées et tracées | interventions à distance des fabricants d'instruments et de l'éditeur ouvertes après autorisation et enregistrées / interventions à distance constatées × 100 | registre des autorisations d'intervention tenu par la DSI, rapproché du journal des connexions à distance et des comptes rendus des prestataires | mensuelle (comité de sécurité), synthèse annuelle au comité stratégique | 100 % des interventions à fin 2028, contre aucune trace en 2027 | processus |
| Taux de réalisation à l'échéance des mesures de traitement des risques élevés et critiques | mesures du plan de traitement des risques élevés ou critiques réalisées à leur échéance / mesures de ce plan arrivées à échéance × 100 | registre des risques et plan de traitement tenus par le responsable de la sécurité du SI | trimestrielle (comité de sécurité), annuelle (revue de direction et comité stratégique) | au moins 90 % dès 2029 ; aucun risque critique sans mesure engagée | gouvernance |

**Réponses tolérées**
- Autres insuffisances justifiées par l'annexe (aucune procédure en cas d'incident ; règles techniques détaillées mais non contrôlées ; sauvegardes non protégées).
- Autres risques tirés de l'annexe 3.4 (dérogations USB sans décideur ; laboratoires rachetés hors de toute règle), avec une évaluation différente d'un niveau si elle est justifiée.
- Responsable de la sécurité du SI rattaché à un autre membre du comité de direction (directeur des opérations, DAF), si son indépendance envers l'exploitation de la DSI est garantie ; fonction confiée à un prestataire à temps partiel, si un interlocuteur interne est nommé.
- Autres indicateurs complets : part des laboratoires couverts par la politique révisée (diffusion, correspondant, écarts traités), cible 9 sur 9 ; part des salariés sensibilisés dans l'année ; part des postes sans dérogation USB ; nombre d'incidents de sécurité déclarés et traités dans le délai.

**Erreurs fréquentes**
- *Politique de sécurité confondue avec la charte d'utilisation* ou réduite à des règles techniques (`ET-27`).
- *Risques non évalués avec l'échelle fournie*, ou mesures sans lien avec un risque (`JUR-T03`).
- *Responsable de la sécurité du SI présenté comme un technicien* ou placé sous l'exploitation de la DSI (`ET-15`).
- *Norme, méthode et solution confondues* (ISO/IEC 27001 présentée comme un outil, EBIOS Risk Manager comme une norme) (`ET-01`, `JUR-S06`).
- *Démarche de certification, paramétrage d'équipement ou test technique de sécurité proposés* ; *NIS 2 mobilisée* — non attendus (`JUR-T07`).
- *Indicateurs incomplets* (sans source, sans cible ou sans axe) (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI, CID et traçabilité, acteurs | objectifs, périmètre, principes, organisation, contrôle ; responsable de la sécurité du SI indépendant de la production ; délégué à la protection des données | F12 § 1 ; F15 § 1 | notion de cours |
| ISO/IEC 27001:2022 | engagement de la direction, rôles, appréciation et traitement des risques, revue de direction, amélioration continue, fournisseurs, accès, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 ; EBIOS Risk Manager | appréciation et traitement des risques | `iso_27005_2022`, `ebios_rm_1_5` ; F12 § 2 | en vigueur |
| Gestion des incidents et de crise | cellule de crise, retour d'expérience, exercices | F12 § 4 et § 5 | notion de cours |
| RGPD | sécurité et confidentialité des données personnelles | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.5 – Des données de durabilité fiables et une gouvernance responsable du SI (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD, ESRS » (exigences de collecte, de traçabilité et de fiabilité des données de durabilité ; rôle du SI et de la DSI ; statut de l'entité fourni par l'énoncé) ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété ». Limites : aucun assujettissement à déterminer, aucun code ni point de données des normes, aucune vérification de l'état de durabilité (UE 4) ; aucun calcul d'empreinte ; aucun chiffre d'étude nationale.

**Annexes mobilisées** : annexe 3.5 (demandes du fonds et des clients, localisation des données, trois questions internes), annexe 3.6 (CSRD, ESRS, VSME, RGPD, AI Act) et annexe 1.1 (quatrième objectif de « VELMORANE 2031 », fonds au comité stratégique, logiciels, portail).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Cadres présentés en principe : la CSRD impose aux entreprises de son champ un état de durabilité selon les ESRS, fondé sur la double matérialité et couvrant la chaîne de valeur, avec des informations fiables et vérifiables ; la norme volontaire VSME (module de base, module complet) s'adresse aux entreprises qui n'y sont pas tenues ; VELMORANE Analyses n'est pas tenue de publier (fait donné) | 0,5 |
| a-2 | Implications pour VELMORANE Analyses : rapport VSME demandé par le fonds ; questionnaires des clients au titre de leur chaîne de valeur, auxquels le plafond permet de répondre par les informations de la norme et de refuser le surplus (liste nominative, émissions des fournisseurs), d'autant que la liste nominative touche des données personnelles ; résultats d'analyse utilisés comme preuves, qui relèvent de la prestation et exigent une traçabilité complète | 0,5 |
| a-3 | Rôle du SI pour fiabiliser les données transmises : inventaire des données et de leurs sources, définitions communes, collecte automatisée depuis les progiciels et le prestataire de paie plutôt que des tableurs, contrôles et piste d'audit, propriétaires désignés, historique des corrections des résultats ; DSI architecte de la collecte et garante de la traçabilité, sans confusion avec un vérificateur | 0,5 |
| b-1 | Gouvernance du SI orientée RSE définie (intégration des enjeux environnementaux, sociaux et éthiques dans les décisions sur le SI, au sein de la gouvernance globale, et non en ajout marginal) ; organisation proposée : membre du comité de direction responsable, comité du numérique responsable, politique ou charte, lien avec « VELMORANE 2031 » et compte rendu au fonds | 0,5 |
| b-2 | Mesure pour l'inclusion (accessibilité du portail clients évaluée et corrigée, exigence dans les projets) et mesure pour l'éthique (usages de l'IA inventoriés et validés, interdiction du classement des techniciens, contrôle humain, information des salariés), chacune appliquée au cas | 0,5 |
| b-3 | Mesure pour la sobriété appliquée au cas et distinguée de la seule économie d'énergie (durée d'usage des postes allongée selon leur état, reconditionnement ou réemploi ; rapport diffusé une seule fois, sans impression systématique ; données copiées chez KALVÉDIS limitées au nécessaire) | 0,5 |

**Réponse attendue**

*a) CSRD, ESRS, VSME et rôle du SI (1,5 point)*

*Les cadres en principe* (item a-1). La **CSRD** (directive (UE) 2022/2464, modifiée en 2025 et en 2026) impose aux entreprises de son champ de publier un **état de durabilité** établi selon les **ESRS** (révisées par le règlement délégué (UE) 2026/1563, applicables aux exercices ouverts à compter du 1er janvier 2027) : fondé sur la **double matérialité** (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise), il couvre la **chaîne de valeur**, donc des informations venant des fournisseurs et des prestataires ; les informations doivent être pertinentes, fidèles, comparables, compréhensibles et vérifiables. Les ESRS comprennent des normes transversales et des normes thématiques (environnement, social, gouvernance). La **norme volontaire VSME** (règlement délégué (UE) 2026/1560) permet aux entreprises qui n'y sont pas tenues, comme VELMORANE Analyses, de présenter leurs informations de durabilité de façon proportionnée : un module de base, préalable, et un module complet, sans avis d'assurance exigé (annexe 3.6 ; fiche commune § 2 et § 5).

*Ce que cela implique pour VELMORANE Analyses* (item a-2).
- **Aucune obligation de publication** : VELMORANE Analyses n'a pas d'état de durabilité à publier ; aucun assujettissement n'est à déterminer.
- **Le fonds** : le rapport selon la norme VSME (modules de base et complet, exercice 2027, d'ici le 30 juin 2028) est une démarche volontaire, demandée par l'actionnaire ; il porte sur des données aujourd'hui dispersées (énergie, émissions estimées, déchets, effectif, accidents, formation).
- **Les clients**, pour leur propre état de durabilité, interrogent VELMORANE Analyses en tant qu'entreprise de leur chaîne de valeur ; ils sont tenus de publier (fait donné). Pour les exercices commençant à compter du 1er janvier 2027, elle est **protégée par le plafond** (annexe 3.6) : elle peut répondre par les informations de la norme volontaire, et un seul rapport VSME servira à la fois au fonds et aux 25 clients ; elle peut **refuser** le surplus demandé au titre de la durabilité, comme le détail des émissions de ses fournisseurs. La **liste nominative** des salariés formés est en outre une demande de données personnelles que rien ne justifie : une donnée agrégée suffit (minimisation, RGPD, annexe 3.6).
- **Les résultats d'analyse utilisés comme preuves** par douze clients ne relèvent pas de ce plafond : ces résultats leur appartiennent déjà, puisqu'ils figurent dans les rapports d'essais remis au titre de leurs contrats d'analyse ; ils sont donc demandés à un autre titre que l'information en matière de durabilité, que le plafond ne vise pas (annexe 3.6), même si les clients s'en servent pour étayer leurs informations sur la pollution et sur l'eau. L'enjeu est leur **fiabilité** : un résultat corrigé sans trace (annexe 3.1) fragiliserait l'état de durabilité du client et la confiance qu'il accorde à VELMORANE Analyses. C'est aussi une occasion commerciale : fournir l'historique de trois ans, avec la méthode, la date, le statut d'accréditation et les corrections, sous une forme traçable.

*Le rôle du système d'information* (item a-3). La DSI est l'**architecte de la collecte** et la **garante de la traçabilité** des données de durabilité ; elle n'en est ni l'auteur métier ni le vérificateur (F14 § 2) :
- **inventorier** les données demandées (énergie, déchets, social, résultats), leur source et leur **propriétaire** métier (services généraux, responsables de site, ressources humaines, direction qualité) ;
- fixer des **définitions communes** (unités, périmètre des neuf sites, ce qu'est un déchet dangereux ou un accident retenu), aujourd'hui différentes d'un tableur à l'autre ;
- **automatiser la collecte** depuis les deux progiciels, l'outil de facturation du laboratoire racheté en 2027 et les fichiers du prestataire de paie, plutôt que des tableurs ressaisis ; centraliser les données dans un référentiel unique pour le rapport ;
- **contrôler** les données (cohérence d'une année sur l'autre, contrôles de complétude par site) et conserver une **piste d'audit** des calculs et des estimations, pour que chaque chiffre du rapport soit justifiable devant le fonds ;
- pour les résultats transmis aux clients : **historique complet des corrections** dans les trois logiciels (versions, motif, auteur), lien avec la méthode et le statut d'accréditation ; les contrôles de la question 3.1 et le registre des empreintes de la question 3.2 y contribuent.

*b) Une gouvernance du SI orientée RSE (1,5 point)*

*Définition et organisation* (item b-1). Une **gouvernance du système d'information orientée RSE** intègre les enjeux environnementaux, sociaux et éthiques dans les décisions sur le SI (choix des projets, achats, usages, données), au même titre que la valeur, les coûts et les risques, au sein de la gouvernance globale du SI et non comme un ajout marginal. Pour VELMORANE Analyses :
- un **membre du comité de direction** répond du numérique responsable, comme le demande le fonds : le DSI, en binôme avec la responsable RSE ;
- un **comité du numérique responsable**, deux fois par an : DSI, responsable RSE, directrice qualité, délégué à la protection des données, un directeur de laboratoire, un représentant des techniciens ; il valide les usages de l'IA, suit les mesures et prépare le volet numérique du rapport VSME ;
- une **politique du numérique responsable**, déclinée en charte pour les salariés, rattachée au quatrième objectif de « VELMORANE 2031 » et présentée chaque année au comité stratégique.

*Inclusion et éthique* (item b-2).
- **Inclusion – rendre le portail clients accessible** : faire évaluer le portail au regard d'un référentiel d'accessibilité reconnu, corriger les défauts relevés en commençant par la consultation et le téléchargement des rapports, et inscrire l'accessibilité dans les exigences de tout nouveau service numérique destiné aux clients ; répondre à la collectivité cliente avec le résultat de l'évaluation.
- **Éthique – encadrer les usages de l'IA** : inventaire des usages de l'IA et validation de chacun par le comité avant tout déploiement ; pour l'outil de KALVÉDIS, **interdiction du classement des techniciens** : les alertes portent sur des résultats, pas sur des personnes, et sont examinées par un humain ; information des salariés et des représentants du personnel ; avis du délégué à la protection des données ; formation des utilisateurs à la maîtrise de l'IA (AI Act, annexe 3.6).

*Sobriété* (item b-3). La **sobriété** interroge d'abord le besoin, avant l'efficacité énergétique (F14 § 3) :
- **postes de travail** : remplacer chacun des quelque 450 postes du siège et des laboratoires historiques selon son état et non plus par lot complet tous les quatre ans, viser une durée d'usage plus longue, réemployer ou reconditionner les postes retirés : la fabrication des équipements pèse lourd dans l'empreinte du numérique ;
- **rapports d'essais** : dans les laboratoires historiques, une seule diffusion par le portail, avec une simple notification au client, et la fin de l'impression systématique pour les classeurs ;
- **données** : ne copier chez KALVÉDIS, si l'outil est retenu, que l'historique nécessaire, sans dupliquer dix ans de données.

Indicateurs possibles, à intégrer au suivi du numérique responsable : durée moyenne d'usage des postes ; part des rapports imprimés.

**Réponses tolérées**
- Rapport VSME limité au module de base pour la première année, si la demande du fonds (module complet) et la préparation de la seconde année sont discutées.
- Plafond de la chaîne de valeur présenté comme une faculté de refus plutôt que comme une protection, si la réponse aux clients par les informations de la norme est proposée.
- Responsabilité du numérique responsable confiée à un autre membre du comité de direction (directeur des opérations, DAF), si la DSI reste l'architecte des données.
- Autres mesures justifiées : inclusion par la formation des techniciens des laboratoires rachetés aux outils numériques ; éthique par une règle de transparence envers les clients sur l'usage de l'IA dans le contrôle des résultats ; sobriété par l'écoconception du portail.

**Erreurs fréquentes**
- *Assujettissement de VELMORANE Analyses à la CSRD recherché ou calculé*, ou codes et points de données des normes cités — non attendus (`ET-41`).
- *CSRD réduite à un rapport annuel* ; *rôle de la DSI confondu avec celui d'un vérificateur* (`ET-17`).
- *Toutes les demandes des clients acceptées sans examen*, ou au contraire résultats d'analyse refusés au nom du plafond.
- *Sobriété réduite à l'économie d'énergie* ou à des gestes individuels (`ET-12`) ; *empreinte limitée à l'électricité*, fabrication des postes oubliée (`ET-38`).
- *Gouvernance RSE réduite à une liste d'actions*, sans instance ni responsable (`JUR-T01`) ; *chiffre d'étude nationale ou calcul d'empreinte introduits*.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | état de durabilité des entreprises du champ, chaîne de valeur, informations vérifiables, en principe | `csrd`, `csrd_omnibus` ; fiche commune § 2, § 3 et § 5 | en vigueur |
| ESRS révisées | architecture : normes transversales et thématiques, double matérialité | `esrs_2026` ; fiche commune § 2 | applicables aux exercices ouverts à compter du 01/01/2027 |
| Norme volontaire VSME | modules de base et complet, plafond de la chaîne de valeur, droit de refus | `vsme` ; `ue4/fiches/F12` § 4, § 29 et § 31 | en vigueur |
| Rôle de la DSI dans les données de durabilité ; gouvernance orientée RSE ; sobriété | architecte de la collecte et garant de la traçabilité ; inclusion, éthique ; durée de vie des équipements | F14 § 0, § 2 et § 3 | notion de cours |
| RGPD ; AI Act | minimisation ; maîtrise de l'IA, en principe | `rgpd`, `ai_act` ; F15, F13 § 4 | applicables (25/05/2018 ; 02/02/2025) |
