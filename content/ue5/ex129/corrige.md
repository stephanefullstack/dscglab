# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 129 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1, audit du SI et critères de performance et de conformité ; § 3, séparation des tâches, habilitations et piste d'audit), F11 blockchain et cryptoactifs (§ 1, registre distribué et clés ; § 3.1, ce que MiCA régit, jetons de monnaie électronique et prestataires agréés ; § 3.2, ce qu'il ne régit pas ; § 3.4, ISO 22739) et `commun/fiches/sapin2_lcbft_mica.md` (§ 3.2 à § 3.4, catégories de jetons, émetteurs et prestataires), F12 sécurité et résilience (§ 1, CID et traçabilité, politique de sécurité, acteurs ; § 2, ISO/IEC 27001:2022, ISO/IEC 27005:2022 et EBIOS Risk Manager ; § 3, gestion des identités et double authentification ; § 5, fraude au faux ordre de virement et rançongiciel), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2, détection de la fraude et analyse comportementale ; § 3, biais et dépendance ; § 4, gouvernance de l'IA ; § 5, AI Act et calendrier après le règlement (UE) 2026/1744), F14 numérique responsable (§ 2, RGESN ; § 3, Green IT et actions par domaine ; § 4, durée de vie des équipements ; § 5, mutualisation et achats responsables), F15 RGPD opérationnel (§ 2, registre des traitements ; § 3, analyse d'impact ; § 4, protection des données dès la conception ; § 5, prestataires qui traitent des données pour le compte du groupe), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1 point, environ 4 minutes et demie), une copie peut traiter chaque item en quelques lignes.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'évaluation du processus de reprise des véhicules d'occasion | `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2,5 |
| 3.2 Le paiement en jetons adossés à l'euro | `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1 |
| 3.3 L'intelligence artificielle contre la fraude | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 La politique de cybersécurité du groupe | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques | 3,5 |
| 3.5 Des showrooms et un site plus sobres | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3,5 |
| **Dossier 3 – Évaluer, sécuriser et rendre plus sobre le système d'information** |  | **14** |

Répartition indicative : connaissances (les quatre critères, cadre de MiCA et d'ISO 22739, IA de détection, politique de sécurité fondée sur l'analyse des risques, Green IT) environ 2,5 points (les items 3.1-1, 3.3-1, 3.4-1 et 3.5-1, et la moitié de l'item 3.2-1) ; analyse des annexes et recommandations environ 11,5 points, soit environ 82 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – L'évaluation du processus de reprise des véhicules d'occasion (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. » (critères définis, constat tiré de l'annexe, recommandation ; conformité au RGPD : registre, prestataires ; piste d'audit en principe). Limites : ni démarche complète d'une mission, ni facteurs de succès d'un audit ; aucune norme d'audit ; aucun audit légal ; aucune écriture ; aucune règle des formalités d'immatriculation.

**Annexes mobilisées** : annexe 3.1 (processus, constats de l'auditrice interne sur 200 reprises de 2028), annexe 3.6 (RGPD) et annexe 1.1 (application de reprise sur tablette, logiciels de gestion de concession, deuxième et troisième objectifs de « BRESCALIN 2032 »).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Les quatre critères définis en une phrase chacun : fiabilité (données exactes, complètes, vérifiables), efficacité (le processus atteint son objectif dans les délais), sécurité (confidentialité, intégrité, disponibilité, traçabilité), conformité au RGPD (traitement inscrit au registre, données limitées, durée de conservation, sécurité, prestataire encadré) ; l'évaluation rapproche un constat du critère et la recommandation traite la cause | 0,5 |
| 2 | Fiabilité : constat (15 % des reprises au-dessus de la cote de plus de 10 % sans validation, environ 0,9 M€ si l'échantillon est représentatif ; 25 % des dossiers sans les douze photos ; 12 % d'écarts à la ressaisie) et recommandation (validation par un responsable au-delà d'un écart à la cote, photos obligatoires avant validation, transmission automatique au logiciel) | 0,5 |
| 3 | Efficacité : constat (ressaisie à quatre jours en moyenne, jusqu'à dix, véhicule absent du stock ; six jours de panne dont deux samedis, environ 140 reprises sur papier) et recommandation (liaison de l'application avec le logiciel de concession, procédure de secours, engagement de disponibilité de l'éditeur) | 0,5 |
| 4 | Sécurité : constat (compte commun et mot de passe au dos des tablettes, aucune traçabilité de qui modifie une cote ; un tiers des tablettes sans verrouillage, deux perdues ; téléphones personnels pendant les pannes) et recommandation (comptes nominatifs, verrouillage, effacement à distance, journal des modifications de cote) | 0,5 |
| 5 | Conformité au RGPD : constat (environ 2 400 copies de pièces d'identité dans les galeries depuis 2026 ; application absente du registre ; aucune durée de conservation ; contrat de l'éditeur muet) et recommandation (photos enregistrées seulement dans l'application, purge des galeries, registre complété, durée fixée, contrat écrit avec l'éditeur) | 0,5 |

Les items 2 à 5 rémunèrent chacun un critère appliqué : constat de l'annexe et recommandation. Un critère sans constat ou sans recommandation vaut au plus la moitié de l'item.

**Réponse attendue**

*Les quatre critères* (item 1)

Évaluer un processus, c'est rapprocher des **constats**, fondés sur des faits vérifiables, d'un **critère** fixé à l'avance ; l'écart fonde l'appréciation, et la **recommandation** traite la cause de l'écart (F10 § 1.1) :
- la **fiabilité** exige des données exactes, complètes et vérifiables : ici, une reprise enregistrée au bon prix, avec un état du véhicule documenté et identique dans tous les outils ;
- l'**efficacité** mesure l'atteinte de l'objectif du processus dans les délais voulus : ici, reprendre le véhicule au juste prix et le mettre vite en vente, ce qui sert le deuxième objectif de « BRESCALIN 2032 » ;
- la **sécurité** couvre la confidentialité, l'intégrité, la disponibilité et la traçabilité des données et des outils ;
- la **conformité au RGPD** exige un traitement inscrit au registre, des données limitées au nécessaire, une durée de conservation définie, des mesures de sécurité et des prestataires encadrés par un contrat écrit (annexe 3.6).

| Critère | Constat tiré de l'annexe 3.1 | Recommandation |
|---|---|---|
| **Fiabilité** (item 2) | **insuffisante** : 30 reprises sur 200 (**15 %**) ont été conclues à plus de 10 % au-dessus de la **cote interne**, sans justification ni validation ; si l'échantillon est représentatif, environ **900 reprises** et environ **0,9 M€** de pertes à la revente en 2028 ; **25 %** des dossiers n'ont pas les douze photos, et les défauts sont découverts à la réception ; **12 %** des dossiers présentent un écart entre la fiche et le logiciel après ressaisie | **contrôle dans l'application** : au-delà d'un écart fixé à la cote (par exemple 5 %), la reprise exige une justification écrite et la validation du chef des ventes ; validation impossible tant que les douze photos ne sont pas prises ; **transmission automatique** de la fiche au logiciel de concession, qui supprime la ressaisie et ses écarts |
| **Efficacité** (item 3) | **insuffisante** : la fiche est ressaisie en moyenne **quatre jours ouvrés** après la reprise, jusqu'à dix : le véhicule n'apparaît dans aucun stock et sa préparation pour la vente attend ; l'application a été **indisponible six jours**, dont **deux samedis**, sans procédure de secours : environ **140 reprises** sur papier, à ressaisir | **liaison** de l'application avec les logiciels de concession (fiche transmise dès la signature) ; **procédure de secours** écrite (fiche papier type, saisie dans l'application dès son retour, photos prises avec une tablette de secours et jamais avec un téléphone personnel) ; **engagement de disponibilité** et information en cas de panne demandés à l'éditeur, avec priorité au samedi |
| **Sécurité** (item 4) | **insuffisante** : **compte commun** par site, mot de passe **inscrit au dos des tablettes** : on ne peut savoir quel vendeur a saisi ou modifié une cote, ce qui empêche aussi d'expliquer les surévaluations (traçabilité, intégrité) ; **un tiers** des tablettes sans code de verrouillage, **deux tablettes perdues** en 2028 avec leurs données ; photos des pièces d'identité prises avec des **téléphones personnels** pendant les pannes (confidentialité) | **comptes nominatifs** pour chaque vendeur et mot de passe retiré des tablettes ; **journal des modifications** de cote (qui, quand, quel écart), qui crée une piste d'audit (F10 § 3) ; **verrouillage obligatoire** et **effacement à distance** des tablettes perdues ; interdiction des téléphones personnels pour les pièces d'identité |
| **Conformité au RGPD** (item 5) | **non conforme** : environ **2 400 photos** de pièces d'identité et de certificats d'immatriculation sur dix tablettes, gardées depuis **2026** dans des galeries partagées, sans nécessité ; l'application **n'est pas inscrite au registre** ; **aucune durée de conservation** n'est fixée ; le **contrat de l'éditeur**, qui héberge les fiches, ne dit rien de la protection ni de la suppression des données | photos prises **dans l'application**, enregistrées avec la fiche et jamais dans la galerie ; **purge** immédiate des galeries ; **registre complété** (finalité, données, personnes concernées, destinataires, durée, mesures de sécurité) ; **durée de conservation** fixée pour les fiches et les copies ; **contrat écrit** avec l'éditeur sur la sécurité, la confidentialité et la suppression des données (F15 § 2 et § 5) |

Les critères se renforcent : le compte commun est à la fois un défaut de sécurité et la raison pour laquelle personne ne peut expliquer les surévaluations ; la ressaisie nuit à la fois à la fiabilité et à l'efficacité. Je commencerais par les recommandations sur la fiabilité de la cotation et sur les comptes nominatifs, parce que leur effet financier est le plus fort, puis par la purge des pièces d'identité, la plus simple à réaliser.

**Réponses tolérées**
- Efficience mentionnée en plus des quatre critères (temps de ressaisie consommé au regard du résultat), sans être exigée.
- Constats rattachés à un autre critère s'ils sont justifiés : écarts de ressaisie classés en efficacité ; tablettes perdues classées en RGPD (violation possible de données) ; pannes classées en sécurité (disponibilité).
- Recommandations présentées en plan d'action avec un responsable et une échéance, ou rattachées à ISO/IEC 27001:2022 (mesures relatives aux accès et aux fournisseurs), si chacune répond à un constat.
- Appréciation graduée (« partiellement satisfaisant ») si elle est justifiée.

**Erreurs fréquentes**
- *Critères récités sans application* au processus de reprise, ou recommandation sans constat de l'annexe (`JUR-T01`, `ET-39`).
- *Démarche complète d'une mission d'audit* ou facteurs de succès à la place de l'évaluation demandée (`JUR-T07`).
- *Évaluation confondue avec l'audit légal des comptes*, ou traitement des pertes de revente par des écritures (`ET-34`).
- *Dérive vers le droit des données personnelles* (bases légales, droits des personnes, pouvoirs de l'autorité de contrôle) ou vers la réglementation de l'immatriculation, qui ne sont pas demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, critères de performance et de conformité | critère, constat, appréciation, recommandation ; fiabilité, efficacité, sécurité, conformité | F10 § 1.1 | notion de cours |
| Habilitations et piste d'audit | comptes nominatifs, journal des modifications, validation par un responsable | F10 § 3 ; F12 § 3 | notion de cours |
| RGPD | registre des traitements, durée de conservation, minimisation, prestataire encadré par un contrat écrit | `rgpd` ; F15 § 2 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.2 – Le paiement en jetons adossés à l'euro (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO » (catégories de jetons, émetteurs, prestataires agréés, fin des enregistrements nationaux ; ISO 22739, norme de vocabulaire). Limites : aucune analyse juridique ; aucune règle fiscale ; aucune écriture ; aucun développement ; aucun portefeuille de jetons à organiser.

**Annexes mobilisées** : annexe 3.2 (courriel du client, plaquette de MONEVRANCE, réaction de M. LANDRIVEL), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (centres de véhicules d'occasion, deuxième objectif de « BRESCALIN 2032 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Cadre appliqué au cas, en principe : jetons adossés à une seule monnaie officielle = catégorie des jetons de monnaie électronique, dont l'émetteur doit être un établissement de crédit ou de monnaie électronique (statut ignoré par le client) ; service de MONEVRANCE (recevoir les jetons, les échanger contre des euros) = service sur cryptoactifs soumis à agrément ; enregistrement national de 2023 insuffisant depuis le 2 juillet 2026, « agréée par les autorités européennes » à vérifier ; ISO 22739 = vocabulaire, « plateforme conforme » sans portée ; MiCA ne supprime ni le risque de l'émetteur ni celui du prestataire | 0,5 |
| 2 | Recommandation motivée : ne pas accepter l'offre en l'état ; n'accepter qu'avec un prestataire dont l'agrément est vérifié sur la liste officielle et des jetons d'un émetteur autorisé, véhicule remis seulement après réception des euros, aucun jeton conservé par le groupe (refus de la proposition de M. LANDRIVEL) ; sinon virement bancaire | 0,5 |

**Réponse attendue**

*Le cadre réglementaire, en principe* (item 1)

- **Les jetons du client** : le **règlement MiCA** (règlement (UE) 2023/1114, applicable depuis le 30 décembre 2024, et depuis le 30 juin 2024 pour les jetons stables) encadre l'émission des jetons stables ; un jeton qui vise à conserver une valeur stable en se référant à **une seule monnaie officielle**, l'euro, relève de la catégorie des **jetons de monnaie électronique**, qui ne peuvent être émis que par un **établissement de crédit** ou un **établissement de monnaie électronique** (annexe 3.6 ; F11 § 3.1). Le client **ignore le statut de l'émetteur** : la promesse « un jeton vaut toujours un euro » ne vaut que ce que vaut l'émetteur, et rien ne garantit qu'il est autorisé.
- **Le service de MONEVRANCE** : recevoir les jetons sur son portefeuille et les **échanger contre des euros** versés au groupe est un **service sur cryptoactifs**, réservé aux prestataires **agréés** selon MiCA (ou aux établissements déjà régulés qui l'ont notifié). MONEVRANCE invoque un **enregistrement national de 2023** : depuis le **2 juillet 2026**, seuls les prestataires agréés selon MiCA peuvent exercer en France ; « agréée par les autorités européennes » ne dit ni par quelle autorité ni pour quels services : l'agrément est à **vérifier sur la liste officielle** de l'autorité compétente.
- **ISO 22739:2024** fixe seulement le **vocabulaire** des chaînes de blocs et des registres distribués (portefeuille, jeton, nœud) ; elle aide à lire la plaquette et à rédiger les exigences du groupe, mais ce n'est **ni une norme d'exigences ni une norme certifiable** : « plateforme conforme à la norme ISO 22739 » n'apporte aucune garantie (F11 § 3.4).
- MiCA protège contre les prestataires non autorisés ; il ne supprime ni le **risque de l'émetteur** ni le **risque du prestataire** : la plaquette propose de remettre le véhicule **dès réception des jetons**, alors que les euros n'arrivent que **sous 48 heures** : pendant ce délai, le groupe supporte 85 000 € de risque.

*Recommandation au président* (item 2)

Je recommande de **ne pas accepter l'offre de MONEVRANCE en l'état**. Le groupe ne peut accepter ce paiement qu'à quatre conditions :
- l'**agrément MiCA** du prestataire est vérifié sur la liste officielle, ou le service est fourni par un établissement déjà régulé ;
- les jetons sont des jetons de monnaie électronique d'un **émetteur autorisé** ;
- le véhicule n'est remis qu'**après réception des euros** sur le compte du groupe ;
- **aucun jeton n'est conservé** par le groupe. La proposition de M. LANDRIVEL est à refuser : le groupe n'a ni l'organisation ni la sécurité nécessaires pour conserver des jetons, puisque la perte de la clé privée vaut perte des jetons (F11 § 1), et ce n'est pas son métier.

Une commission de 850 € (1 %) pour un seul client ne justifie pas un nouveau canal. À défaut, le groupe propose au client un **virement bancaire** avant la livraison. Une généralisation ne serait étudiée qu'au vu d'une demande réelle de la clientèle.

**Réponses tolérées**
- Refus pur et simple du paiement en jetons, s'il est justifié par l'incertitude sur l'émetteur et sur le prestataire et par l'absence de besoin réel.
- Acceptation encadrée par la banque du groupe, qui fournirait elle-même le service après notification, si les conditions de remise du véhicule et l'absence de jetons détenus par le groupe sont posées.
- Mention de la vigilance sur l'origine des fonds d'un paiement inhabituel, sans analyse juridique.
- Mention de la volatilité des autres cryptoactifs, distinguée des jetons de monnaie électronique.

**Erreurs fréquentes**
- *Attribuer au règlement sur les cryptoactifs des questions qu'il ne traite pas* (impôts, règles des comptes), ou le présenter comme une garantie de valeur (`ET-35`).
- *ISO 22739 présentée comme une norme certifiable* ou comme une garantie de qualité de la plateforme : c'est un vocabulaire.
- *Enregistrement national présenté comme suffisant* après le 2 juillet 2026, ou agrément accepté sur la seule foi de la plaquette.
- *Opportunités sans risques* : l'enthousiasme du directeur des véhicules d'occasion repris sans examen (`ET-19`).
- *Analyse juridique développée* des jetons ou des contrats, ou détail technique de la chaîne de blocs — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| MiCA | jetons de monnaie électronique, émetteurs autorisés, prestataires de services sur cryptoactifs agréés, fin des enregistrements nationaux au 2 juillet 2026 | `mica` ; F11 § 3.1 et § 3.2 ; fiche commune § 3.2 à § 3.4 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| Clés et conservation | perte de la clé privée = perte des jetons | F11 § 1 | notion de cours |

---

### 3.3 – L'intelligence artificielle contre la fraude (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection de la fraude, analyse comportementale des connexions ; limites : fausses alertes, biais, explicabilité ; conditions d'usage). Limites : aucun développement d'algorithme ; aucun droit du crédit ; aucune qualification pénale ; aucun classement juridique d'un outil au regard de l'AI Act.

**Annexes mobilisées** : annexe 3.3 (note de Mme VALMESTE, propositions de FINELVA et d'ORBELTIS, position du président), annexe 3.6 (AI Act, RGPD) et annexe 1.1 (logiciels de concession, portails des constructeurs, progiciel de comptabilité, ORBELTIS, troisième objectif de « BRESCALIN 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Apport de l'IA à la détection des risques présenté : apprentissage automatique qui apprend à partir de données à classer des cas ou à repérer des écarts au comportement habituel, et produit un score ou une alerte, non une certitude ; distinct de l'IA générative (utilisée ici par les fraudeurs) | 0,5 |
| 2 | Apports des deux outils appliqués au cas : FINELVA (contrôle de toutes les pièces des 10 000 demandes, traces invisibles à l'œil comme les deux faux fabriqués par IA générative, contrôle homogène dans toutes les concessions) ; ORBELTIS (surveillance continue des connexions de 600 utilisateurs, détection des cas de 2028 : compte d'un vendeur parti, 3 000 fiches exportées un dimanche, commande de nuit depuis l'étranger, journaux que personne ne lit) | 0,5 |
| 3 | Trois limites justifiées par l'annexe (par exemple : fausses alertes, environ 300 dossiers authentiques signalés par an contre six fraudes, et vingt alertes par semaine ; données d'entraînement inconnues, biais et performance non vérifiée sur les dossiers du groupe, une falsification sur dix non détectée ; score sans explication ; surveillance limitée aux heures ouvrées alors que les fraudes ont eu lieu un samedi, un dimanche et de nuit ; pièces conservées cinq ans par FINELVA) ; deux limites justifiées valent 0,5 | 1 |
| 4 | Supervision humaine et données : aucun blocage automatique, le score déclenche un examen par une personne désignée selon une procédure (pièces originales, contre-appel) ; destinataire des alertes d'ORBELTIS et suite à leur donner définis, y compris la nuit et le week-end ; essai sur les dossiers du groupe avant décision ; données limitées et durée de conservation fixée | 0,5 |
| 5 | AI Act et RGPD en principe : approche par les risques, maîtrise de l'IA du personnel qui traite les alertes, documentation et classement de l'outil à demander à FINELVA, l'annexe III vise l'évaluation de la solvabilité mais exclut la détection des fraudes financières : contrôle humain et qualité des données sont ici des conditions de bon usage, et non des obligations du haut risque ; RGPD : registre, finalité, minimisation, durée, contrat écrit avec FINELVA et ORBELTIS, analyse d'impact avant déploiement (évaluation de personnes, décision automatisée, usage innovant, grande échelle) | 0,5 |
| 6 | Recommandation motivée, en réponse au président (par exemple : oui aux deux outils comme aides à la détection, essai de l'outil de FINELVA sans blocage automatique, service d'ORBELTIS avec un circuit d'alerte, mesures organisationnelles immédiates) | 0,5 |

**Réponse attendue**

*Ce que l'IA apporte à la détection des risques* (item 1)

Les outils de détection reposent sur l'**apprentissage automatique** : un modèle apprend à partir de données, soit à **classer** des cas à partir d'exemples connus (documents authentiques et falsifiés), soit à repérer des **écarts au comportement habituel** d'un compte (analyse comportementale). Il produit un **score** ou une **alerte**, c'est-à-dire une probabilité, et non une certitude : l'IA n'est pas infaillible, elle oriente le contrôle humain (F13 § 1 et § 2). Il ne faut pas la confondre avec l'**IA générative**, qui produit des contenus nouveaux : ici, c'est elle qui sert aux fraudeurs pour fabriquer des justificatifs crédibles. L'IA sert ainsi à la **détection**, et à la **prévention** quand l'alerte arrive avant la perte.

*Les apports des deux outils* (item 2)

| Outil | Apports appliqués au cas |
|---|---|
| **Détection des documents falsifiés (FINELVA)** | contrôle de **toutes les pièces** des quelque **10 000 demandes** annuelles, au lieu d'un contrôle à l'œil par des vendeurs ; repérage de traces **invisibles à l'œil** (retouche de l'image, incohérences), comme les deux faux justificatifs fabriqués par IA générative ; contrôle **homogène** dans toutes les concessions, alors que quatre des six fraudes sont passées par la même concession, un samedi ; enjeu : 240 k€ de véhicules disparus et 90 k€ de pertes pour le groupe en 2028 |
| **Détection des connexions anormales (ORBELTIS)** | **surveillance continue** des connexions des quelque **600 utilisateurs** aux logiciels de concession, au progiciel de comptabilité et aux portails ; elle aurait signalé les cas de 2028 : le **compte d'un vendeur parti** depuis trois mois qui exporte environ **3 000 fiches** un dimanche, la commande de pièces de **25 k€** passée de nuit **depuis l'étranger** ; elle exploite des journaux que **personne ne lit** aujourd'hui et qui ne sont gardés que 30 jours |

*Trois limites* (item 3)

1. **Les fausses alertes** : 3 % des dossiers authentiques signalés, c'est environ **300 dossiers par an** contre **six** fraudes découvertes en 2028, soit une cinquantaine de fausses alertes pour une fraude. Le **blocage automatique** voulu par FINELVA écarterait chaque année quelque 300 clients honnêtes : ventes perdues, image dégradée, sentiment d'injustice. ORBELTIS annonce en outre une **vingtaine d'alertes par semaine** au début : sans organisation, elles seront ignorées.
2. **Des données d'entraînement inconnues et une performance non vérifiée** : FINELVA ne dit ni l'origine ni la période des « millions de documents » ; s'ils ne représentent pas les clients du groupe (clients professionnels, documents étrangers, nouveaux procédés de falsification), l'outil peut être **biaisé** et signaler plus souvent certains profils. « Neuf falsifications sur dix » est une annonce commerciale, non vérifiée sur les dossiers du groupe, et laisse passer une fraude sur dix.
3. **L'opacité du score** : le score de 0 à 100 n'indique pas ce qui le motive ; le groupe ne peut ni expliquer un refus au client, ni corriger une erreur, ni améliorer ses propres contrôles.

D'autres limites sont acceptées : **surveillance d'ORBELTIS limitée aux heures ouvrées**, alors que les fraudes ont eu lieu un samedi, un dimanche et de nuit ; personne au groupe pour recevoir les alertes ; **dépendance** envers FINELVA, qui conserverait **cinq ans** des pièces, y compris celles des dossiers de BELCAURE Finance, pour améliorer son outil ; **course aux armements** : les fraudeurs adapteront leurs faux à l'outil.

*Supervision humaine et données* (item 4)

- **Aucune décision automatique** : un score élevé déclenche un **examen par une personne désignée** et formée (par exemple un responsable administratif par concession, ou une cellule au siège, distincte du vendeur qui a intérêt à conclure la vente), selon une procédure écrite : demande des pièces originales, contre-appel de l'employeur ou de la banque, vérification de l'adresse de livraison. La décision de financer reste celle de l'organisme de financement.
- **Circuit des alertes d'ORBELTIS** : un destinataire désigné au groupe, des actions prévues pour chaque type d'alerte (suspendre un compte, bloquer une commande), une **astreinte** pour les alertes graves la nuit et le week-end.
- **Données** : essai sur les dossiers du groupe, dont les six fraudes de 2028, pour mesurer la détection et les fausses alertes avant toute décision ; seuil ajusté au vu de l'essai ; données transmises limitées au nécessaire ; durée de conservation fixée par écrit, sans réutilisation des dossiers de BELCAURE Finance par FINELVA ; journaux de connexion conservés assez longtemps pour enquêter, mais pour une durée définie.

*AI Act et RGPD, en principe* (item 5)

- **AI Act** (règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744) : approche par les risques. Le groupe, qui **utiliserait** ces outils, doit assurer depuis le 2 février 2025 un niveau suffisant de **maîtrise de l'IA** de son personnel, à commencer par ceux qui traiteront les alertes. Le classement des outils n'est pas à établir : le groupe demande à FINELVA, qui le fournit, sa documentation et son classement. L'annexe III range parmi les systèmes à haut risque l'évaluation de la solvabilité des personnes, dont les obligations (gestion des risques, qualité des données, journalisation, **contrôle humain**) s'appliqueront à compter du **2 décembre 2027**, mais elle en exclut les systèmes utilisés pour détecter les fraudes financières : le groupe ne fonde donc pas le contrôle humain sur ces obligations, il l'impose comme condition d'usage, et demande à FINELVA de confirmer que son outil se limite à la détection de la fraude (annexe 3.6 ; F13 § 5).
- **RGPD** : les deux outils traitent des données personnelles, celles des **clients** (pièces d'identité, revenus) et celles des **salariés** (connexions). Le groupe les inscrit au **registre**, limite leur usage à la lutte contre la fraude et à la sécurité, fixe une **durée de conservation** et encadre FINELVA et ORBELTIS par un **contrat écrit**. Une **analyse d'impact** est à conduire avant le déploiement, car l'outil de FINELVA évalue des personnes, à grande échelle et de façon innovante, et pourrait conduire à une décision automatisée (annexe 3.6 ; F15 § 3).

*Recommandation* (item 6)

Je recommande au président d'adopter les deux outils comme des **aides à la détection**, et non comme des décideurs. Un outil « fiable à 90 % » laisserait passer une fraude sur dix et bloquerait environ 300 clients honnêtes par an.
- **Outil de FINELVA** : essai de trois mois sur toutes les demandes, en mode alerte seulement, puis décision au vu des fraudes détectées et des fausses alertes.
- **Service d'ORBELTIS** : adoption, avec un circuit d'alerte et une astreinte définis avant la mise en service.
- **Mesures immédiates sans IA** : suppression des comptes des salariés partis ; limitation des exports de fiches clients ; contrôle renforcé des dossiers de financement le samedi.

**Réponses tolérées**
- Analyse comportementale désignée par son sigle anglais, ou outil d'ORBELTIS rapproché d'un service de supervision de la sécurité, en principe, sans détail technique.
- Autres limites justifiées : coût de l'abonnement, charge de travail de l'examen des alertes, risque de voir les vendeurs contourner l'outil.
- Recommandation de refuser l'outil de FINELVA, si elle est justifiée par l'opacité, la conservation des pièces et la dépendance, et assortie de mesures organisationnelles de vérification des dossiers.
- Mention de la gouvernance de l'IA (référent, inventaire des usages, charte), sans développement.
- Candidat qui relève qu'un blocage automatique du dossier se rapproche d'une décision sur l'accès au crédit et demande à FINELVA de confirmer le classement de l'outil, sans le classer lui-même.

**Erreurs fréquentes**
- *IA présentée comme infaillible*, ou décision automatique acceptée sans contrôle humain (`ET-19`).
- *IA de détection confondue avec l'IA générative* (`ET-09`).
- *Outil de détection de la fraude présenté comme à haut risque* au titre de l'évaluation de la solvabilité, sans voir l'exception de l'annexe III.
- *Calendrier de l'AI Act daté faux* : les obligations des systèmes à haut risque de l'annexe III ne s'appliquent qu'à compter du 2 décembre 2027 ; ou classement détaillé de l'outil, qui n'est pas demandé.
- *Apports et limites récités sans les chiffres de l'annexe* (300 fausses alertes, six fraudes, vingt alertes par semaine) (`JUR-T01`, `JUR-T03`).
- *Dérive vers le droit du crédit, la qualification pénale de la fraude ou les droits des personnes* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| IA de détection | apprentissage automatique, score, analyse comportementale, distinction avec l'IA générative, biais, dépendance, validation humaine | F13 § 1 à § 4 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA, haut risque de l'annexe III, contrôle humain | `ai_act` ; `omnibus_numerique_ia` ; F13 § 5 | en vigueur, application échelonnée ; haut risque de l'annexe III au 02/12/2027 |
| RGPD | registre, finalité, minimisation, durée de conservation, contrat avec les prestataires, analyse d'impact | `rgpd` ; F15 § 2, § 3 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.4 – La politique de cybersécurité du groupe (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (CID et traçabilité ; objectifs, périmètre, principes, organisation, mesures ; charte et sensibilisation ; mesures suivies par des indicateurs). Limites : aucune mise en œuvre technique ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; aucun atelier détaillé d'EBIOS Risk Manager ; aucun assujettissement à un cadre.

**Annexes mobilisées** : annexe 3.4 (fraude du 12 septembre 2028, cinq scénarios de l'analyse des risques, constats, position du président), annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27005:2022, EBIOS Risk Manager, RGPD) et annexe 1.1 (implantations, applications, ORBELTIS, troisième objectif de « BRESCALIN 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe objectifs de confidentialité, d'intégrité, de disponibilité et de traçabilité, périmètre, principes, organisation, règles et contrôle, décliné en charte et en procédures) et fondée sur l'analyse des risques (mesures choisies et hiérarchisées selon la gravité et la vraisemblance des scénarios, risque résiduel accepté par la direction) ; ni charte seule, ni liste d'outils | 0,5 |
| 2 | Objectifs et périmètre appliqués au cas : disponibilité des ventes et des ateliers, intégrité des paiements et des commandes, confidentialité des données des 210 000 clients et des vendeurs repris, traçabilité ; tous les sites, applications (dont portails, outil de relation client, application de reprise, progiciel en ligne, tableurs), équipements, données, personnes et prestataires (ORBELTIS, éditeurs) | 0,5 |
| 3 | Principes et organisation : approche par les risques, moindre privilège et comptes nominatifs, séparation des tâches pour les opérations sensibles, vérification par un second canal, sauvegardes protégées, sensibilisation, sécurité dans les projets et les achats ; président qui signe et accepte les risques, responsable de la sécurité à désigner, service des SI, ORBELTIS engagée par écrit, directeurs de concession, responsable comptable, salariés (charte) | 0,5 |
| 4 | Une mesure prioritaire justifiée pour chacun des cinq scénarios (contre-appel et double validation des changements de coordonnées bancaires et des règlements ; sauvegardes déconnectées et restauration essayée ; comptes nominatifs et double authentification sur les portails ; exports limités et tracés ; verrouillage et effacement à distance des tablettes) ; trois ou quatre mesures justifiées valent 0,5 | 1 |
| 5 | Ordre de priorité justifié par le niveau de risque et par la facilité de mise en œuvre (fraude au virement, déjà survenue, puis rançongiciel, puis portails, fuite, tablettes) ; des échéances sont appréciées sans être exigées | 0,5 |
| 6 | Suivi et révision : indicateurs suivis par le président, revue annuelle de la politique et de l'analyse des risques, révision après tout incident grave ou changement majeur (modèle d'agent), contrôle par l'audit interne, amélioration continue | 0,5 |

**Réponse attendue**

*Définition* (item 1)

La **politique de sécurité du système d'information** est le document de référence, **approuvé et signé par la direction**, qui fixe les **objectifs** de sécurité (confidentialité, intégrité, disponibilité et traçabilité de l'information), le **périmètre**, les **principes**, l'**organisation** et les rôles, les **règles** et le **dispositif de contrôle** ; elle se décline en **charte** opposable aux utilisateurs et en **procédures** (F12 § 1). Elle est **fondée sur l'analyse des risques** quand ses mesures sont choisies et hiérarchisées à partir des scénarios appréciés selon leur **gravité** et leur **vraisemblance**, et quand la direction accepte en connaissance de cause les **risques résiduels**. C'est la logique des lignes directrices d'ISO/IEC 27005:2022, de la méthode EBIOS Risk Manager et de l'appréciation des risques exigée par ISO/IEC 27001:2022 (annexe 3.6). Comme le demande le président, ce n'est **pas une liste de logiciels** : la fraude de septembre 2028 n'a exploité aucune faille technique, mais l'absence de règle.

*Objectifs et périmètre* (item 2)

- **Objectifs** :
  - **disponibilité** des logiciels de concession et des portails, sans lesquels ventes et ateliers s'arrêtent ;
  - **intégrité** des paiements, des coordonnées bancaires, des commandes et des cotes ;
  - **confidentialité** des données des quelque **210 000 clients**, des vendeurs de véhicules repris et des salariés ;
  - **traçabilité** des actions sensibles (qui a modifié un RIB, une cote, qui a exporté la base).

  Ces objectifs servent le troisième objectif de « BRESCALIN 2032 » et préparent le modèle d'agent, qui multipliera les échanges de données avec les constructeurs A et B.
- **Périmètre** :
  - les sites : siège, douze concessions, deux centres de véhicules d'occasion, atelier de carrosserie ;
  - les applications : trois logiciels de concession, quatre portails, outil de relation client, site des véhicules d'occasion, application de reprise, progiciel de comptabilité et de paie en ligne, tableurs, services en ligne achetés par les concessions ;
  - les équipements : postes, 150 tablettes, serveurs ;
  - les données et les 820 salariés ;
  - les prestataires : ORBELTIS, éditeurs, organismes de financement raccordés.

*Principes et organisation* (item 3)

**Principes** :
- approche par les risques ;
- **moindre privilège** et **comptes nominatifs**, sans compte partagé ;
- **séparation des tâches** pour les opérations sensibles (modifier un RIB, régler un fournisseur) ;
- **vérification par un second canal** de toute demande inhabituelle reçue par courriel ;
- **sauvegardes protégées** et restauration éprouvée ;
- **sensibilisation** de tous les salariés ;
- sécurité intégrée aux **projets** et aux **achats**, y compris ceux des concessions ;
- protection des données dès la conception (F15 § 4).

**Organisation** :

| Acteur | Rôle |
|---|---|
| Président | signe la politique, arbitre les moyens, accepte les risques résiduels ; en rend compte aux associés |
| Responsable de la sécurité du SI, **à désigner** | pilote la politique, l'analyse des risques, les incidents et la sensibilisation ; rattaché au (à la) secrétaire général(e), et non à ORBELTIS, pour garder son indépendance vis-à-vis de l'exploitation |
| Responsable des SI et son service | appliquent la politique dans les projets, les accès et les achats informatiques |
| ORBELTIS | applique les exigences de sécurité du groupe dans l'exploitation (sauvegardes, droits, surveillance), qui doivent être écrites |
| Directeurs de concession | responsables des accès de leurs équipes aux portails ; un correspondant sécurité par site |
| Responsable comptable | procédures de règlement et de modification des coordonnées bancaires |
| Salariés | respectent la charte ; signalent toute demande suspecte |

*Une mesure prioritaire par scénario* (item 4)

| Scénario (niveau) | Mesure prioritaire | Pourquoi |
|---|---|---|
| Fraude au virement (élevé) | tout changement de coordonnées bancaires est **vérifié par contre-appel** à un numéro déjà connu, jamais celui du courriel, et validé par une **seconde personne** ; les règlements au-delà d'un montant fixé exigent deux validations ; sensibilisation de la comptabilité | une seule personne a pu modifier le RIB et régler 380 k€ ; environ 25 tentatives en 2028 |
| Rançongiciel sur un logiciel de concession (élevé) | **sauvegardes déconnectées** du réseau, conservées hors du site, et **restauration essayée** chaque trimestre ; suppression des droits d'administrateur sur les postes | le disque branché en permanence serait chiffré avec le serveur ; une restauration jamais essayée n'existe pas |
| Prise de contrôle d'un compte de portail (élevé) | **comptes nominatifs** et **double authentification** sur les portails A et B, à demander à C et D ; **suppression des comptes** au départ de chaque salarié | identifiants partagés, double authentification disponible mais non activée, comptes des salariés partis toujours actifs |
| Fuite de la base des clients (moyen) | **export de la base réservé** à quelques personnes habilitées, exports tracés ; messageries personnelles interdites par la charte | tout vendeur peut aujourd'hui exporter 210 000 clients |
| Vol de tablettes de reprise (moyen) | **verrouillage obligatoire** et **gestion de la flotte** avec effacement à distance ; aucune copie de pièce d'identité dans la galerie | un tiers des tablettes sans code ; copies de pièces d'identité dans les galeries |

*Ordre de priorité* (item 5)

1. **Fraude au virement**, dans le mois : risque élevé, **déjà réalisé** (380 k€) et répété (25 tentatives) ; la mesure est une procédure, rapide et peu coûteuse.
2. **Rançongiciel**, dans le trimestre : gravité maximale (4), arrêt des ventes et des ateliers ; la mesure demande des travaux d'ORBELTIS.
3. **Portails des constructeurs**, dans le trimestre : risque élevé ; activer la double authentification déjà proposée est rapide.
4. **Fuite de la base des clients**, dans le semestre : risque moyen, mais gravité 4, ce qui la place avant les tablettes.
5. **Tablettes de reprise**, dans le semestre : risque moyen, gravité 2 ; la mesure rejoint les recommandations sur la reprise.

*Suivi et révision* (item 6)

- **Tableau de bord** de la sécurité présenté chaque trimestre au président, avec des indicateurs d'efficacité des mesures :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des changements de coordonnées bancaires vérifiés | nombre de changements de coordonnées bancaires vérifiés par contre-appel et validés par une seconde personne / nombre total de changements enregistrés × 100 | journal des modifications du progiciel de comptabilité et fiches de contrôle de la comptabilité | mensuelle | 100 % dès juillet 2029 | processus |
| Part des comptes des portails nominatifs et protégés par double authentification | nombre de comptes d'accès aux portails des constructeurs nominatifs et protégés par double authentification / nombre total de comptes d'accès aux portails × 100 | inventaire des comptes tenu par le service des SI avec les directeurs de concession | trimestrielle | 100 % à la fin de 2029 pour les portails A et B | processus |

- **Revue annuelle** de la politique et de l'analyse des risques, et **révision** après tout incident grave ou changement majeur : passage au modèle d'agent, nouveaux échanges avec les constructeurs, nouvel outil.
- **Contrôle** par l'audit interne, sur échantillon des accès et des procédures.
- **Amélioration continue**, dans la logique d'ISO/IEC 27001:2022, sans démarche de certification.

**Réponses tolérées**
- Politique présentée selon une autre trame, si les objectifs, le périmètre, les principes, l'organisation, les mesures par scénario, la priorité et la révision y figurent.
- Ordre différent si le candidat le justifie : rançongiciel en premier pour sa gravité, ou portails avant le rançongiciel pour la rapidité de la mesure.
- Autres mesures justifiées : plan de continuité en principe pour le rançongiciel ; procédure d'arrivée et de départ des salariés pour les portails ; clause de sécurité écrite dans le contrat d'ORBELTIS, sans instances de pilotage.
- Responsable de la sécurité rattaché au président, s'il est indépendant de l'exploitation.
- Autres indicateurs complets : taux de réussite des restaurations essayées, part des salariés sensibilisés dans l'année.

**Erreurs fréquentes**
- *Politique de sécurité réduite à une charte ou à une liste d'outils techniques* (`ET-27`, `ET-01`).
- *Confusion entre norme, méthode et solution* : ISO/IEC 27001 est une norme, EBIOS Risk Manager une méthode (`JUR-S06`).
- *Objectifs CID oubliés* ou réduits à la confidentialité, alors que la fraude porte atteinte à l'intégrité et le rançongiciel à la disponibilité (`JUR-S01`).
- *Responsable de la sécurité présenté comme un technicien* ou confié au prestataire d'exploitation (`ET-15`).
- *Mesures techniques détaillées* (paramétrage, architecture, test technique de sécurité) ou *démarche de certification* — hors programme (`JUR-T12`).
- *Mesures sans lien avec les scénarios* ou ordre de priorité non justifié par l'analyse des risques (`JUR-T03`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | CID et traçabilité, objectifs, périmètre, principes, organisation, charte ; acteurs et responsable de la sécurité | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, amélioration continue, en principe, sans certification | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 | lignes directrices de gestion des risques (identification, analyse, évaluation, traitement) | `iso_27005_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | méthode d'appréciation des risques numériques, écosystème, citée sans ateliers détaillés | `ebios_rm_1_5` ; F12 § 2 | en vigueur (version 1.5, 2024) |
| Menaces | fraude au faux ordre de virement (contre-appel), rançongiciel (sauvegardes hors ligne) | F12 § 4 et § 5 | notion de cours |
| RGPD | protection des données dès la conception | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Des showrooms et un site plus sobres (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ». Limites : aucun calcul d'émissions, aucun chiffre d'étude nationale, aucune analyse de coûts, aucun assujettissement à un cadre.

**Annexes mobilisées** : annexe 3.5 (constats de Mme LORVALIN, témoignages), annexe 3.6 (RGESN) et annexe 1.1 (site des véhicules d'occasion, application de reprise sur tablette, ORBELTIS, quatrième objectif de « BRESCALIN 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Green IT défini (réduire l'empreinte environnementale du système d'information lui-même sur tout son cycle de vie : concevoir, acheter, utiliser, faire durer, réemployer), distingué de la seule économie d'énergie ; fabrication des équipements souvent prépondérante ; trois axes présentés | 0,5 |
| 2 | Écoconception : deux pratiques appliquées (site des véhicules d'occasion allégé selon le RGESN : photos adaptées à l'écran et chargées à la demande, vidéo au clic, purge des photos des véhicules vendus ; affichage et bornes dimensionnés au juste besoin : programmation hors des 60 heures d'ouverture, vidéos plus légères, utilité des bornes réexaminée) | 0,5 |
| 3 | Mutualisation : deux pratiques appliquées (douze serveurs utilisés à environ 10 % regroupés sur une infrastructure virtualisée commune exploitée par ORBELTIS ; 140 imprimantes individuelles remplacées par les 16 copieurs partagés avec impression libérée ; ou vidéos téléchargées une seule fois par concession) | 0,5 |
| 4 | Cycle de vie : deux pratiques appliquées (tablettes renouvelées selon leur état et gardées quatre à cinq ans, 75 achats par an ramenés à environ 30 sur cinq ans, réparation des écrans, réemploi ou reconditionnement au lieu de la destruction ; achats centralisés avec critères environnementaux de durabilité, de réparabilité et de reprise) | 0,5 |
| 5 | Trois indicateurs complets (formule, source, fréquence, cible, axe) reliés aux pratiques et différents d'un indicateur de durée d'usage ; 0,5 par indicateur complet | 1,5 |

Une pratique générique, sans lien avec un constat de l'annexe 3.5, vaut au plus la moitié de l'item de son axe ; un indicateur auquel manque l'un des cinq éléments ne compte pas.

**Réponse attendue**

*Le Green IT* (item 1)

Le **Green IT** regroupe les pratiques qui réduisent l'empreinte environnementale du **système d'information lui-même** sur tout son **cycle de vie** : concevoir des services sobres, acheter des équipements durables, les utiliser au juste besoin, les faire durer, puis les réemployer ou les recycler. Il ne se réduit pas à une **économie d'énergie** : pour les terminaux, c'est souvent la **fabrication** qui pèse le plus, d'où l'importance de leur durée de vie (F14 § 3). Il s'organise ici selon trois axes : l'**écoconception** des services (le RGESN de l'annexe 3.6), la **mutualisation** des ressources et la maîtrise du **cycle de vie** des équipements. Il sert directement le quatrième objectif de « BRESCALIN 2032 ».

*Deux bonnes pratiques par axe* (items 2 à 4)

| Axe | Bonne pratique appliquée à l'annexe 3.5 | Effet attendu |
|---|---|---|
| **Écoconception** (item 2) | **alléger le site des véhicules d'occasion**, en appliquant le RGESN : photos adaptées à la taille de l'écran, une dizaine affichées d'abord et les autres chargées à la demande, alors que la plupart des visiteurs regardent moins de dix photos ; vidéo lancée seulement au clic ; **purge** des photos des véhicules vendus après une durée fixée, au lieu de 360 000 photos de plus chaque année | une page d'annonce de quelques mégaoctets au lieu d'environ 30 Mo ; un site plus rapide sur téléphone (70 % des visites ; témoignage du client) ; moins de données stockées et transférées |
| | **dimensionner l'affichage et les bornes au juste besoin** : écrans programmés pour s'allumer seulement pendant les 60 heures d'ouverture, au lieu des 168 heures d'une semaine (près des deux tiers des heures d'allumage supprimées) ; vidéos moins lourdes que la très haute définition ; utilité des douze bornes réexaminée (cinq usages par jour, configuration déjà faite sur les sites des constructeurs) : mise en veille ou retrait au remplacement | moins d'électricité et d'équipements sollicités ; moins de bornes à renouveler |
| **Mutualisation** (item 3) | **regrouper les douze serveurs des concessions**, utilisés à environ 10 % de leur capacité, sur une infrastructure virtualisée commune exploitée par ORBELTIS, et fermer les locaux climatisés des concessions | beaucoup moins de serveurs à fabriquer, à alimenter et à refroidir ; à condition que les liaisons des concessions soient fiables |
| | **remplacer les 140 imprimantes individuelles** par les 16 copieurs partagés, un par site, avec impression recto verso par défaut et impression libérée par badge ; ou **télécharger une seule fois par concession** les vidéos des constructeurs, au lieu d'un téléchargement par écran | moins d'appareils à fabriquer et à entretenir, moins de papier ; moins de données transférées chaque nuit |
| **Cycle de vie des équipements** (item 4) | **faire durer les tablettes** : renouvellement selon leur état et non systématiquement tous les deux ans ; durée portée à quatre ou cinq ans (150 tablettes : 75 achats par an sur deux ans, environ 30 sur cinq ans, soit 60 % de moins) ; **réparation** des écrans cassés et coques de protection ; **réemploi ou reconditionnement** des tablettes remplacées après effacement des données, au lieu de leur destruction | moins d'équipements fabriqués, premier levier pour les terminaux ; témoignage du réceptionnaire |
| | **acheter responsable et centralisé** : achats d'écrans, de bornes et de tablettes regroupés par le service des SI au lieu de concession par concession, avec des **critères environnementaux** : durabilité, garantie longue, réparabilité, disponibilité des pièces, consommation en veille, matériel reconditionné quand il convient, reprise en fin de vie | des équipements qui durent plus longtemps et une fin de vie maîtrisée |

*Trois indicateurs* (item 5)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Poids moyen d'une page d'annonce du site des véhicules d'occasion (écoconception) | somme des données transférées à l'ouverture des pages d'annonce / nombre de pages d'annonce ouvertes | mesures du service des SI sur le site des véhicules d'occasion | mensuelle | 3 Mo au plus à la fin de 2030, contre environ 30 Mo en 2029 | environnement |
| Taux moyen d'utilisation de la capacité des serveurs (mutualisation) | capacité moyenne utilisée par les serveurs du groupe / capacité installée × 100 | relevés de supervision fournis par ORBELTIS | mensuelle | au moins 50 % à la fin de 2030, contre environ 10 % dans les concessions en 2029 | environnement |
| Part des achats informatiques comportant des critères environnementaux (cycle de vie) | nombre d'achats d'écrans, de bornes, de tablettes et d'imprimantes dont le cahier des charges comporte des critères de durabilité, de réparabilité et de reprise / nombre total de ces achats × 100 | registre des achats tenu par le service des SI | semestrielle | 100 % dès 2030, contre 0 % en 2028 | environnement |

**Réponses tolérées**
- Pratiques classées dans un autre axe, si le classement est justifié : programmation des écrans présentée comme une pratique de sobriété des usages, rattachée à l'écoconception du service d'affichage ; achats responsables rattachés au cycle de vie ou présentés à part.
- Durées cibles différentes pour les tablettes (trois ou quatre ans), si elles sont justifiées ; ordres de grandeur exprimés qualitativement.
- Hébergement en nuage proposé pour la mutualisation, si la limite est vue : l'empreinte est déplacée chez le fournisseur sans disparaître (F14 § 5).
- Autres indicateurs complets : part des écrans éteints hors des heures d'ouverture ; part des tablettes remplacées réemployées ou reconditionnées ; nombre de serveurs physiques en service.

**Erreurs fréquentes**
- *Green IT confondu avec la seule économie d'énergie* (extinction des écrans pour toute réponse) (`ET-12`).
- *Empreinte réduite à l'électricité*, fabrication des équipements oubliée (`ET-38`).
- *Pratiques génériques* sans lien avec l'annexe, ou un axe sans pratique (`JUR-T01`).
- *Indicateur incomplet* (sans formule, source, fréquence, cible ou axe) ou générique (`ET-18`).
- *Calcul d'émissions, chiffre d'étude nationale ou analyse de coûts introduits* — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT | définition, actions par domaine (matériel, hébergement, logiciels, usages, achats), fabrication souvent prépondérante pour les terminaux | F14 § 3 | notion de cours |
| RGESN | écoconception, juste besoin, contenus allégés | `rgesn_2024` ; F14 § 2 | en vigueur (version 2, 17/05/2024) |
| Durée de vie, mutualisation, achats responsables | achats évités par l'allongement de la durée de vie ; virtualisation ; critères d'achat | F14 § 4 et § 5 | notion de cours |
