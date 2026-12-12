# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 84 — Dossier 3 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0, analyse d'impact sur les états financiers ; § 3.1 et § 3.2, séparation des tâches, habilitations et traçabilité ; § 4, impact des risques SI sur les états financiers, sans calcul comptable), F12 sécurité et résilience (§ 0 et § 1, CID et traçabilité, acteurs ; § 2, référentiels ; § 3, architecture de confiance, Zero Trust, IAM et MFA, micro-segmentation ; § 4, BIA, continuité et ISO 22301 ; § 5, menaces, dont le changement frauduleux de coordonnées bancaires), F14 numérique responsable (§ 1, empreinte et effet rebond ; § 2, loi REEN et RGESN ; § 3, Green IT et sobriété, actions par domaine ; § 4, indicateurs ; § 5, cloud et centres de données), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 4, protection dès la conception ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 54 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'analyse d'impact d'une erreur de répartition et les référentiels | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers ; `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 4 |
| 3.2 L'architecture de confiance du portail des membres et la gouvernance des systèmes critiques | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 4 |
| 3.3 Le Green IT des traitements de masse et la transition numérique responsable | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 4 |
| **Dossier 3 – Sécuriser les versements aux auteurs et rendre plus sobre le traitement des écoutes** |  | **12** |

Répartition indicative : connaissances (analyse d'impact sur l'activité, nature des trois référentiels, architecture de confiance et Zero Trust, Green IT et sobriété : items 3.1 a-1, 3.2 a-1 et 3.3 a-1, en partie appliqués au cas, et une part des items 3.1 b) environ 2 points ; analyse des annexes et recommandations environ 10 points, soit environ 83 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 3.1 – L'analyse d'impact d'une erreur de répartition et les référentiels (4 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » ; `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. ». Limites : l'analyse identifie les processus, les échéances et les postes exposés, sans écriture, sans règle comptable, sans audit légal et sans chiffrage au-delà des montants de l'annexe (la quantification des impacts sur les comptes relève de l'UE 4) ; référentiels en principe, sans démarche de reconnaissance formelle d'une norme ; aucune analyse juridique du RGPD ; aucun droit de la propriété intellectuelle (les règles de répartition sont des faits donnés).

**Annexes mobilisées** : annexe 3.1 (origine de la note, scénario, remarques du directeur administratif et financier, référentiels évoqués, échelle d'impact), annexe 3.4 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (quatre répartitions par an, 220 M€ de droits perçus, frais de gestion d'environ 22 M€, 15 M€ de droits en attente, assemblée générale, conseil d'administration, application de gestion des droits de 2003 et ses deux développeurs).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Analyse d'impact sur l'activité définie (conséquences d'une interruption ou d'une dégradation d'un processus, appréciées sur plusieurs axes et dans le temps, avec une échelle, pour hiérarchiser les processus et fixer les mesures de continuité) et appliquée : ici, une atteinte à l'intégrité des données de répartition, et non une panne | 0,5 |
| a-2 | Axe des processus évalué au niveau 4 et justifié (environ 12 000 auteurs touchés, plus de 10 000 ; processus de répartition, de versement, d'information des auteurs et de relation avec eux touchés ; conseil d'administration saisi) | 0,5 |
| a-3 | Axe de la continuité de service évalué au niveau 4 et justifié (répartition de juin fausse, répartition de septembre retardée d'environ trois semaines ; état du calcul non conservé, deux seuls développeurs) | 0,5 |
| a-4 | Axe des états financiers évalué au niveau 3 et justifié (environ 4 M€ mal attribués, perte estimée à 0,5 M€ ; avance de trésorerie, dettes par auteur faussées, situation au 30 juin et comptes 2028, coût de la correction supporté par les frais de gestion), sans écriture ni règle comptable | 0,5 |
| a-5 | Conclusion : niveau 4, critique, le plus élevé des trois axes ; la répartition est un processus critique ; mesures de prévention, de détection avant le versement et de reprise qui en découlent | 0,5 |
| b-1 | ISO/IEC 27001:2022 : norme d'exigences d'un système de management de la sécurité de l'information ; apport (le risque d'intégrité traité dans une démarche d'appréciation et de traitement des risques, mesures de l'annexe A) et une mesure appliquée (validation à deux des paramètres, séparation des tâches, traçabilité des changements) | 0,5 |
| b-2 | ISO 22301:2019 : norme d'exigences d'un système de management de la continuité d'activité ; apport (analyse d'impact, stratégies et plans de continuité, exercices) et une mesure appliquée (conserver l'état de chaque répartition pour pouvoir la recalculer, procédure de répartition corrective exercée) | 0,5 |
| b-3 | RGPD : règlement européen, qui s'impose ; apport (données des auteurs protégées par des mesures de sécurité appropriées, dont leur intégrité ; registre des violations, notification si risque) et une mesure appliquée (délégué à la protection des données associé, relevés rectifiés et auteurs informés) ; combinaison des trois référentiels | 0,5 |

**Réponse attendue**

*3.1 a) – L'analyse d'impact du scénario redouté*

L'**analyse d'impact sur l'activité** (BIA) identifie les processus de l'organisation et apprécie, pour chacun, les conséquences de son interruption ou de sa dégradation, sur plusieurs axes (activité et clients, continuité, finances, conformité, image) et dans le temps, à l'aide d'une échelle partagée ; elle permet de désigner les processus critiques, de fixer les délais et les pertes de données admissibles et de choisir les mesures de continuité et de reprise (F12 § 4). Elle se distingue de l'analyse des risques, qui croise la probabilité et la gravité : ici, seule la gravité de l'impact est demandée. Le scénario de VOXARIANE n'est pas une panne mais une **atteinte à l'intégrité** des données de la répartition : les systèmes fonctionnent, mais ils produisent un résultat faux, versé et diffusé avant d'être découvert (a-1).

**Les trois axes, évalués avec l'échelle de l'annexe 3.1 E** :

| Axe | Faits de l'annexe | Niveau |
|---|---|---|
| **Processus et auteurs** (a-2) | environ 3 000 auteurs trop payés et 9 000 lésés, soit environ 12 000 auteurs, plus de 10 000 et deux sur cinq des 30 000 auteurs payés ; relevés faux mis en ligne et envoyés ; processus touchés : calcul de la répartition (documentation et répartitions, DSI), versement (direction administrative et financière, progiciel de gestion financière), information des auteurs (portail, relevés), relation avec les auteurs (appels en plus des quelque 400 habituels par semaine), retenue des trop-perçus sur les répartitions suivantes ; conseil d'administration nécessairement saisi, confiance des associés atteinte | **4 – critique** |
| **Continuité de service** (a-3) | répartition de juin fausse ; l'état des données et des paramètres au jour du calcul n'est pas conservé, il faut six semaines pour le reconstituer ; la correction ne peut venir qu'avec la répartition de septembre, elle-même retardée d'environ trois semaines ; tout repose sur les deux développeurs de l'application de 2003, mobilisés à la fois par le recalcul et par la préparation de septembre : deux répartitions successives sont touchées | **4 – critique** |
| **États financiers** (a-4) | environ 4 M€ mal attribués, entre 1 et 5 M€, sur environ 50 M€ répartis, soit moins d'un dixième ; perte estimée à environ 0,5 M€, entre 0,1 et 1 M€ ; le total des dettes envers les auteurs ne change pas, mais leur détail par auteur est faux ; payer les lésés sans attendre suppose d'avancer environ 4 M€ sur la trésorerie, près d'un cinquième des frais de gestion annuels, avant de récupérer lentement les trop-perçus ; la perte et le coût de la correction (recalcul, appels, relevés refaits) pèsent sur le fonctionnement financé par les frais de gestion, à rebours de l'objectif de 8 % ; échéances touchées : situation au 30 juin présentée au conseil d'administration en septembre, comptes de l'exercice 2028 arrêtés au printemps 2029, dans lesquels les sommes à récupérer et la perte devront être traitées, sans que la règle applicable soit à exposer ici | **3 – grave** |

**Conclusion** (a-5) : le niveau d'impact du scénario est le plus élevé des trois, soit **4, critique**. La répartition est donc un **processus critique** au sens de l'échelle du comité de direction, et le scénario révèle trois faiblesses à traiter :
- **prévention** : aucun paramètre ne devrait être utilisé sans avoir été relu et validé par la direction de la documentation et des répartitions, qui connaît les règles votées, distincte du développeur qui le saisit ;
- **détection avant le versement** : une comparaison automatique de chaque répartition avec la précédente (écarts de montant par auteur et par source au-delà d'un seuil) aurait signalé des montants dix fois supérieurs à l'habitude avant le 15 juin, au lieu de trois semaines après ; le quasi-incident du 14 mars montre que la détection repose aujourd'hui sur le hasard ;
- **reprise** : conserver, pour chaque répartition, les données et les paramètres utilisés, afin de pouvoir la recalculer en quelques jours, et ne plus dépendre de deux personnes.
Le temps aggrave l'impact : plus la découverte est tardive, plus les relevés circulent, plus les sommes versées en trop sont dépensées et difficiles à récupérer.

*3.1 b) – L'apport des trois référentiels*

| Référentiel | Nature | Apport à la maîtrise du risque | Mesure à laquelle il conduit |
|---|---|---|---|
| **ISO/IEC 27001:2022** (b-1) | norme internationale d'exigences, d'application volontaire, pour un système de management de la sécurité de l'information | traiter l'erreur de répartition comme un risque d'**intégrité** de l'information, dans une démarche continue d'appréciation et de traitement des risques, approuvée par la direction ; s'appuyer sur les mesures de l'annexe A (organisationnelles, liées aux personnes, physiques et technologiques), par exemple la séparation des tâches, la maîtrise des changements et la journalisation | paramètres saisis par une personne et validés par une autre, de la direction de la documentation et des répartitions ; chaque changement tracé (qui, quand, quelle valeur) ; comparaison automatique avec la répartition précédente avant tout versement |
| **ISO 22301:2019** (b-2) | norme internationale d'exigences, d'application volontaire, pour un système de management de la continuité d'activité | partir de l'analyse d'impact pour désigner la répartition comme activité prioritaire, fixer le délai admissible pour corriger une répartition fausse et la perte de données admissible, prévoir les moyens de reprise et les éprouver par des exercices | conservation de l'état de chaque répartition (données et paramètres) ; procédure écrite de répartition corrective, avec un délai cible ; au moins deux personnes capables de recalculer ; exercice annuel de recalcul d'une répartition passée |
| **RGPD** (b-3) | règlement européen, applicable directement depuis le 25/05/2018 : une obligation, et non un choix | les montants dus à chaque auteur, ses relevés et ses coordonnées bancaires sont des données personnelles, protégées par des mesures de sécurité appropriées, qui couvrent aussi leur intégrité ; un incident qui les touche est documenté dans le registre des violations et notifié à l'autorité de contrôle dans les 72 heures s'il présente un risque pour les personnes (annexe 3.4) | délégué à la protection des données associé dès la découverte, qui apprécie avec la direction les suites à donner ; relevés rectifiés et auteurs informés de l'erreur et de sa correction |

**Combinaison** (b-3) : le RGPD est une obligation qui fixe un résultat (des données des auteurs protégées) sans dire comment l'atteindre ; ISO/IEC 27001:2022 fournit le cadre de management des risques de sécurité dans lequel inscrire ce risque et ses mesures ; ISO 22301:2019 y ajoute la préparation à l'incident et la reprise. Les deux normes s'articulent (même logique de système de management, d'amélioration continue et d'engagement de la direction) ; VOXARIANE peut s'en inspirer sans chercher à les faire reconnaître formellement. Aucune ne règle à elle seule le problème : ce sont des normes et un texte, non des solutions.

**Réponses tolérées**
- Niveau 3 pour la continuité si le candidat retient que la répartition de septembre pourrait être versée à temps sans la correction, à condition de le justifier ; le niveau du scénario reste 4.
- Prise en compte, dans l'axe des états financiers, de l'avance de 4 M€ comme montant exposé : niveau 3 maintenu, puisque l'avance porte sur les mêmes 4 M€.
- Présentation de l'analyse d'impact dans le temps (le jour du versement, à la découverte, à la répartition de septembre, à l'arrêté des comptes 2028).
- Autre référentiel juste, cité correctement et appliqué, à la place de l'un des trois si les deux autres sont traités (méthode d'analyse des risques, référentiel de gouvernance du SI).

**Erreurs fréquentes**
- *Analyse d'impact confondue avec l'analyse des risques* (probabilité × gravité) ou *réduite à une panne*, sans voir que le scénario touche l'intégrité des données (`JUR-T01`).
- *Échelle non appliquée*, niveaux affirmés sans faits de l'annexe, ou niveaux des trois axes additionnés au lieu de retenir le plus élevé (`JUR-T08`).
- *Écritures, règles comptables ou chiffrage d'une dépréciation* exposés — non attendus ; *glissement vers l'audit légal* (`ET-34`).
- *Norme, référentiel et solution confondus* : « installer ISO 27001 », RGPD présenté comme une norme volontaire, ou démarche de reconnaissance formelle décrite (`JUR-S06`, `ET-01`).
- *Analyse juridique du RGPD* ou *référentiels cités sans mesure appliquée au scénario* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité, continuité | BIA, processus critique, reprise, exercices | F12 § 4 | notion de cours |
| Impact des risques SI sur les états financiers | postes exposés, échéances, sans calcul comptable | F10 § 0 et § 4 | notion de cours |
| Séparation des tâches et traçabilité | saisie et validation distinctes, journal des changements | F10 § 3.1 et § 3.2 | notion de cours |
| ISO/IEC 27001:2022 | SMSI, appréciation et traitement des risques, 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | sécurité des données, violation de données, registre, notification en 72 heures | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.2 – L'architecture de confiance du portail des membres et la gouvernance des systèmes critiques (4 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : aucune mise en œuvre technique, aucun paramétrage d'équipement, aucun essai technique de sécurité ; aucune démarche de reconnaissance formelle d'une norme ; aucune analyse juridique des contrats des prestataires ; NIS 2 n'est pas un thème ; pouvoirs des instances donnés comme des faits ; aucun droit du travail.

**Annexes mobilisées** : annexe 3.2 (détournements de 2027, constats de la DSI, responsabilités, demande de la directrice générale), annexe 3.4 (RGPD) et annexe 1.1 (portail des membres et application mobile, application de gestion des droits, progiciel de gestion financière, hébergeur en nuage, QUERVANT Numérique, organigramme : Mme Sophie BRESSOLIAC, Mme Camille ORVENNES, M. Pascal TRÉMOUVILLE, M. Julien CASTELBRUNE, comité de direction, conseil d'administration).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Architecture de confiance définie (aucune confiance implicite ; chaque accès authentifié, autorisé selon le moindre privilège et tracé ; données protégées ; zones cloisonnées) ; Zero Trust présenté comme un cadre et non comme un produit ; appliquée à la chaîne des versements | 0,5 |
| a-2 | Authentification : authentification multifacteur pour les auteurs, adaptée aux auteurs âgés et aux téléphones ; vérification renforcée et confirmation hors du portail pour tout changement de coordonnées bancaires, information de l'auteur, prise en compte différée et contrôle des changements avant une répartition ; authentification multifacteur des salariés | 0,5 |
| a-3 | Chiffrement : coordonnées bancaires chiffrées dans l'application de 2003 et dans le fichier des montants à verser, échanges chiffrés, clés gérées à part, affichage masqué ; accès aux coordonnées réservé à ceux qui en ont besoin | 0,5 |
| a-4 | Segmentation : portail exposé séparé des applications internes, flux limités au nécessaire, plus d'accès direct à la base de 2003 ; comptes d'administration nominatifs, protégés et tracés, mots de passe changés, accès de QUERVANT Numérique nominatif et limité dans le temps | 0,5 |
| b-1 | Propriétaires désignés et justifiés : moteur de répartition (directrice de la documentation et des répartitions), portail (directrice des relations avec les auteurs), progiciel (directeur administratif et financier), avec leurs responsabilités et un responsable technique à la DSI | 0,5 |
| b-2 | Responsable de la sécurité : rôle (politique, risques, incidents, contrôle) et rattachement hors de la DSI, justifié (indépendance vis-à-vis de l'exploitation, transversalité) ; temps plein sur la sécurité | 0,5 |
| b-3 | Direction générale et comité de direction (approbation, arbitrage, suivi des risques des systèmes critiques, information du conseil d'administration) ; responsable de la DSI (mise en œuvre, exploitation) ou délégué à la protection des données (conseil, registre des violations) | 0,5 |
| b-4 | Prestataires (hébergeur en nuage, QUERVANT Numérique) : surveillance, notification des incidents, accès aux données, accès nominatifs et temporaires, sous le contrôle de VOXARIANE, exigences inscrites dans les contrats sans analyse juridique | 0,5 |

**Réponse attendue**

*3.2 a) – L'architecture de confiance du portail des membres et des versements*

Une **architecture de confiance** organise le système d'information pour qu'aucune confiance ne soit accordée par défaut, ni à un utilisateur, ni à un terminal, ni à une application, même interne : chaque accès est **authentifié**, **autorisé** selon le moindre privilège et **tracé** ; les données sensibles sont **chiffrées** ; le SI est découpé en **zones** dont les échanges sont limités au nécessaire, pour qu'une compromission ne se propage pas (F12 § 3). Le **Zero Trust** (« ne jamais faire confiance, toujours vérifier ») en est le cadre de référence : c'est un modèle d'architecture, mis en œuvre progressivement, et **non un produit** que l'on achète (a-1). À VOXARIANE, la confiance repose aujourd'hui sur un seul mot de passe et sur un réseau unique : un tiers qui l'obtient change les coordonnées bancaires, et une compromission du portail ouvrirait la base de 2003. Les trois volets portent sur toute la chaîne des versements : portail et application mobile, application de gestion des droits, fichier des montants à verser, progiciel de gestion financière.

| Volet | Constats de l'annexe 3.2 | Mesures proposées |
|---|---|---|
| **Authentification** (a-2) | trois détournements en 2027 (5 000 €, 12 000 € et 8 000 €), par hameçonnage ou mot de passe réutilisé ; identifiant et mot de passe seulement ; même connexion pour lire un relevé et changer de coordonnées bancaires ; 1 500 changements par an, dont 60 % juste avant une répartition, jamais confirmés ; salariés authentifiés par mot de passe seulement | **authentification multifacteur** (au moins deux facteurs de nature différente) pour tous les auteurs, avec des moyens adaptés à ceux qui sont âgés ou peu équipés (code reçu par message, application sur le téléphone, et une solution de secours par le service des auteurs), pour que le portail reste utilisable ; pour tout **changement de coordonnées bancaires**, une nouvelle vérification au moment du changement, un message envoyé à l'auteur sur ses coordonnées connues et sur l'adresse précédente, une prise en compte différée de quelques jours, et un contrôle par la direction des relations avec les auteurs des changements faits dans les deux semaines qui précèdent une répartition ou depuis un lieu inhabituel ; sensibilisation des auteurs à l'hameçonnage ; authentification multifacteur pour les salariés qui accèdent à l'application de 2003 et au progiciel |
| **Chiffrement** (a-3) | coordonnées bancaires stockées en clair dans l'application de 2003, lisibles par trois directions ; fichier des montants à verser déposé dans un dossier partagé, puis importé à la main | coordonnées bancaires **chiffrées** là où elles sont stockées (application de 2003, progiciel) et dans le fichier des montants à verser, qui ne transite plus par un dossier partagé ; échanges chiffrés entre le portail, l'application et le progiciel ; clés de chiffrement gérées à part, hors de portée des utilisateurs de l'application ; coordonnées affichées masquées, en entier pour les seules personnes qui en ont besoin (protection dès la conception, RGPD en principe, annexe 3.4) |
| **Segmentation** (a-4) | portail accessible depuis Internet, application, progiciel et postes sur un même réseau ; accès direct du serveur du portail à la base de 2003 ; trois comptes d'administration partagés par 12 personnes, mots de passe inchangés depuis 2026, utilisés aussi par QUERVANT Numérique sans date de fin ; actions non imputables | **zones** distinctes, en principe et sans paramétrage : le portail exposé à Internet, l'application de gestion des droits, le progiciel de gestion financière, les postes des salariés ; seuls les échanges nécessaires sont permis entre elles (le portail transmet les demandes à l'application, mais n'accède plus directement à sa base) ; **comptes d'administration nominatifs**, avec authentification multifacteur, tracés et revus, mots de passe des comptes partagés changés aussitôt ; accès de QUERVANT Numérique nominatif, limité à ce qu'elle doit étudier, de préférence sur une copie des données, et fermé à une date fixée |

Ces mesures répondent à la demande de la directrice générale : un mot de passe volé ne suffit plus pour détourner un versement, mais la sécurité renforcée porte d'abord sur les opérations sensibles (le changement de coordonnées bancaires), pas sur la simple consultation d'un relevé, et des moyens adaptés sont prévus pour les auteurs âgés. Les trois détournements sont aussi des violations de données (accès non autorisé aux données d'auteurs) : ils auraient dû être portés à la connaissance du délégué à la protection des données, consignés dans le registre des violations et appréciés en vue d'une notification à l'autorité de contrôle (annexe 3.4, en principe).

*3.2 b) – Les rôles et les responsabilités dans la gouvernance des systèmes critiques*

**Les propriétaires des trois systèmes critiques** (b-1) : le propriétaire est le responsable métier qui répond du système devant la direction ; il s'appuie sur un responsable technique à la DSI.

| Système critique | Propriétaire proposé | Responsabilités |
|---|---|---|
| Moteur de répartition | **Mme Sophie BRESSOLIAC, directrice de la documentation et des répartitions** | elle connaît les règles votées par l'assemblée générale : elle valide chaque paramètre avant son usage (saisie par la DSI, validation par sa direction), approuve les contrôles avant le versement, décide avec la directrice générale d'une répartition corrective |
| Portail des membres et application mobile | **Mme Camille ORVENNES, directrice des relations avec les auteurs** | elle valide les évolutions et les règles de connexion, arbitre entre sécurité et facilité d'usage pour les auteurs, organise le contrôle des changements de coordonnées bancaires et l'information des auteurs |
| Progiciel de gestion financière et versements | **M. Pascal TRÉMOUVILLE, directeur administratif et financier** | il valide le fichier des montants à verser avant son import, s'assure que les changements de coordonnées bancaires ont été contrôlés et que la personne qui prépare un versement n'est pas celle qui le valide |

**Quatre autres acteurs** (b-2 à b-4) :

| Acteur | Rôle | Responsabilités appliquées aux systèmes critiques |
|---|---|---|
| **Directrice générale et comité de direction** (b-3) | approuvent et arbitrent | approuvent la politique de sécurité, la liste des systèmes critiques et leurs propriétaires ; fixent le niveau de risque accepté et donnent les moyens ; suivent chaque trimestre les risques, les incidents et les plans d'action des systèmes critiques, dans un comité de sécurité des versements présidé par vous ; la directrice générale informe le conseil d'administration des risques majeurs et des incidents |
| **Responsable de la sécurité des systèmes d'information** (b-2) | définit, conseille et contrôle | rédige et fait vivre la politique de sécurité, tient la cartographie des risques des systèmes critiques, vérifie l'application des mesures (comptes d'administration, changements de coordonnées bancaires, accès des prestataires), pilote la gestion des incidents et la sensibilisation des salariés et des auteurs ; elle n'administre plus le réseau |
| **Responsable de la DSI et ses équipes** (b-3) | mettent en œuvre et exploitent | responsable technique de chaque système critique ; mise en œuvre de l'authentification, du chiffrement et des zones ; saisie des paramètres de répartition et conservation de l'état de chaque répartition ; gestion nominative des comptes d'administration ; relation technique avec les prestataires |
| **Prestataires : l'hébergeur en nuage et QUERVANT Numérique** (b-4) | agissent selon des engagements définis | l'hébergeur surveille les traitements de masse, prévient VOXARIANE de tout incident dans un délai fixé, limite et trace l'accès aux données ; QUERVANT Numérique n'utilise que des accès nominatifs, limités dans le temps et à son besoin, et respecte la politique de sécurité ; ces exigences sont inscrites dans leurs contrats et suivies par la DSI et la responsable de la sécurité, sans analyse juridique ; VOXARIANE reste responsable de ses données |

**Le rattachement de la responsable de la sécurité** (b-2) : Mme LESCAVIN est rattachée au responsable de la DSI, qui exploite les systèmes qu'elle doit contrôler, et elle consacre la moitié de son temps à administrer le réseau : elle est à la fois juge et partie, et la sécurité n'a jamais été présentée au comité de direction. Il est proposé de la rattacher **hors de la DSI**, à la directrice générale, avec une présentation au comité de direction au moins chaque trimestre et un poste à temps plein sur la sécurité : les systèmes critiques relèvent de trois directions métiers, de la DSI et de deux prestataires, et seule une responsable indépendante de l'exploitation, placée près de la direction, peut les faire travailler ensemble et signaler un risque sans conflit d'intérêts (F12 § 1).

Le **délégué à la protection des données**, juriste au secrétariat général, est aussi un acteur : il conseille sur la protection des données des auteurs, est informé de tout incident qui les touche, tient le registre des violations et prépare, s'il y a lieu, la notification à l'autorité de contrôle. Il ne se confond pas avec la responsable de la sécurité.

**Réponses tolérées**
- Rattachement de la responsable de la sécurité au directeur (à la directrice) de la transformation numérique et des données, à côté du responsable de la DSI et non sous son autorité, avec un accès direct au comité de direction : accepté si l'indépendance vis-à-vis de l'exploitation est justifiée.
- Architecture présentée sous la forme d'un schéma commenté des zones et des échanges, si les trois volets sont justifiés par les constats.
- Autres mesures justes : coordonnées bancaires d'un nouvel auteur vérifiées par un justificatif ; alerte sur les connexions inhabituelles ; revue semestrielle des droits d'accès des salariés ; authentification sans mot de passe pour les auteurs.
- Propriétaire du portail confié à la direction de la transformation numérique et des données, si la responsabilité métier de la direction des relations avec les auteurs est maintenue pour les règles d'usage ; tableau sous forme de matrice des responsabilités (qui réalise, qui approuve, qui est consulté, qui est informé).

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* ou une solution à acheter (`JUR-S03`, `ET-04`).
- *Authentification multifacteur confondue avec un mot de passe complexe*, ou identification, authentification et autorisation confondues (`ET-28`).
- *Mesures techniques détaillées* (paramétrage d'équipements, produits nommés) — non attendues (`JUR-T12`) ; *mesures sans lien avec les constats* (`JUR-T08`).
- *Segmentation réseau confondue avec la séparation des droits dans une application* (`ET-14`).
- *Responsable de la sécurité présentée comme une technicienne subordonnée au DSI* (`ET-15`) ; *délégué à la protection des données confondu avec elle* (`ET-29`).
- *Rôles génériques* (« la direction est responsable ») sans propriétaire désigné pour chaque système (`JUR-T01`) ; *analyse juridique des contrats des prestataires* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Architecture de confiance, Zero Trust, IAM et MFA, micro-segmentation | principes, mesures, comptes à privilèges | F12 § 3 | notion de cours |
| Fraude aux coordonnées bancaires | changement frauduleux, contre-appel | F12 § 5 | notion de cours |
| Acteurs de la sécurité | direction, responsable de la sécurité, délégué à la protection des données, DSI, prestataires | F12 § 1 | notion de cours |
| Séparation des tâches | préparation et validation des versements | F10 § 3.1 | notion de cours |
| RGPD | sécurité des données, protection dès la conception, violation de données | `rgpd` ; F15 § 1, § 4 et § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – Le Green IT des traitements de masse et la transition numérique responsable (4 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué à VOXARIANE ; aucune question de souveraineté ; aucun choix de prestataire ; aucune expertise des infrastructures ; aucune durée de conservation à fixer pour les données des auteurs.

**Annexes mobilisées** : annexe 3.3 (note du responsable de la DSI), annexe 3.4 (RGESN, loi REEN) et annexe 1.1 (quatrième objectif de « Cap Écoute 2031 », versement trois mois après l'écoute, 6 milliards de lignes d'écoute en 2027, moteur d'identification exécuté chez un hébergeur en nuage, portail et application mobile, salle informatique du siège).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT et sobriété numérique distingués et appliqués au cas ; bonne pratique d'écoconception des traitements de masse : suppression du retraitement complet de l'historique (près de 30 milliards de lignes avant chaque répartition) : seules les lignes encore non identifiées sont rapprochées des œuvres nouvelles, les résultats acquis étant gardés | 0,5 |
| a-2 | Écoconception du portail : page allégée (vidéo et animations supprimées, graphiques calculés une fois par répartition), utilisable sur des téléphones anciens, RGESN | 0,5 |
| a-3 | Mutualisation des serveurs du siège : extinction de la dizaine de serveurs inutiles, regroupement des autres sur moins de machines par la virtualisation, climatisation réduite | 0,5 |
| a-4 | Cycle de vie des postes : renouvellement selon l'état, durée portée à cinq ans (environ 80 achats par an ramenés à environ 50), réemploi et reconditionnement tracés, critères d'achat | 0,5 |
| b-1 | Stratégie qui répond à l'avis du responsable de la DSI : la sobriété d'abord (traitements incrémentaux avant le rythme hebdomadaire, copies réduites, archivage des fichiers anciens distinct du stockage courant), avant de déplacer ou d'accroître la puissance | 0,5 |
| b-2 | Hébergement : région à l'électricité moins carbonée, mesures de consommation et d'émissions exigées de l'hébergeur, première mesure de référence, trajectoire jusqu'en 2031, intégration à la gouvernance du SI et à « Cap Écoute 2031 » | 0,5 |
| b-3 | Trois limites (empreinte déplacée et non mesurée, effet rebond du rythme hebdomadaire, électricité moins carbonée sans effet sur la fabrication des équipements ni sur les volumes, dépendance aux déclarations de l'hébergeur) | 0,5 |
| b-4 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés à la stratégie | 0,5 |

**Réponse attendue**

*3.3 a) – Quatre bonnes pratiques Green IT*

Le **Green IT** réduit l'empreinte environnementale du système d'information lui-même — équipements, centres de données, logiciels et usages — en le concevant, en l'achetant, en l'utilisant et en le faisant durer de façon plus économe ; la **sobriété numérique** questionne d'abord le besoin : renoncer à ce qui n'est pas utile, dimensionner les usages au juste besoin, avant de chercher l'efficacité (F14 § 3). La sobriété ne se réduit pas à économiser l'énergie : recalculer chaque trimestre des milliards de lignes qui ne changent pas, garder quatre copies de fichiers que personne n'ouvre ou lancer une vidéo à chaque connexion sont d'abord des usages inutiles (a-1).

1. **Écoconcevoir les traitements de masse** (a-1) : chaque mois, le moteur traite les lignes du mois (environ 0,5 milliard) ; mais avant chaque répartition, il retraite près de 30 milliards de lignes, dont environ 1,5 milliard de nouvelles du trimestre, soit une ligne nouvelle sur vingt, et recalcule des lignes déjà identifiées qui ne changent pas. Il faut le transformer en **traitement incrémental** : supprimer le retraitement complet de l'historique, garder les résultats déjà acquis et ne plus rapprocher des œuvres déclarées depuis le traitement précédent que les lignes encore non identifiées. C'est la condition pour passer à un rythme hebdomadaire sans multiplier par environ treize les calculs.
2. **Écoconcevoir le portail des membres** (a-2) : la page d'accueil pèse environ 10 Mo, lance une vidéo et affiche des graphiques animés recalculés à chaque connexion, alors que la moitié des auteurs se connectent depuis leur téléphone. Il faut supprimer la vidéo lancée d'office et les animations, calculer les graphiques une fois par répartition au lieu de chaque connexion, alléger la page et la rendre utilisable sur des téléphones anciens, comme le prévoit le RGESN (annexe 3.4). Le gain est double : moins de données transférées et de calculs, et un portail plus accessible aux auteurs âgés ou peu équipés.
3. **Mutualiser les serveurs du siège** (a-3) : 40 serveurs allumés jour et nuit, utilisés à environ 10 % de leur capacité, dont une dizaine sans application utilisée. Il faut éteindre puis retirer les serveurs inutiles, regrouper les applications restantes sur un petit nombre de machines par la virtualisation, ce qui réduit aussi les besoins de climatisation d'une salle refroidie toute l'année, puis décider de l'avenir de la salle avec la stratégie d'hébergement.
4. **Allonger le cycle de vie des postes de travail** (a-4) : 240 postes renouvelés tous les trois ans, par lots entiers, quel que soit leur état, soit environ 80 achats par an. Renouveler selon l'état et viser cinq ans ramènerait les achats à environ 50 par an, soit environ 40 % de moins ; c'est le premier levier, car la fabrication pèse le plus dans l'empreinte des équipements. Les postes sortis sont réemployés en interne ou reconditionnés par une filière qui en rend compte, et non cédés sans suivi ; les nouveaux postes sont choisis aussi sur leur durée de vie, leur réparabilité et leur reprise. La loi REEN, en principe, va dans ce sens (limitation du renouvellement des terminaux).

*3.3 b) – La stratégie de transition numérique responsable de l'hébergement des calculs*

**Réponse à l'avis du responsable de la DSI** (b-1) : déplacer les traitements vers une région à l'électricité moins carbonée est utile, mais louer davantage de puissance pour garder un recalcul complet chaque semaine multiplierait les retraitements par environ treize (treize semaines par trimestre) : le gain de la région serait effacé par la hausse des volumes. « Le reste » n'est pas secondaire, il vient en premier. La stratégie suit l'ordre de la sobriété : réduire le besoin, puis l'héberger mieux, puis mesurer.

**La stratégie** :
1. *Réduire les calculs avant d'accélérer le rythme* (b-1) : traitement incrémental mis en service avant le passage au rythme hebdomadaire, qui en devient la condition ; la puissance louée n'est augmentée que si une mesure le justifie.
2. *Réduire les données stockées* (b-1) : une seule copie de travail des fichiers bruts et une sauvegarde, au lieu de quatre copies, dont une sur les disques d'une équipe ; les fichiers des années anciennes, presque jamais ouverts, sont **archivés**, c'est-à-dire conservés à part, sur un support moins consommateur, sans être accessibles immédiatement : l'archivage n'est pas le stockage courant. Les durées de conservation sont fixées par les directions concernées avec le délégué à la protection des données, sans être décidées par la DSI seule.
3. *Choisir la région la moins carbonée* (b-2) parmi les trois proposées, toutes dans l'Union européenne, et y planifier les traitements, sans changer d'hébergeur.
4. *Exiger la transparence* (b-2) : demander à l'hébergeur des données de consommation et d'émissions propres aux traitements de VOXARIANE, et en faire une condition du renouvellement de son contrat ; établir en 2028 une première mesure de l'empreinte du numérique de VOXARIANE, qui servira de référence.
5. *Piloter et intégrer* (b-2) : une trajectoire jusqu'en 2031, au service du quatrième objectif de « Cap Écoute 2031 », suivie par le comité de direction avec les autres objectifs du plan ; la sobriété est une exigence de tout projet (moteur d'identification, portail unique) et non un ajout.

**Trois limites** (b-3) :
- *Une empreinte déplacée et mal connue* : l'hébergeur ne fournit aucun chiffre propre à VOXARIANE ; sans mesure, le gain annoncé d'une région moins carbonée ne peut pas être vérifié, et l'empreinte des serveurs de l'hébergeur reste celle de VOXARIANE, même comptée ailleurs.
- *L'effet rebond* : un traitement plus efficace et plus rapide pousse à traiter plus souvent ; le rythme hebdomadaire voulu par « Cap Écoute 2031 » et la hausse des lignes d'écoute (6 milliards en 2027) peuvent annuler les gains.
- *Une électricité moins carbonée ne règle pas tout* : elle réduit les émissions liées à l'électricité, mais pas la fabrication des équipements, ni les volumes de données, ni l'empreinte des postes et des téléphones des auteurs ; et la stratégie dépend des engagements de l'hébergeur, que VOXARIANE ne maîtrise pas.

**Deux indicateurs de suivi** (b-4), à retenir parmi les suivants :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Lignes traitées par ligne nouvelle | nombre de lignes traitées par le moteur d'identification / nombre de lignes nouvelles reçues sur la période | journaux de traitement du moteur et relevés de l'hébergeur | à chaque traitement, consolidé chaque trimestre | divisé par au moins quatre d'ici la fin de 2029 (moins de 5, contre environ 20 aujourd'hui), seules les lignes nouvelles et les lignes encore non identifiées étant traitées | environnement |
| Volume des fichiers des déclarations sur stockage immédiatement accessible | somme des volumes, copies comprises, des fichiers bruts conservés sur un stockage immédiatement accessible | relevés de stockage de l'hébergeur et de la salle du siège | trimestrielle | moins de 400 To à la fin de 2029, contre environ 800 To | environnement |
| Émissions des traitements de masse par milliard de lignes nouvelles | émissions de gaz à effet de serre des traitements, en tonnes équivalent CO2 / nombre de milliards de lignes nouvelles traitées | données d'émissions fournies par l'hébergeur | trimestrielle | première mesure dès que l'hébergeur fournit ses données, au plus tard en 2029, puis baisse de moitié en 2031 par rapport à cette référence | environnement |

**Réponses tolérées**
- Autres bonnes pratiques justes pour l'un des quatre thèmes : extinction programmée des serveurs de test la nuit ; cession des postes à une entreprise de réemploi ou à une association ; mesure de la page du portail par l'EcoIndex, sans indicateur détaillé.
- Durée cible des postes de quatre à six ans, si l'effet sur les achats est expliqué.
- Recommandation d'attendre la première mesure avant de changer de région, si la sobriété des traitements est engagée aussitôt.
- Autres limites justes : coût et délai de la transformation du moteur, qui concurrencent la refonte de la répartition ; données de l'hébergeur non vérifiables.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou Green IT et sobriété confondus (`ET-12`).
- *Empreinte réduite à l'électricité* : changer de région présenté comme suffisant, sans la fabrication des équipements ni les volumes (`ET-38`).
- *« Le cloud est vert »* : hébergement présenté comme sans empreinte, effet rebond ignoré ; *stockage et archivage confondus*.
- *Chiffres de l'empreinte du numérique cités sans source datée*, ou *calcul d'empreinte* — non attendus.
- *Indicateurs incomplets* (sans formule, source, fréquence, cible ou axe) ou génériques (`ET-18`).
- *Durabilité traitée comme un ajout marginal*, hors des projets et de la gouvernance du SI (`JUR-T11`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT et sobriété | distinction et application, actions par domaine | F14 § 3 | notion de cours |
| Empreinte du numérique | fabrication des équipements, effet rebond | F14 § 1 | notion de cours |
| Indicateurs | volume stocké, durée de vie, émissions | F14 § 4 | notion de cours |
| Cloud et centres de données | mutualisation, localisation et mix électrique, empreinte déplacée, transparence | F14 § 5 | notion de cours |
| RGESN, version 2 (2024) | écoconception des services numériques, usage sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Loi REEN | limitation du renouvellement des terminaux, écoconception, centres de données | `loi_reen` ; F14 § 2 | en vigueur |
