# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 81 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0, critères ; § 1.1 et § 1.2, définition, démarche et livrables ; § 2, contrôle interne du SI ; § 3.1, § 3.2 et § 3.5, habilitations, piste d'audit, SI décisionnels), F12 sécurité et résilience (§ 0 et § 1, CID et traçabilité, PSSI et acteurs ; § 2, référentiels ; § 3, identités et accès ; § 4, continuité, RTO et RPO, ISO 22301 ; § 5, menaces), F14 numérique responsable (§ 0, gouvernance orientée RSE ; § 2, loi REEN et RGESN ; § 3, Green IT et sobriété ; § 4, indicateurs et mesure), F15 RGPD opérationnel (§ 0, conformité au RGPD comme critère d'audit ; § 4, protection dès la conception ; § 5, sous-traitance ; § 6, violation de données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 59 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit du programme de fidélité et de la commande en ligne | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ; `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 3 |
| 3.2 Les risques des caisses et la fiabilité de leurs données | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 3,5 |
| 3.3 La politique de sécurité du réseau, les accès et la continuité de l'encaissement | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3 |
| 3.4 Une gouvernance du système d'information responsable et la mesure de son impact | `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété ; `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre plus responsable le système d'information des boulangeries** |  | **13** |

Répartition indicative : connaissances (audit du SI, typologie des risques et fiabilisation, politique de sécurité, continuité et reprise, gouvernance orientée RSE et outils de mesure : items 3.1 a-1, 3.2 b-1, 3.3 a-1, 3.3 b-2, 3.4 a-1 et 3.4 b-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – L'audit du programme de fidélité et de la commande en ligne (3 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance » ; `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. ». Limites : aucun essai technique de sécurité ; aucune écriture, aucune règle comptable, aucun audit légal ; aucune note de synthèse à rédiger ; RGPD en principe, sans base légale à qualifier, sans formalité ni sanction.

**Annexes mobilisées** : annexe 3.1 (demande de la présidente, fonctionnement du programme, constats préalables, réclamations, mission), annexe 3.5 (RGPD) et annexe 1.1 (260 000 clients inscrits, 70 magasins à caisse commune, commande en ligne en test dans 12 magasins, objectif de 4 % à 15 % des ventes, organigramme).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Audit du SI défini (examen indépendant et méthodique, au regard de critères, recommandations hiérarchisées) ; objectifs de la mission tirés de la demande de la présidente et périmètre précis (application, transmission depuis la caisse commune, tablettes de commande, espace des franchisés, comptes des prestataires, charte de 2022 ; siège, 70 magasins, 12 magasins de commande en ligne) | 0,5 |
| a-2 | Étapes (cadrage et lettre de mission, prise de connaissance, analyse des risques, programme de travail, tests, restitution, suivi) tenues de mars à fin mai 2028 pour le comité de direction de juin, livrables de chaque étape, et réponse à l'extension de mai (constats intermédiaires sur la commande en ligne, décision laissée à la présidente) | 0,5 |
| b-1 | Fiabilité : point de contrôle (points crédités conformes aux achats, dans le délai de 48 heures de la charte) et vérification (rapprochement d'un échantillon de tickets de clients fidèles avec les points crédités, journées sans transmission et tickets annulés compris) | 0,5 |
| b-2 | Efficacité : point de contrôle (commandes prêtes à l'heure, 3 % non prêtes ; formulaires saisis, 8 000 en attente ; réclamations traitées) et vérification (rapprochement de l'heure de retrait et de l'heure de consultation sur la tablette, observation tôt le matin, sondage des réclamations) | 0,5 |
| b-3 | Sécurité : point de contrôle (40 comptes d'administration des prestataires, dont 12 de personnes parties, exports de fichiers sur des clés USB) et vérification (rapprochement des comptes avec les listes nominatives des prestataires, revue des droits, recherche des exports) | 0,5 |
| b-4 | Conformité au RGPD, en principe : point de contrôle (preuve de l'accord des clients inscrits sur papier pour recevoir des offres, minimisation des exports, durée de conservation de trois ans des clients inactifs, prestataire agissant sur instructions) et vérification (sondage de formulaires, recherche des clients inactifs depuis plus de trois ans, lecture du contrat du prestataire), sans base légale à qualifier | 0,5 |

**Réponse attendue**

*3.1 a) – La conduite de la mission*

L'**audit du système d'information** est un examen indépendant et méthodique qui apprécie, au regard de critères définis à l'avance (règles internes, référentiel, réglementation), la performance, la sécurité, la conformité et la gouvernance d'une partie du SI, et qui formule des recommandations hiérarchisées (F10 § 1.1). Ici, c'est un **audit interne**, demandé par la présidente et conduit par l'auditrice qui lui est rattachée : il porte sur le système d'information du programme de fidélité et de la commande en ligne, et non sur la politique commerciale ni sur les comptes.

**Objectifs** (a-1), tirés de la demande de la présidente : apprécier si le programme et la commande en ligne **fonctionnent comme prévu** (6 000 réclamations en 2027) ; si les **points et les commandes sont justes** ; si les **données des 260 000 clients sont protégées** ; si les **règles internes** (charte du programme de 2022 : barème, crédit en 48 heures, conservation de trois ans) sont **appliquées**, au siège comme dans les magasins ; puis recommander, avant que ces canaux portent 15 % des ventes.

**Périmètre** (a-1) : l'application de fidélité et de commande en ligne (gérée par le prestataire), la transmission nocturne des achats depuis la caisse commune, le calcul des points et l'envoi des offres, la saisie des formulaires papier dans les magasins, les tablettes de commande des 12 magasins, l'espace des franchisés et ses exports, les comptes d'administration du prestataire, d'OPALDIS Logiciels et de l'agence de communication, le traitement des réclamations ; les acteurs : direction du marketing, DSI, prestataire, franchisés et équipes des magasins. Les 50 magasins aux autres caisses, où le programme ne fonctionne pas, sont hors du périmètre des tests, mais leur exclusion est un constat à rapporter.

**Étapes, livrables et échéancier** (a-2) :

| Étape | Période | Contenu appliqué | Livrable |
|---|---|---|---|
| Cadrage | début mars 2028 | objectifs, périmètre, critères (charte de 2022, règles du réseau, RGPD en principe), rôle de QUARVEL Conseil (vingt jours, centrés sur les accès, les exports et la transmission), accès aux applications et aux journaux du prestataire | lettre de mission signée par la présidente |
| Prise de connaissance | mars | entretiens (marketing, DSI, prestataire, agence, quelques franchisés et vendeurs), lecture de la charte et du contrat du prestataire, analyse des 6 000 réclamations, visite de magasins | description du processus, de l'inscription à l'avantage et de la commande au retrait |
| Analyse des risques | fin mars | risques par étape (points non crédités, commandes non vues, fichiers exportés, comptes non revus, accord des clients non conservé), hiérarchisés pour concentrer les vingt jours du cabinet | cartographie des risques |
| Programme de travail | fin mars | points de contrôle, échantillons, magasins à visiter, dont des visites tôt le matin | programme de travail |
| Tests | avril à mi-mai | rapprochements, sondages, revue des comptes, observations | feuilles de constats (constat, cause, risque, recommandation) |
| Restitution | fin mai | constats validés avec le marketing, la DSI et le prestataire, recommandations hiérarchisées | rapport au comité de direction de juin 2028 |
| Suivi | à partir de juin | responsables et échéances, audit de suivi | plan d'action |

**L'extension de mai** (a-2) : l'auditrice ne décide pas du lancement, mais elle peut remettre fin avril des **constats intermédiaires** sur la commande en ligne (commandes non vues, absence d'alerte), pour que la présidente décide en connaissance de cause, par exemple en subordonnant l'extension à 30 magasins à une alerte sur les commandes non consultées et à une consigne d'ouverture.

*3.1 b) – Quatre critères, un point de contrôle et sa vérification*

| Critère | Point de contrôle tiré de l'annexe 3.1 | Comment le vérifier |
|---|---|---|
| **Fiabilité** (b-1) : les données produites sont exactes, complètes et à jour | chaque achat d'un client fidèle donne les points prévus par le barème, crédités dans les 48 heures fixées par la charte ; aujourd'hui, 3 000 réclamations (la moitié) portent sur des points non crédités, à cause des nuits sans transmission et des tickets annulés puis ressaisis | rapprocher, sur un échantillon de tickets de clients fidèles tirés de la caisse commune, dont des journées sans transmission et des tickets annulés, les achats et les points crédités dans l'application, avec la date de crédit |
| **Efficacité** (b-2) : le système atteint le résultat attendu par le client et le réseau | chaque commande en ligne est prête à l'heure choisie (environ 3 % ne l'étaient pas, soit environ 3 000 commandes) ; chaque formulaire papier est saisi (environ 8 000 en attente) | rapprocher, sur un échantillon de commandes, l'heure de retrait choisie et l'heure de première consultation sur la tablette ; observer l'ouverture de quelques magasins ; compter les formulaires en attente dans les magasins visités |
| **Sécurité** (b-3) : seules les personnes autorisées accèdent aux données, et leurs actions sont tracées | les 40 comptes d'administration des prestataires correspondent à des personnes qui travaillent sur le programme (12 ne le font plus) ; les exports de fichiers de clients par les franchisés sont autorisés et tracés (au moins 15 exports sur clés USB, sans trace) | rapprocher la liste des comptes des listes nominatives fournies par le prestataire, OPALDIS Logiciels et l'agence ; vérifier qui peut exporter et si un journal existe ; interroger un échantillon de franchisés sur l'usage et la conservation des fichiers |
| **Conformité au RGPD**, en principe (b-4) : l'organisation respecte les principes de protection des données et peut le démontrer (annexe 3.5) | ORBANELLE peut prouver qu'un client a accepté de recevoir des offres (case du formulaire papier jamais saisie, 1 000 réclamations sur les offres et les désinscriptions) ; les clients inactifs depuis plus de trois ans sont supprimés, comme le prévoit la charte ; le prestataire agit sur instructions écrites | sonder des clients inscrits sur papier et rechercher la preuve de leur accord ; rechercher dans l'application des clients inactifs depuis plus de trois ans ; lire le contrat du prestataire (instructions, sécurité, sort des données) |

**Réponses tolérées**
- Démarche en cinq à sept étapes autrement nommées, si les objectifs, le périmètre, les livrables et le calendrier de mars à fin mai sont présents.
- Objectifs formulés en termes de risques (perte de clients, atteinte à l'image, données divulguées) ou de contribution à l'objectif de 15 % des ventes.
- Présence du traitement au registre des activités de traitement (conformité), si elle reste un point de contrôle parmi d'autres, sans développement sur les formalités.
- Autres points de contrôle justes : délai de traitement des réclamations (efficacité) ; désinscriptions prises en compte (conformité) ; revue des droits des franchisés dans l'espace des franchisés (sécurité) ; exactitude des données saisies depuis les formulaires (fiabilité).
- Mention de COBIT 2019 ou d'ISO/IEC 27001:2022 comme référentiels de critères, si elle reste appliquée au cas.
- Réponse au calendrier de l'extension par un report de l'extension après l'audit, si elle est justifiée par le risque.

**Erreurs fréquentes**
- *Méthodologie incomplète* : objectifs, périmètre, livrables ou calendrier oubliés (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers les écritures et les règles comptables des points (`ET-34`).
- *Dérive vers le droit des données* : qualification de la base légale, droits des personnes, sanctions de l'autorité de contrôle, alors que le RGPD est un critère d'audit en principe (F15 § 9).
- *Critères énoncés sans point de contrôle ni façon de le vérifier*, ou points de contrôle sans lien avec l'annexe (`JUR-T08`, `JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche d'audit du SI | définition, objectifs, périmètre, étapes, livrables, échéancier | F10 § 1.1 et § 1.2 | notion de cours |
| Critères d'audit | fiabilité, efficacité, sécurité, conformité au RGPD | F10 § 0 ; F15 § 0 | notion de cours |
| RGPD | finalité, minimisation, conservation limitée, démonstration de la conformité, prestataire sur instructions | `rgpd` ; F15 § 4 et § 5 | applicable depuis le 25/05/2018 |
| COBIT 2019 et ISO/IEC 27001:2022 | référentiels de critères, réponses tolérées | `cobit_2019`, `iso_27001_2022` ; F10 § 2 | en vigueur |

---

### 3.2 – Les risques des caisses et la fiabilité de leurs données (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » ; `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels ». Limites : aucune règle fiscale, ni celle des logiciels de caisse ; aucune écriture, aucune règle comptable ; aucun contrôle des franchisés au sens du droit de la franchise ; aucune analyse d'impact chiffrée d'une panne ; aucune analyse de sécurité technique détaillée.

**Annexes mobilisées** : annexe 3.2 (chiffres de caisse et rapprochement, journées sans remontée, annulations et remises, panne du 18 décembre 2027, rançongiciel, équipements, échelle d'évaluation), annexe 3.5 (RGPD) et annexe 1.1 (caisse commune dans 70 magasins et caisses de trois autres éditeurs dans 50, remontée quotidienne ou mensuelle, redevance d'exploitation proportionnelle au chiffre d'affaires des magasins).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Deux risques formulés comme des événements redoutés, rattachés chacun à sa catégorie de la typologie, appuyés sur des faits de l'annexe | 0,5 |
| a-2 | Deux autres risques, de deux autres catégories, les quatre catégories étant couvertes | 0,5 |
| a-3 | Évaluation avec l'échelle fournie : probabilité et gravité justifiées chacune par un fait, criticité, hiérarchie des quatre risques | 0,5 |
| b-1 | Fiabilisation définie (contrôles qui garantissent l'exhaustivité, l'exactitude et la traçabilité des données qui alimentent les comptes et les décisions) et appliquée à la chaîne des ventes : ticket, remontée, chiffre d'affaires déclaré, redevance d'exploitation, analyses | 0,5 |
| b-2 | Deux mesures sur la remontée et le chiffre d'affaires déclaré (contrôle d'exhaustivité des remontées, rapprochement avant le calcul de la redevance), avec leur nature et leur responsable | 0,5 |
| b-3 | Deux mesures sur les ventes elles-mêmes (annulations et remises validées et tracées, copies et ressaisies des ventes en mode dégradé), avec leur nature et leur responsable | 0,5 |
| b-4 | Ordre d'engagement justifié par l'évaluation (risques à 9 et à 6 d'abord) et par la facilité de mise en œuvre, piste d'audit du ticket à la redevance | 0,5 |

**Réponse attendue**

*3.2 a) – Quatre risques, classés et évalués*

Un risque du SI est un **événement redouté** qui peut affecter la disponibilité, l'intégrité, la confidentialité ou la traçabilité de l'information et, par là, l'activité ; la typologie du programme distingue les cybermenaces, les défaillances opérationnelles, les risques réglementaires et les risques métiers (F12 § 0 et § 5).

| Catégorie | Événement redouté | Faits de l'annexe 3.2 | Probabilité | Gravité | Criticité |
|---|---|---|---|---|---|
| **Cybermenace** (a-1) | Un rançongiciel, entré par un courriel piégé ou par l'accès à distance d'un éditeur, chiffre les caisses et les postes de plusieurs magasins et détruit les ventes non copiées | rançongiciel d'octobre 2027 (deux magasins, deux jours sur papier, ventes de septembre perdues faute de copie) ; tablettes sans mises à jour de sécurité ; réseau sans fil des clients partagé avec les caisses dans 25 magasins ; éditeurs qui se connectent à distance | 3 : survenu dans le réseau depuis moins d'un an, causes toujours présentes | 3 : un éditeur compromis ou un même franchisé touché arrête l'encaissement de nombreux magasins | **9, prioritaire** |
| **Défaillance opérationnelle** (a-1) | La caisse commune, logiciel en ligne, devient inaccessible un jour d'affluence (incident chez l'éditeur ou coupure de la connexion) : les magasins ne peuvent plus encaisser normalement, des ventes sont perdues ou mal ressaisies | panne du samedi 18 décembre 2027 de 7 h à 10 h dans les 70 magasins (cahiers, espèces seules, clients partis sans payer, ressaisie le lundi « quand ils l'ont été ») ; disponibilité de 99,6 % sur le mois, qui masque trois heures d'arrêt d'un samedi matin | 3 : survenu depuis moins d'un an | 3 : encaissement arrêté dans de nombreux magasins | **9, prioritaire** |
| **Risque métier** (a-2) | Le chiffre d'affaires déclaré par les franchisés est inexact ou incomplet : la redevance d'exploitation d'ORBANELLE est mal calculée et les analyses des ventes du réseau sont faussées | écart moyen de 1 % (caisse commune) et de 4 % (autres caisses) entre ventes remontées et déclarations ; 20 magasins au-delà de 3 % ; 300 journées-magasins sans remontée ; un fichier mensuel sur dix en retard ou absent ; annulations jusqu'à plus de 5 % des tickets et remises jusqu'à 8 % des ventes dans quelques magasins, sans validation ; rapprochement annuel dans un tableur | 3 : constaté en 2027, causes présentes | 2 : chiffres inexacts dans une vingtaine de magasins | **6, prioritaire** |
| **Risque réglementaire** (a-2) | Les données des clients fidèles (nom, téléphone, historique d'achats), affichées par la caisse commune, sont consultées ou recopiées par une personne non autorisée : violation de données à consigner et, si elle présente un risque, à notifier à l'autorité de contrôle dans les 72 heures (annexe 3.5) | données des clients affichées par la caisse ; réseau sans fil des clients partagé avec les caisses dans 25 magasins ; tablettes sans mises à jour ; tout vendeur a les mêmes droits | 2 : jamais survenu, une partie des causes présente | 2 : données de quelques clients d'un magasin exposées | **4, à traiter** |

**Hiérarchie** (a-3) : les deux risques à 9 portent sur la **continuité de l'encaissement** et la **perte de ventes** ; ils menacent aussi la fiabilité des chiffres (ventes non saisies ou estimées). Le risque métier, à 6, touche directement les **recettes d'ORBANELLE** et la confiance des franchisés dans les chiffres. Le risque réglementaire, à 4, est à traiter, d'autant que les mesures d'accès de la question 3.3 le réduisent aussi.

*3.2 b) – La fiabilisation des données de caisse*

La **fiabilisation** d'un système d'information comptable et décisionnel est l'ensemble des contrôles (contrôles applicatifs à la saisie, au traitement et aux interfaces, séparation des tâches et habilitations, piste d'audit, sauvegardes éprouvées) qui garantissent que les données qui alimentent les comptes et les décisions sont **exhaustives, exactes, autorisées et traçables** (F10 § 3). Ici, la chaîne est la suivante : le **ticket** de caisse, sa **remontée** au siège, le **chiffre d'affaires déclaré** par le franchisé sur l'extranet, la **redevance d'exploitation** calculée sur ce chiffre (b-1), et les **analyses** des ventes du réseau. Aujourd'hui, le seul contrôle est un rapprochement annuel dans un tableur, après facturation, sans trace des corrections.

| Mesure | Constat de l'annexe 3.2 | Nature | Responsable |
|---|---|---|---|
| (b-2) **Contrôle d'exhaustivité des remontées** : chaque matin, liste des magasins à caisse commune sans transmission de la nuit, alerte au magasin et à la DSI, rattrapage des tickets avant le crédit des points ; pour les autres caisses, relance automatique des fichiers mensuels manquants quelques jours après la fin du mois | environ 300 journées-magasins sans remontée, sans que personne soit prévenu ; 60 fichiers sur 600 en retard ou absents | détective, automatisée | DSI (M. BERTHEVAL) |
| (b-2) **Rapprochement mensuel avant le calcul de la redevance** : comparaison automatique des ventes remontées et du chiffre d'affaires déclaré, magasin par magasin ; au-delà d'un seuil, explication demandée au franchisé et tracée avant la facturation ; pour les magasins à caisse commune, déclaration préremplie à partir des ventes remontées | écart moyen de 1 % et de 4 %, 20 magasins au-delà de 3 %, rapprochement annuel dans un tableur, corrections par courriel | détective (rapprochement) et préventive (déclaration préremplie) | contrôleuse de gestion (Mme LOUVERCHE), avec la DSI |
| (b-3) **Encadrement des annulations et des remises** : chaque vendeur se connecte sous son identifiant (question 3.3) ; une annulation après encaissement ou une remise au-delà d'un seuil exige la validation du responsable du magasin et un motif ; un journal non modifiable les conserve ; un état mensuel par magasin et par vendeur est remis au franchisé, et les magasins atypiques sont examinés avec lui | annulations de 1 % des tickets en moyenne mais de plus de 5 % dans 5 magasins, remises de 2 % des ventes mais de 8 % dans 3 magasins, sans validation ni motif | préventive (validation, identifiant) et détective (état mensuel) | franchisés pour la validation ; DSI pour les règles de la caisse commune ; contrôleuse de gestion pour l'état |
| (b-3) **Copies et ressaisies maîtrisées** : copie quotidienne des données de caisse hors du magasin (incluse pour la caisse commune, recommandée aux autres) ; en cas de panne, ventes notées sur une fiche numérotée et ressaisies sous 24 heures sous l'identifiant de la personne qui ressaisit, avec un repère de mode dégradé | ventes de septembre perdues faute de copie et chiffre d'affaires estimé après le rançongiciel ; ressaisies du 18 décembre faites le lundi, « quand elles l'ont été » | préventive (copie, procédure) et détective (contrôle des ressaisies) | franchisés, sur recommandation de la DSI et du responsable de la sécurité |

Ensemble, ces mesures créent une **piste d'audit** du ticket à la redevance : on doit pouvoir retrouver, pour un mois et un magasin, les tickets, leurs annulations et remises avec leur auteur, la remontée, la déclaration, l'écart expliqué et la redevance facturée.

**Ordre d'engagement** (b-4) : d'abord les mesures qui répondent aux risques **à 9** et qui protègent les données à la source, **copies et ressaisies maîtrisées**, en même temps que le **contrôle d'exhaustivité des remontées**, réalisable par la DSI sans effort des magasins ; ensuite le **rapprochement avant facturation** (risque métier à 6), avant la prochaine facturation mensuelle ; enfin l'**encadrement des annulations et des remises**, qui suppose les identifiants personnels de la question 3.3. À terme, la **généralisation de la caisse commune** aux 50 autres magasins supprime l'essentiel des écarts liés aux fichiers mensuels.

**Réponses tolérées**
- Autre rattachement d'un risque à une catégorie s'il est justifié, les quatre catégories restant couvertes (par exemple, le rançongiciel présenté aussi comme une violation de données, ou la dépendance à l'éditeur présentée comme risque métier).
- Probabilité de 3 pour le risque réglementaire (données affichées par la caisse, mot de passe partagé, réseau sans fil commun : toutes les causes présentes), criticité 6, si elle est justifiée.
- Gravité de 2 pour le rançongiciel (un seul franchisé touché, criticité 6) ou de 3 pour le risque métier (chiffres du réseau faussés, criticité 9), si elles sont justifiées par un fait.
- Autres mesures justes : déclaration du chiffre d'affaires remplacée par les ventes remontées pour les magasins à caisse commune ; seuil d'alerte sur les remises ; numérotation continue des tickets contrôlée ; séparation entre la personne qui encaisse et celle qui valide les annulations.
- Ordre différent s'il est justifié par l'évaluation et par la faisabilité.

**Erreurs fréquentes**
- *Liste de risques génériques* (« piratage », « panne ») sans événement redouté ni fait de l'annexe (`JUR-T08`, `JUR-T01`).
- *Évaluation sans l'échelle fournie*, ou criticité sans justification de la probabilité et de la gravité (`JUR-T03`).
- *Fiabilisation confondue avec la conformité fiscale des logiciels de caisse* ou avec le contrôle juridique des franchisés : hors sujet ; on fiabilise des données (F10 § 0, conformité financière et comptable exclue).
- *Mesures sans responsable ni nature*, ou mesures techniques détaillées (paramétrage d'équipements) (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI | cybermenace, défaillance, risque réglementaire, risque métier ; rançongiciel, chaîne d'approvisionnement | F12 § 0 et § 5 | notion de cours |
| Fiabilisation des SI comptables et décisionnels | contrôles applicatifs, habilitations, piste d'audit, sauvegardes | F10 § 2, § 3.1, § 3.2 et § 3.5 | notion de cours |
| RGPD | violation de données, registre, notification en 72 heures | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – La politique de sécurité du réseau, les accès et la continuité de l'encaissement (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » ; `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : mise en œuvre technique non exigée ; aucun paramétrage d'équipement ; aucune démarche de reconnaissance formelle d'une norme ; aucune analyse juridique des règles du réseau ; aucun droit du travail.

**Annexes mobilisées** : annexe 3.3 (constats du responsable de la sécurité, règles du réseau, comptes, accès à distance, coupures, sauvegardes, témoignages), annexe 3.2 (panne du 18 décembre, rançongiciel, échelle), annexe 3.5 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (120 magasins, 85 franchisés indépendants, 1 400 personnes dont des apprentis et des saisonniers, DSI de 14 personnes).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (document approuvé par la direction : objectifs, périmètre, principes, organisation, règles, contrôle) ; objectifs exprimés en disponibilité, intégrité, confidentialité et traçabilité, appliqués à l'encaissement, aux ventes et aux données des clients | 0,5 |
| a-2 | Fondement sur l'analyse des risques (risques évalués, priorités) ; périmètre (siège, outils communs, environnement des magasins, prestataires) ; organisation (approbation par la présidente, responsable de la sécurité, franchisés, comité des franchisés, animateurs, éditeurs) | 0,5 |
| a-3 | Quatre règles, en distinguant ce que le franchiseur impose (outils communs) et ce qu'il recommande (environnement des magasins), chacune reliée à un constat | 0,5 |
| b-1 | Gestion des identités et des accès : identifiant personnel adapté au rythme du magasin, profils par rôle, arrivées et départs (apprentis, saisonniers), revue périodique ; accès à distance des éditeurs ouverts à la demande et tracés | 0,5 |
| b-2 | Continuité distinguée de la reprise ; continuité de l'encaissement (mode hors ligne activé, procédure dégradée écrite, décision, assistance) ; reprise (retour à la caisse, ressaisie, crédit des points, restauration) | 0,5 |
| b-3 | Durée maximale d'interruption et perte de données admissibles proposées pour l'encaissement et justifiées par l'annexe, exercices et restauration des copies du siège | 0,5 |

**Réponse attendue**

*3.3 a) – La politique de sécurité du réseau*

La **politique de sécurité du système d'information** (PSSI) est le document de référence, **approuvé par la direction**, qui fixe, à partir d'une **analyse des risques**, les objectifs de sécurité, le périmètre, les principes, l'organisation et les responsabilités, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). Ses objectifs se formulent en **disponibilité, intégrité, confidentialité** et **traçabilité** (a-1) :
- **disponibilité** de l'encaissement, d'abord à l'ouverture et le week-end (panne d'un samedi de décembre, 180 coupures de plus d'une heure) ;
- **intégrité** des ventes, qui fondent la redevance et les analyses (question 3.2) ;
- **confidentialité** des données des 260 000 clients fidèles ;
- **traçabilité** des actions : savoir qui a encaissé, annulé, exporté ou s'est connecté à distance, ce qui est impossible avec un mot de passe partagé.

**Fondement, périmètre et organisation** (a-2) :
- *Analyse des risques* : la politique part des risques évalués (rançongiciel et indisponibilité de la caisse à 9, chiffres inexacts à 6, données des clients à 4) et traite d'abord les plus critiques ; elle peut s'appuyer sur la logique d'ISO/IEC 27001:2022 (appréciation et traitement des risques, mesures organisationnelles, humaines, physiques et technologiques), utilisée comme référentiel, sans démarche de reconnaissance formelle.
- *Périmètre* : le siège (ERP, extranet, messagerie) ; les outils communs utilisés dans les magasins (caisse commune, application, extranet, tablettes de commande) ; l'environnement propre des magasins (ordinateur du bureau, réseau sans fil, tablettes, autres caisses), traité par recommandation ; les prestataires (OPALDIS Logiciels, autres éditeurs, prestataire de l'application, agence).
- *Organisation* : la présidente approuve la politique en comité de direction ; le responsable de la sécurité, M. TALMONDEAU, la rédige, la tient à jour et en contrôle l'application, avec un accès direct à la direction ; la DSI met en œuvre les règles sur les outils communs ; chaque franchisé est responsable de la sécurité de ses magasins et désigne un référent ; le comité des franchisés est consulté sur les règles avant leur adoption, comme le demande M. GRESSOUD ; les animateurs de secteur relaient et vérifient ; le centre de formation intègre la sécurité à la formation initiale des franchisés et des apprentis ; les éditeurs et le prestataire s'engagent par contrat.

**Quatre règles** (a-3) :

| Règle | Statut | Constat |
|---|---|---|
| 1. Chaque personne utilise la caisse commune sous son identifiant personnel, avec des droits limités à son rôle ; le compte est fermé à son départ | **imposée** (outil commun) | mot de passe partagé dans 50 des 70 magasins ; environ 1 300 comptes actifs pour environ 800 personnes |
| 2. Les éditeurs et les prestataires n'accèdent aux outils communs qu'à la demande, sous un compte nominatif, et chaque accès est tracé | **imposée** (outils communs et contrats) | éditeurs connectés à tout moment sans prévenir ; témoignage de M. CHASTELOUP |
| 3. Chaque magasin dispose d'une copie quotidienne de ses données hors du magasin et maintient à jour ses tablettes et ses postes | **recommandée** (environnement du magasin), avec un service proposé par ORBANELLE | ventes perdues après le rançongiciel ; tablettes sans mises à jour de sécurité |
| 4. Le réseau sans fil des clients est séparé de celui des caisses et des tablettes, et les équipes sont sensibilisées à l'hameçonnage | **recommandée** pour le réseau sans fil ; sensibilisation **intégrée** à la formation initiale donnée par ORBANELLE | réseau partagé dans 25 magasins ; faux courriel de livraison ; aucune formation à la sécurité |

*3.3 b) – Identités, accès et continuité de l'encaissement*

**La gestion des identités et des accès** (b-1) organise le cycle de vie des comptes (arrivée, changement de rôle, départ), attribue les droits selon le rôle et le principe du **moindre privilège**, et les fait **revoir** régulièrement (F12 § 3) :
- *Identifiant personnel adapté au magasin* : un code court ou un badge par personne pour encaisser, plus rapide qu'un mot de passe, ce qui répond à l'objection de Mme POULVERAC sans dicter l'organisation de l'équipe ; une authentification renforcée (deux facteurs) pour les actions sensibles : administration, exports, accès à distance.
- *Profils par rôle* : vendeur (encaisser), responsable du magasin (annuler, accorder une remise, valider), franchisé (états de ses magasins, gestion de ses comptes), siège.
- *Arrivées et départs* : le franchisé crée et ferme les comptes de ses salariés ; les comptes des apprentis et des saisonniers portent une date de fin, la fin du contrat ; un compte inutilisé depuis un mois est désactivé.
- *Revue* : chaque trimestre, le franchisé confirme la liste des comptes actifs de ses magasins ; la DSI suit l'écart entre comptes et personnes (environ 500 comptes de trop aujourd'hui).
- *Éditeurs et prestataires* : accès à distance ouvert à la demande par la DSI ou le magasin, pour une durée limitée, sous un compte nominatif, et tracé ; les 40 comptes d'administration de l'application sont revus (question 3.1).

**La continuité et la reprise de l'encaissement** (b-2) : le **plan de continuité d'activité** maintient l'activité critique, ici l'encaissement, éventuellement en **mode dégradé**, pendant l'incident ; le **plan de reprise** organise le retour à la normale du système et des données après l'incident (F12 § 4).
- *Continuité* : activer, dans les 70 magasins, la fonction hors ligne de la caisse commune, qui enregistre les ventes sur le terminal et les transmet au retour de la connexion ; prévoir un second accès à internet dans les magasins les plus exposés aux coupures ; écrire une procédure dégradée simple (qui décide de passer en mode dégradé, fiche de vente numérotée à la place du cahier, acceptation des paiements, information des clients fidèles) ; assistance joignable dès l'ouverture des magasins ; alerte de l'éditeur aux magasins en cas d'incident.
- *Reprise* : retour sur la caisse, transmission des ventes enregistrées hors ligne, ressaisie des fiches sous 24 heures et contrôle par le rapprochement de la question 3.2, crédit des points ; pour le siège, restauration de l'ERP et de l'extranet à partir de copies vérifiées.

**Durée maximale d'interruption et perte de données admissibles** (b-3), pour l'encaissement :
- **durée maximale d'interruption** de l'encaissement : quelques minutes, le temps de passer en mode hors ligne ou en procédure dégradée, car un magasin ne peut pas cesser de vendre ; retour à la caisse commune normale en moins d'une heure pendant les heures d'ouverture. La panne de trois heures du 18 décembre et les 180 coupures de plus d'une heure montrent l'écart avec la situation actuelle ;
- **perte de données admissible** : aucune vente perdue, puisque chaque vente fonde le chiffre d'affaires déclaré, la redevance et les points ; toute vente faite en mode dégradé doit être enregistrée sur le terminal ou sur une fiche, puis reprise ;
- pour l'ERP du siège, une perte d'une journée au plus (copie quotidienne au lieu d'hebdomadaire) et une remise en service en quelques jours, compatible avec une facturation mensuelle des redevances.
Le dispositif est **testé** : un exercice par an dans quelques magasins volontaires (connexion coupée un matin), et une restauration d'essai des copies du siège deux fois par an, aucune n'ayant jamais été faite. ISO 22301:2019 sert de référence en principe.

**Réponses tolérées**
- Autres règles justes, si deux au moins sont imposées sur les outils communs et deux au moins recommandées, chacune reliée à un constat : appareils retirés effacés, exports de fichiers de clients réservés au responsable et tracés, charte d'usage pour les salariés des magasins.
- Durées différentes si elles sont justifiées par l'encaissement (par exemple, retour à la caisse en deux heures) ; perte de données exprimée comme « aucun ticket non repris ».
- Un modèle de responsabilité partagée entre franchiseur et franchisés, ou une démarche d'analyse des risques nommée (EBIOS Risk Manager, version 1.5 de 2024, ou ISO/IEC 27005:2022), si elle est appliquée au cas.

**Erreurs fréquentes**
- *Politique de sécurité confondue avec la charte informatique* (`ET-27`), ou politique sans organisation ni responsables.
- *Imposer aux franchisés ce que les règles du réseau ne permettent pas d'imposer*, ou ne rien imposer du tout ; analyse juridique des règles du réseau (non attendue).
- *Continuité et reprise confondues*, durée maximale d'interruption et perte de données admissibles inversées ou non justifiées (`ET-02`, `ET-03`, `JUR-S02`).
- *Mot de passe complexe présenté comme une authentification à deux facteurs* (`ET-28`) ; mesures de paramétrage technique (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | CID et traçabilité, document approuvé par la direction, organisation, règles | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | système de management fondé sur les risques, 93 mesures, en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Gestion des identités et des accès | cycle de vie, rôles, moindre privilège, revues, authentification multifacteur | F12 § 3 ; F10 § 3.1 | notion de cours |
| Continuité et reprise | plan de continuité, plan de reprise, durée maximale d'interruption (RTO), perte de données admissible (RPO), tests | F12 § 4 | notion de cours |
| ISO 22301:2019 | management de la continuité d'activité, en principe | `iso_22301_2019` ; F12 § 4 | en vigueur |
| EBIOS Risk Manager (version 1.5, 2024) et ISO/IEC 27005:2022 | démarches d'analyse des risques, réponses tolérées | `ebios_rm_1_5`, `iso_27005_2022` ; F12 § 2 | en vigueur |

---

### 3.4 – Une gouvernance du système d'information responsable et la mesure de son impact (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété » ; `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'empreinte ni chiffre de l'étude de l'ADEME et de l'Arcep ; aucun cadre de durabilité appliqué à ORBANELLE ; durabilité intégrée à la gouvernance du SI, et non ajoutée à part ; les indicateurs ne reprennent pas ceux du tableau de bord du SI.

**Annexes mobilisées** : annexe 3.4 (clients sans application, ciblage des offres, écrans, fours connectés, tablettes, absence de mesure, demande du comité des franchisés), annexe 3.5 (RGPD, RGESN, loi REEN, méthodes de mesure) et annexe 1.1 (quatrième objectif d'« Orbanelle 2031 », comité de direction, comité des franchisés, équipements des magasins).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI orientée RSE définie (intégration de l'inclusion, de l'éthique et de la sobriété dans les instances, les règles et les choix du SI, non en ajout) ; instance proposée, avec ses participants, dont les franchisés, et son rôle (fréquence appréciée, non exigée) | 0,5 |
| a-2 | Mesure d'inclusion appuyée sur un fait (40 % d'inscrits sans application, 25 % de clients de plus de 65 ans) : canal sans application, application accessible et légère | 0,5 |
| a-3 | Mesure d'éthique appuyée sur un fait (offres de produits sucrés aux collégiens, ciblage sans règles) : règles de ciblage écrites, exclusion des mineurs, validation humaine, données limitées | 0,5 |
| a-4 | Mesure de sobriété appuyée sur un fait, qui interroge le besoin et ne se réduit pas à l'énergie (fours qui envoient une mesure par minute que personne ne lit ; tablettes remplacées au bout de deux ans) | 0,5 |
| b-1 | Démarche de mesure (périmètre, inventaire sans saisie, données d'activité, fabrication et usage, mesure de référence et cibles, revue annuelle) et deux outils adaptés (bilan des émissions selon le GHG Protocol ou la méthode Bilan Carbone, analyse du cycle de vie, EcoIndex, compteurs) | 0,5 |
| b-2 | Trois indicateurs de l'impact environnemental, chacun avec sa formule, sa source, sa fréquence, sa cible et son axe, sans saisie par les magasins (0,5 pour deux indicateurs complets, 1 pour trois) | 1 |

**Réponse attendue**

*3.4 a) – Une gouvernance du système d'information orientée RSE*

Une **gouvernance du SI orientée vers la responsabilité sociétale** intègre l'**inclusion** (personne n'est exclu des services numériques), l'**éthique** (usage loyal des données et des algorithmes) et la **sobriété** (questionner le besoin avant d'équiper ou de produire des données) dans les instances, les règles de décision, les critères de choix et le pilotage du SI ; elle n'est pas un ajout à part, mais un critère de chaque décision (F14 § 0 et § 3).

**L'instance** (a-1) : un **comité du numérique responsable du réseau**, présidé par le directeur (la directrice) des services aux franchisés et du numérique, réunissant la directrice du marketing (application, offres), le responsable de la DSI, le responsable de la sécurité (données des clients), le directeur (la directrice) des produits et de la formation, et deux membres du comité des franchisés ; un panel de clients, dont des clients âgés, est consulté une fois par an. Il se réunit chaque trimestre, adopte une **charte du numérique responsable** soumise au comité de direction, donne un avis sur chaque projet qui touche les clients ou les magasins (inclusion, éthique, sobriété), suit les indicateurs de la question b) et rend compte au comité de direction et au comité des franchisés. Il répond à la demande du comité des franchisés : « dites-nous qui décide ».

**Trois mesures** :

| Dimension | Mesure | Fait de l'annexe 3.4 |
|---|---|---|
| **Inclusion** (a-2) | Garder un accès au programme et à la commande sans application : identification du client fidèle à la caisse par son numéro de téléphone ou par une carte, offres imprimées sur le ticket, commande par téléphone ou au comptoir ; rendre l'application lisible (grands caractères, contrastes) et utilisable sur des téléphones anciens, comme le prévoit le RGESN | les clients inscrits sur papier (40 % des inscrits) qui n'ont pas installé l'application ne reçoivent plus d'offres ; 25 % de clients de plus de 65 ans, dont plusieurs « ne peuvent plus profiter du programme » |
| **Éthique** (a-3) | Écrire les règles du ciblage dans la charte : aucune offre ciblée vers les mineurs, aucune offre de produits sucrés vers les collégiens, liste des données utilisables, possibilité simple de refuser la personnalisation, validation de chaque campagne par la direction du marketing avant envoi ; en principe (annexe 3.5), des données limitées à la finalité annoncée | offres de boissons sucrées et de confiseries aux collégiens à la sortie des cours, écho dans la presse locale ; outil du prestataire sans règles ni relecture |
| **Sobriété** (a-4) | Ne produire que les données qui servent : demander au fabricant des fours une transmission par fournée ou en cas d'anomalie, plutôt qu'une mesure par minute, jour et nuit ; recommander de garder les tablettes au moins quatre ans, de les réparer ou de les réemployer, et de ne plus conseiller leur remplacement au bout de deux ans | une mesure par minute, soit 1 440 par four et par jour, que personne ne consulte ; tablettes remplacées au bout de deux ans alors qu'elles fonctionnent ; fabrication, essentiel de leur impact |

*3.4 b) – Mesurer l'impact environnemental du SI des magasins*

**La démarche** (b-1) :
1. *Fixer le périmètre* : les équipements numériques des magasins (caisses, tablettes, terminaux de paiement, écrans, équipements de connexion, partie numérique des fours) et les services en ligne qu'ils utilisent (caisse commune, application) ; ces équipements appartiennent aux franchisés : la mesure se fait au niveau du réseau, avec leur accord, et ses résultats leur sont restitués.
2. *Inventorier sans faire saisir* : à partir des achats auprès des fournisseurs référencés, des terminaux connus des éditeurs et d'une reprise des appareils retirés, ce qui répond au refus du comité des franchisés.
3. *Collecter les données d'activité* : nombre, âge et durée d'usage des équipements, consommation électrique mesurée par des compteurs dans un panel de magasins volontaires, données fournies par les prestataires des services en ligne.
4. *Estimer l'impact* avec des facteurs d'émission documentés, en tenant compte de la **fabrication** des équipements, qui pèse l'essentiel de leur impact selon le fournisseur, et pas seulement de l'électricité.
5. *Fixer une mesure de référence en 2028*, des cibles jusqu'en 2031 et refaire la mesure chaque année.

**Deux outils** (b-1) : un **bilan des émissions de gaz à effet de serre** du numérique des magasins, selon le GHG Protocol ou la méthode Bilan Carbone, qui fait apparaître la fabrication des équipements achetés parmi les autres émissions indirectes ; l'**analyse du cycle de vie**, pour éclairer un choix précis, par exemple garder, réparer ou remplacer une tablette, sur plusieurs impacts ; à défaut, l'**EcoIndex** pour les pages de l'application et du site, en lien avec l'inclusion, ou des **compteurs** d'électricité dans les magasins témoins.

**Trois indicateurs** (b-2) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Durée moyenne d'usage des tablettes des magasins | somme des durées d'usage des tablettes retirées dans l'année / nombre de tablettes retirées dans l'année | inventaire des équipements numériques des magasins tenu par la DSI, alimenté par les achats auprès des fournisseurs référencés et par la reprise des appareils retirés | annuelle | au moins quatre ans en 2031, contre environ deux ans en 2028 | environnement |
| Consommation électrique mensuelle des équipements numériques par magasin | kWh consommés par les caisses, tablettes, écrans et équipements de connexion des magasins témoins / nombre de magasins témoins | compteurs posés dans un panel d'une dizaine de magasins volontaires, sans saisie par les équipes | mensuelle, synthèse trimestrielle | mesure de référence en 2028, puis baisse de 30 % en 2031 | environnement |
| Émissions de gaz à effet de serre du numérique des magasins par magasin | émissions annuelles estimées (fabrication des équipements répartie sur leur durée d'usage + électricité + services en ligne) / nombre de magasins, en kg CO2e | bilan annuel selon la méthode Bilan Carbone, à partir de l'inventaire, du panel et des données des prestataires | annuelle | mesure de référence en 2028, puis baisse d'un quart d'ici 2031 (cible proposée, au service du quatrième objectif d'« Orbanelle 2031 ») | environnement |

Ces indicateurs alimentent le suivi du comité du numérique responsable ; ils ne demandent aucune saisie aux équipes des magasins, comme l'exige le comité des franchisés.

**Réponses tolérées**
- Autre instance justifiée (comité de direction élargi aux franchisés une fois par trimestre, référent numérique responsable rattaché au directeur des services aux franchisés et du numérique), si les franchisés y sont associés.
- Autres mesures justes : écrans éteints hors des heures d'ouverture et vidéos plus légères (sobriété) ; reprise et reconditionnement des tablettes ; application conforme aux règles d'accessibilité ; refus d'une offre fondée sur des données que le client n'a pas fournies pour cela.
- Autres indicateurs complets et contextualisés : part des tablettes retirées réemployées ou reconditionnées ; volume de données transmises par les fours ; EcoIndex des pages de l'application.
- Autres outils pertinents bien expliqués.

**Erreurs fréquentes**
- *Sobriété réduite à une économie d'énergie* (`ET-12`), ou durabilité traitée comme un ajout, hors de la gouvernance du SI (F14 § 8).
- *Impact environnemental du numérique limité à l'électricité*, en oubliant la fabrication des équipements (`ET-38`).
- *Indicateurs génériques ou incomplets* (formule, source, fréquence, cible ou axe manquant), ou qui imposent une saisie aux magasins (`ET-18`, `JUR-A02`).
- *Calcul d'empreinte ou chiffres extérieurs non fournis* (étude de l'ADEME et de l'Arcep), non attendus (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance du SI orientée RSE | inclusion, éthique, sobriété ; charte, comité | F14 § 0 et § 3 | notion de cours |
| RGESN | écoconception, service utilisable sur des équipements anciens | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
| Loi REEN | sensibilisation, limitation du renouvellement des terminaux | `loi_reen` ; F14 § 2 | en vigueur |
| GHG Protocol et méthode Bilan Carbone | bilan des émissions, trois scopes, fabrication des équipements | `ghg_protocol`, `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| Analyse du cycle de vie | mesure multicritère, de la fabrication à la fin de vie | F14 § 1 | notion de cours |
| EcoIndex | note d'une page web | `ecoindex` ; F14 § 4 | en vigueur |
| RGPD | finalité, minimisation | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |
