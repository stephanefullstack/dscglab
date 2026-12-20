# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 106 — Dossier 1 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 2, chaîne de valeur et SI ; § 5, maturité numérique), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 3, COBIT 2019 ; § 5, CMMI), F03 architecture (§ 1, urbanisation ; § 2, cartographies ; § 3, interopérabilité), F04 contrats (§ 3, niveaux de service ; § 4, clauses ; § 6, risques de la relation), F06 connaissances (§ 1, tacite et explicite ; § 2.1, architecture fonctionnelle ; § 3, GED ; § 6, pièges), F13 intelligence artificielle (§ 1, typologie ; § 3, risques ; § 5, AI Act), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 La chaîne de valeur d'Autocars ESTRALVE et le rôle du système d'information | `1.1.b` Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) | 1,5 |
| 1.2 L'impact de deux technologies sur le modèle économique | `1.1.d` Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques | 2 |
| 1.3 L'évaluation de la maturité numérique | `1.2.d` Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) | 2,5 |
| 1.4 Le processus du transport scolaire et le rôle de l'architecture du système d'information | `1.3.f` Analyse des processus métiers et rôle des architectures SI dans leur rationalisation | 1,5 |
| 1.5 L'assistant d'intelligence artificielle générative pour les familles | `1.3.d` Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … | 1 |
| 1.6 Les risques et la négociation du contrat du futur SAE | `1.4.d` Méthodologie de négociation contractuelle et analyse des risques | 2,5 |
| 1.7 Les outils de gestion des connaissances du poste de commandement | `1.6.d` Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums | 2 |
| **Dossier 1 – Situer le système d'information dans la stratégie et conduire son évolution** |  | **13** |

Répartition indicative : connaissances (chaîne de valeur, modèle économique, maturité numérique et référentiels, processus et urbanisation, IA générative, négociation, gestion des connaissances) environ 3 points (items 1.1 a-1, 1.2 a-1, 1.3 a-1, 1.4 a-1, 1.5 a-1, 1.6 a-1 et 1.7 a-1, pour la part de définition qu'ils contiennent) ; analyse des annexes et recommandations environ 10 points, soit 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

Aucun droit des sociétés, aucun droit des contrats publics, aucune réglementation des transports ni aucun droit du travail n'est attendu : le statut de la société, les conventions avec la région, la tacite reconduction du contrat et l'organisation du poste de commandement sont des faits donnés par l'énoncé, qui ne s'analysent pas juridiquement. Aucun indicateur n'est demandé ; aucun chiffre n'est à calculer.

---

### 1.1 – La chaîne de valeur d'Autocars ESTRALVE et le rôle du système d'information (1,5 point)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.b` « Principes d'alignement stratégique SI/métier (modèle SAM, chaîne de valeur, etc.) ». Limite : « Ne pas confondre alignement stratégique et simple adéquation technique. »

**Annexes mobilisées** : annexes 1.2 (activités, parts du chiffre d'affaires, services), 1.1 (système d'information, « ESTRALVE 2032 ») et 1.7 (chaîne de valeur).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de valeur présentée (activités principales et de soutien, valeur et marge, rôle du SI : automatiser, informer, transformer) et appliquée à ESTRALVE : quatre activités principales et quatre activités de soutien tirées de l'annexe 1.2 | 0,5 |
| a-2 | Rôle actuel du SI dans trois activités, avec les applications concernées, l'effet produit et sa limite tirée des annexes (1 pt pour trois activités, 0,5 pour deux) | 1 |

**Réponse attendue**

La **chaîne de valeur** (M. E. Porter, 1985) décompose l'activité d'une organisation en **activités principales**, qui créent directement la valeur perçue par le client, et en **activités de soutien**, qui rendent les premières possibles ; la marge est l'écart entre la valeur créée et le coût de l'ensemble. Le système d'information traverse tous les maillons : il peut y **automatiser** (productivité), **informer** (pilotage) ou **transformer** (service nouveau, modèle nouveau) (annexe 1.7 ; F01 § 2). C'est une grille d'analyse de l'alignement : elle montre où le SI sert la stratégie, et où il manque.

Appliquée à Autocars ESTRALVE (0,5 pt) :

| Activités principales | Activités de soutien |
|---|---|
| **Préparation de l'offre et des services** : horaires, circuits, services de conducteurs, devis du tourisme | **Achats** de véhicules et d'énergie |
| **Conduite et exploitation** : conduite, vente à bord, régulation depuis le poste de commandement, incidents | **Ressources humaines et formation des conducteurs** : recrutement, formation, paie et temps |
| **Information et vente** : standard, site de réservation, écrans d'information aux arrêts | **Système d'information** : DSI et ESN |
| **Maintenance des autocars** : ateliers des dépôts (activité principale ici, car la disponibilité des autocars conditionne directement le service rendu) | **Finance** : comptabilité, facturation à la région et aux clients |

Le client est double : la région, qui achète 75 % du chiffre d'affaires (transport scolaire 45 %, lignes régulières 30 %), et les voyageurs et les groupes, qui paient directement le tourisme (20 %) et, indirectement par les communautés de communes, le transport à la demande (5 %).

Rôle du SI dans trois activités (1 pt) :

| Activité | Applications | Rôle aujourd'hui | Limite constatée |
|---|---|---|---|
| **Préparation de l'offre et des services** | logiciel d'exploitation en SaaS | **automatise** la construction des horaires et des services selon des règles communes aux cinq dépôts | ses données ne sont pas reprises par la paie ni par la facturation (ressaisies : annexe 1.3) ; les circuits scolaires sont affectés dans un tableur (annexe 1.4) |
| **Conduite et exploitation** | SAE, console du poste de commandement, valideurs de la région | **informe** : géolocalisation des autocars, régulation, messages aux conducteurs | feuilles de route papier, consignes en classeurs (annexe 1.6), données des valideurs reçues en fin de mois seulement |
| **Information et vente** | site de réservation, écrans alimentés par le SAE, standard | **informe** les voyageurs aux principaux arrêts | aucun paiement en ligne, transport à la demande réservé par téléphone, familles qui appellent le standard : le SI ne **transforme** pas encore la relation, alors que c'est l'objectif 1 d'« ESTRALVE 2032 » |

On peut aussi retenir la maintenance (logiciel de l'atelier, qui automatise le suivi des interventions mais tient sa propre liste des autocars) ou la finance (PGI, avec une facturation à la région préparée dans un tableur). Conclusion : le SI automatise et informe les activités tournées vers la région ; il transforme peu les activités où se joue la croissance voulue par le plan (transport à la demande, tourisme en ligne).

**Réponses tolérées**
- Information et vente rattachée à la commercialisation, maintenance rangée parmi les activités de soutien (infrastructure), si le choix est justifié.
- Présentation par le modèle SAM en complément, si la chaîne de valeur reste la grille principale (non exigé : le SAM n'est pas demandé).
- Autre choix des trois activités, si le rôle du SI et sa limite s'appuient sur les annexes.

**Erreurs fréquentes**
- *Chaîne de valeur récitée sans application au cas, ou liste d'applications sans effet* (`JUR-T01` contextualiser ; ET-39).
- *Analyse stratégique générale du transport de voyageurs, forces concurrentielles, position concurrentielle* (`JUR-T07` répondre à la seule question posée) — non demandées (UE 3).
- *Alignement réduit à l'inventaire des logiciels* (ET-06 ; `JUR-G02`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur (Porter, 1985) | activités principales et de soutien | `porter_chaine_valeur_1985` / F01 § 2 | modèle théorique publié |
| Effets du SI sur la chaîne de valeur | automatiser, informer, transformer | F01 § 2 | notion de cours |

---

### 1.2 – L'impact de deux technologies sur le modèle économique (2 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.d` « Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques ». Limite : « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (activités, parts du chiffre d'affaires, note du responsable commercial, questions de la gérante), 1.1 (« ESTRALVE 2032 ») et 1.7 (modèle économique, chaîne de valeur).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Modèle économique défini et caractérisé (deux sources de revenus : la région et les communautés de communes, qui portent le risque commercial, et les clients du tourisme) ; réservation par application : effets sur les activités, les revenus et la relation avec les voyageurs et la région | 0,5 |
| a-2 | Réservation par application : une opportunité et une limite justifiées | 0,5 |
| a-3 | Paiement sans contact : effets sur les activités, les revenus et la relation avec les voyageurs et la région | 0,5 |
| a-4 | Paiement sans contact : une opportunité et une limite justifiées | 0,5 |

**Réponse attendue**

Le **modèle économique** décrit la manière dont une organisation crée de la valeur pour ses clients et en retire des revenus : activités, offre, sources de revenus, relation avec le client, partenaires (annexe 1.7). Celui d'Autocars ESTRALVE repose à 80 % sur des **acheteurs publics** : la région, pour le transport scolaire et les lignes régulières (75 %), rémunère les kilomètres et garde les recettes des titres ; les communautés de communes paient le transport à la demande à l'heure (5 %). Le **risque commercial** (remplir les autocars) est donc porté par la région et par les communautés de communes ; l'entreprise ne le porte que sur le tourisme (20 %). Elle a peu de relation directe avec les voyageurs, sauf au standard et sur le site du tourisme. Les deux technologies peuvent faire évoluer ce modèle : le SI y **transforme** l'offre, et pas seulement l'activité (F01 § 2).

| | Réservation du transport à la demande par application | Paiement par carte bancaire sans contact à bord |
|---|---|---|
| **Activités** (a-1, a-3) | la réservation passe du standard (la veille avant 17 h) à l'application (une heure avant) ; l'algorithme regroupe les demandes et calcule les tournées en temps réel : le métier de régulation du transport à la demande change, le standard est soulagé | la vente de tickets par le conducteur disparaît en partie : plus d'espèces, plus de caisse à compter (environ 30 minutes par conducteur et par jour), montées plus rapides, donc meilleure ponctualité (objectif 2) |
| **Revenus** (a-1, a-3) | moins de demandes refusées (une sur cinq aujourd'hui) : plus de voyages, mais le revenu reste payé à l'heure par les communautés de communes ; un revenu nouveau est possible si ESTRALVE vend le service à d'autres collectivités (hypothèse à poser explicitement) ; l'application est facturée par l'éditeur à chaque voyage : un coût variable | aucun revenu nouveau sur les lignes régulières, dont les recettes reviennent à la région ; un revenu direct supposerait une offre où ESTRALVE encaisse elle-même le prix (hypothèse à poser explicitement) ; des frais sont dus sur chaque paiement |
| **Relation avec les voyageurs** (a-1, a-3) | l'application, au nom d'ESTRALVE, crée une relation directe et des données de déplacement (protégées, en principe, par le RGPD) ; si la plateforme de mobilité gère les réservations, c'est elle qui détient cette relation et ESTRALVE n'est plus qu'un sous-traitant des tournées | voyage plus simple pour le voyageur occasionnel ; paiement anonyme : peu de connaissance du voyageur |
| **Relation avec la région** (a-1, a-3) | les communautés de communes, et peut-être la région, voudront maîtriser les données et l'application ; ESTRALVE peut devenir leur opérateur de mobilité, ou être remplacé par la plateforme | la billettique et les recettes appartiennent à la région, qui étudie le paiement sans contact pour tout son réseau en 2029 : l'entreprise ne peut pas décider seule sur les lignes régulières |
| **Opportunité** (a-2, a-4) | atteindre l'objectif 1 d'« ESTRALVE 2032 » : un service à la demande plus réactif, une relation directe avec les voyageurs, un savoir-faire à proposer à d'autres collectivités | se placer comme transporteur pilote du paiement sans contact pour la région, gagner en ponctualité, en temps de conducteur (30 minutes par jour de comptage de caisse) et en sécurité des conducteurs (moins d'espèces à bord) |
| **Limite** (a-2, a-4) | dépendance envers l'éditeur de l'application et coût par voyage ; risque que la plateforme concurrente prenne la relation avec les voyageurs et réduise ESTRALVE au rôle d'exécutant ; les voyageurs âgés ou peu équipés doivent garder le téléphone | investissement sans revenu propre sur 75 % du chiffre d'affaires ; équipement qui risque de ne pas être compatible avec le choix que fera la région en 2029 |

Réponse aux questions de la gérante : la première technologie touche directement le modèle économique (qui détient la relation avec le voyageur et les données) et doit être conduite avec les communautés de communes ; la seconde améliore surtout l'exploitation et ne se décide qu'avec la région.

**Réponses tolérées**
- Lecture des effets par la chaîne de valeur (automatiser, informer, transformer), si les activités, les revenus et les deux relations sont traités.
- Autre opportunité ou limite (données de déplacement utiles pour adapter l'offre ; perte d'un contact humain avec le conducteur), si elle découle de l'annexe 1.2.
- Hypothèse explicite sur le partage futur des recettes avec la région, si elle est présentée comme une hypothèse.

**Erreurs fréquentes**
- *Opportunités sans limites, ou l'inverse* (ET-19).
- *Revenus du sans contact attribués à l'entreprise sur les lignes régulières*, alors que les recettes reviennent à la région (`JUR-T08` exploiter toutes les annexes).
- *Algorithme de regroupement des demandes présenté comme de l'IA générative* (ET-09).
- *Analyse juridique des conventions avec la région, chiffrage des revenus ou analyse concurrentielle* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle économique et effets des technologies | activités, revenus, relation client ; transformer | F01 § 0 et § 2 | notion de cours |
| RGPD | données de déplacement des voyageurs, en principe | `rgpd` | en vigueur [V] |

---

### 1.3 – L'évaluation de la maturité numérique (2,5 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.d` « Méthodologies d'évaluation de la maturité numérique (CMMI, COBIT, etc.) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (constats, grille, propositions de l'ESN, position de la gérante), 1.1 (« ESTRALVE 2032 », SI) et 1.7 (maturité numérique, CMMI, COBIT 2019).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Maturité numérique définie ; référentiel retenu entre CMMI et COBIT 2019, présenté comme un référentiel (non une norme) et justifié par le cas | 0,5 |
| a-2 | Démarche : acteurs, preuves recherchées, restitution adaptée à la demande de la gérante | 0,5 |
| b-1 | Deux domaines situés sur la grille, chacun justifié par les constats de l'annexe 1.3 (0,5 par domaine) | 1 |
| b-2 | Deux priorités pour « ESTRALVE 2032 », reliées aux niveaux constatés et aux objectifs du plan | 0,5 |

**Réponse attendue**

*La démarche d'évaluation*

Évaluer la **maturité numérique**, c'est situer l'organisation, domaine par domaine, sur une échelle de niveaux **différenciés**, à partir de **preuves**, pour fixer une cible et des priorités ; ce n'est ni un audit de conformité ni une certification (annexe 1.7 ; F01 § 5). CMMI et COBIT 2019 sont des **référentiels**, publiés par des organismes professionnels (CMMI Institute et ISACA), et non des normes (F02 § 1).

**Le référentiel retenu** (0,5 pt) : **COBIT 2019**, référentiel de gouvernance et de management du SI de l'ISACA, qui évalue la **capacité des processus** de 0 à 5. Il convient mieux à ESTRALVE parce qu'il porte sur la gouvernance et le management de l'ensemble du SI, ce qui correspond à la question de la gérante : alignement sur la stratégie, relations avec les fournisseurs (éditeurs en service, ESN), services rendus, données, sécurité. CMMI évalue la maturité des processus d'une organisation par domaines (développement, services, fournisseurs, données…) ; il est moins centré sur la gouvernance du SI et sur son alignement sur le plan. Son échelle à cinq niveaux, celle de la grille fournie, reste utile pour communiquer. On retient donc COBIT 2019 comme cadre et la grille de l'annexe comme échelle de restitution, en se limitant aux processus utiles au plan, sans viser l'exhaustivité.

**La démarche** (0,5 pt) :
- **Acteurs** : la gérante, commanditaire, qui valide le périmètre et reçoit les résultats ; vous-même, qui pilotez l'évaluation avec deux personnes de la DSI ; un référent par domaine (M. ORBEZAC pour l'exploitation, la directrice administrative et financière pour les fonctions support, le responsable commercial pour la relation avec les voyageurs, un chef de dépôt, un régulateur) ; l'ESN, qui apporte la méthode et un regard extérieur sans juger seule.
- **Preuves recherchées** : documents (procédures écrites, contrats, comptes rendus), observation des pratiques dans deux dépôts et au poste de commandement, entretiens, et faits vérifiables : existence d'interfaces ou de ressaisies, test de restauration d'une sauvegarde, indicateurs réellement suivis. Un niveau n'est accordé que s'il est prouvé.
- **Restitution** : un radar à cinq branches (une par domaine) avec le niveau actuel et le niveau visé pour 2032, une page de constats par domaine et trois priorités au plus, présentés au comité de direction, comme le demande la gérante (« ni certificat ni rapport de cent pages ») ; une nouvelle évaluation chaque année pour mesurer le progrès.

*Le positionnement de deux domaines* (0,5 pt par domaine ; tout domaine justifié est accepté)

| Domaine | Niveau | Justification par les constats |
|---|---|---|
| Exploitation | **2, reproductible** | la planification suit les mêmes règles dans les cinq dépôts (au-delà du niveau 1) ; mais 5 500 feuilles de route papier par mois, des heures ressaisies dans la paie et aucune ponctualité suivie : outils non reliés, aucun indicateur (pas le niveau 3) |
| Relation avec les voyageurs et les familles | **1, initial** | réservation du transport à la demande par téléphone seulement, devis et virements pour le tourisme, familles qui appellent le standard pour un retard : rien n'est outillé de bout en bout et aucune information n'est donnée en temps réel (niveau 2 accepté à égalité, voir réponses tolérées) |
| Fonctions support | **2, reproductible** | logiciels en place et procédures de paie écrites, mais listes des conducteurs et des autocars en triple et facturation ressaisie depuis un tableur |
| Données | **1, initial** | aucun indicateur partagé, tableurs qui ne concordent pas, données de validation peu exploitées |
| Sécurité | **1, initial** | sauvegardes jamais testées, aucune politique écrite, personne de désigné |

*Deux priorités pour « ESTRALVE 2032 »* (0,5 pt)
1. **Faire passer la relation avec les voyageurs et les familles du niveau 1 au niveau 3** (objectif 1 et objectif 2 : information des voyageurs) : paiement en ligne du tourisme, réservation du transport à la demande en ligne, information en temps réel sur téléphone à partir du SAE. C'est là que le plan attend la croissance et que l'écart est le plus grand.
2. **Faire passer l'exploitation et les fonctions support au niveau 3** (objectifs 2 et 3) : relier le logiciel d'exploitation à la paie et au PGI, une seule liste des conducteurs et des autocars, feuilles de route numériques, processus décrits. Ces fondations conditionnent tout progrès vers le niveau 4, qui suppose des indicateurs partagés.

**Réponses tolérées**
- **CMMI retenu**, s'il est justifié par le cas (échelle identique à celle de la grille, domaines des services et des fournisseurs, simplicité de la restitution pour une PME familiale) et si le candidat montre ce qu'il couvre moins bien que COBIT 2019 (gouvernance du SI, alignement).
- Positionnement différent d'un niveau (relation avec les voyageurs au niveau 2, en raison du site de réservation), s'il est justifié par les constats.
- Priorité sur la sécurité (sauvegardes testées, responsable désigné) ou sur les données (indicateurs partagés), si elle est reliée à l'objectif 3 et aux constats.
- Référence au modèle de maturité MAGNum 2026 (Cigref, IFACI, ISACA France), en principe, si le choix demandé entre les deux référentiels évoqués est fait.

**Erreurs fréquentes**
- *CMMI ou COBIT 2019 présentés comme des normes ou comme des certifications de l'entreprise* (ET-01 ; `JUR-S06`) ; *démarche de certification proposée* — non demandée.
- *Niveaux attribués sans preuve tirée des constats, ou grille récitée* (`JUR-T03` ; `JUR-T08`).
- *Récitation des domaines et des objectifs de COBIT 2019* (`JUR-T07`) — non demandée.
- *COBIT 2019 confondu avec un référentiel de sécurité* (ET-11 ; `JUR-G04`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| COBIT 2019 (ISACA) | référentiel de gouvernance et de management ; capacité des processus de 0 à 5 | `cobit_2019` / F02 § 3 | en vigueur [V] |
| CMMI (CMMI Institute, ISACA) | cinq niveaux de maturité | `cmmi_v3` / F01 § 5 ; F02 § 5 | en vigueur [S] |
| Maturité numérique | niveaux différenciés, preuves, cible | F01 § 5 | notion de cours |

---

### 1.4 – Le processus du transport scolaire et le rôle de l'architecture du système d'information (1,5 point)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.f` « Analyse des processus métiers et rôle des architectures SI dans leur rationalisation ». Limite : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. »

**Annexes mobilisées** : annexes 1.4 (étapes du processus, rentrée 2027, témoignage), 1.1 (SI, valideurs de la région, « ESTRALVE 2032 ») et 1.7 (processus et urbanisation).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Processus défini et appliqué ; trois dysfonctionnements analysés (étapes, causes, conséquences appuyées sur les constats de la rentrée 2027) (1 pt pour trois, 0,5 pour deux) | 1 |
| b-1 | Rôle de l'architecture : référentiel commun des élèves et des circuits, échanges automatisés avec la région, outil de contrôle à bord, information des familles depuis le SAE ; conditions | 0,5 |

**Réponse attendue**

Un **processus métier** est un enchaînement d'activités, déclenché par un événement, qui fait intervenir plusieurs acteurs et applications et produit un résultat pour un client (annexe 1.7 ; F03 § 2). Ici, l'événement est l'inscription d'un élève par sa famille ; le résultat attendu est que chaque élève inscrit monte, en sécurité, dans le bon autocar, et que sa famille soit informée. Le processus traverse la région, le service du transport scolaire, les conducteurs et le standard. **Rationaliser**, c'est en supprimer les ressaisies, les ruptures et les attentes ; l'architecture du SI y contribue en organisant les applications et leurs échanges.

Trois dysfonctionnements (1 pt) :
1. **Des données échangées par fichiers et courriels, sans référentiel commun** (étapes 2 à 4). Le fichier de la région arrive mi-juillet avec environ 400 doublons sur 9 600 lignes, puis 700 inscriptions tardives arrivent par courriels successifs ; les affectations repartent vers la région par courriel. Conséquences : affectations terminées le 22 septembre, trois semaines après la rentrée ; environ 1 500 cartes non reçues à la rentrée ; une charge de recopie qui occupe le service en septembre.
2. **Une affectation dans un tableur de 160 onglets** (étape 3), sans contrôle des doublons ni de la capacité des autocars, dépendante de deux personnes. Conséquences : erreurs et retards, « personne ne sait exactement qui est dans quel car ».
3. **Un contrôle à bord sur liste papier, déconnecté des valideurs** (étapes 5 et 6). Les listes imprimées fin août sont corrigées à la main ; environ 300 élèves par jour sont montés sans figurer sur la liste pendant la première semaine ; les valideurs lisent les cartes, mais leurs données arrivent en fin de mois. Conséquence : en cas d'incident, l'entreprise ne sait pas qui est à bord ; c'est la sécurité des élèves (objectif 2) qui est en jeu.

On peut aussi retenir l'information des familles (étape 7) : 4 000 appels en septembre, dont 60 % sur la position du car, alors que le SAE la connaît.

*Le rôle de l'architecture du SI* (0,5 pt)
- **Un référentiel commun des élèves, des arrêts et des circuits**, dont chaque donnée a un propriétaire (les inscriptions, la région ; les circuits et les affectations, ESTRALVE) : l'affectation se fait dans un module relié au logiciel d'exploitation, qui connaît les circuits, les arrêts et la capacité des autocars ; les doublons sont détectés à l'entrée.
- **Des échanges automatisés avec la région** : les inscriptions arrivent au fil de l'eau par une interface, et non par un fichier annuel ; les affectations repartent de la même façon pour l'édition des cartes. Aucun détail technique des échanges n'est attendu.
- **Un outil de contrôle à bord** : la liste du circuit, à jour chaque matin, est consultée sur le pupitre ou sur un terminal du conducteur ; les données des valideurs sont reçues chaque jour et rapprochées des affectations, ce qui signale les élèves non inscrits.
- **L'information des familles** depuis le SAE (position et retard du car), qui soulage le standard (question 1.5).

Conditions : l'architecture ne rationalise rien seule ; il faut d'abord convenir avec la région du partage des données et du calendrier, protéger les données des élèves mineurs et de leurs familles (RGPD, en principe : seules les données nécessaires), et former le service et les conducteurs. C'est une démarche au service de l'objectif 2 du plan, non un simple choix technique.

**Réponses tolérées**
- Processus présenté sous forme de tableau ou de liste ordonnée des étapes, avec les acteurs et les outils.
- Autre découpage des dysfonctionnements (dépendance envers deux personnes ; information des familles), s'il s'appuie sur l'annexe 1.4.
- Outil de contrôle sur le téléphone professionnel du conducteur ou sur une future tablette, présenté comme une hypothèse.

**Erreurs fréquentes**
- *Architecture réduite à des serveurs ou à un logiciel à acheter* (ET-20 ; `JUR-G07`).
- *Étapes recopiées sans analyse ni conséquences* (`JUR-T03` ; `JUR-T08`).
- *Contrôle interne ou audit du SI du transport scolaire, règles de transport des enfants, droit des contrats publics avec la région* (`JUR-T07`) — non demandés.
- *Interopérabilité réduite à sa dimension technique, sans référentiel commun ni responsabilités* (ET-36).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Processus métier | événement, activités, acteurs, applications, ruptures | F03 § 2 | notion de cours |
| Urbanisation | référentiel unique, propriétaire de la donnée, saisie unique | F03 § 1 ; ET-20 | notion de cours |
| Interopérabilité | interfaces, échanges maîtrisés avec un partenaire | F03 § 3 ; ET-36 | notion de cours |
| RGPD | données des élèves mineurs et de leurs familles, en principe | `rgpd` | en vigueur [V] |

---

### 1.5 – L'assistant d'intelligence artificielle générative pour les familles (1 point)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.d` « Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … ». Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.4 (projet de DIALVÈNE, appels des familles), 1.2 (algorithme du transport à la demande) et 1.7 (IA générative, AI Act, RGPD).

**Barème indicatif (1 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Fonctionnement : IA générative distinguée de l'apprentissage automatique ; données d'apprentissage générales et données du cas consultées au moment de la question ; réponse produite comme une suite probable ; risque de réponse erronée illustré par l'essai (92 %) | 0,5 |
| a-2 | Deux usages pertinents pour ESTRALVE et une condition de mise en œuvre justifiée | 0,5 |

**Réponse attendue**

*Le fonctionnement* (0,5 pt). L'assistant de DIALVÈNE relève de l'**IA générative** : un grand modèle de langage **produit** un texte nouveau en réponse à une question rédigée librement. Il se distingue de l'**apprentissage automatique** « classique », qui prédit ou classe à partir de données, et de l'algorithme du transport à la demande, qui calcule des tournées (annexe 1.7 ; F13 § 1).
- **Données d'apprentissage** : le modèle a été entraîné par son fournisseur sur de très grands volumes de textes généraux ; il ne connaît rien d'ESTRALVE.
- **Données du cas** : au moment de chaque question, DIALVÈNE lui fournit les horaires et les circuits du logiciel d'exploitation et la position des autocars transmise par le SAE ; la qualité de la réponse dépend de ces données.
- **Production de la réponse** : le modèle rédige la suite de mots la plus probable compte tenu de la question et des données fournies ; la réponse est plausible, mais **jamais garantie exacte**.
- **Risque de réponse erronée** : 92 % de réponses exactes lors de l'essai signifient qu'environ une réponse sur douze ou treize est fausse ; un horaire de passage inventé peut faire attendre un enfant à un arrêt ou lui faire manquer son car, ce qui touche la sécurité des élèves.

*Deux usages et une condition* (0,5 pt)
- **Usage 1 : répondre à « où est le car ? »** à partir de la position réelle des autocars : 60 % des 4 000 appels de septembre 2027 portaient sur cette question ; le standard est soulagé, les familles informées le soir et le matin.
- **Usage 2 : informer les familles d'une perturbation** (retard, déviation, car remplacé) et répondre aux questions fréquentes (horaires, arrêt affecté, carte non reçue, avec renvoi vers la région quand elle est compétente).
- **Condition** (une suffit) : limiter l'assistant aux seules données vérifiées des horaires, des circuits et du SAE, avec un renvoi vers un agent du standard dès que la question sort de ce cadre ou touche un élève en difficulté ; informer les familles qu'elles échangent avec un système d'IA, obligation du règlement sur l'IA depuis le 2 août 2026 ; ne traiter que les données nécessaires des élèves mineurs et de leurs familles (RGPD, en principe) ; tester l'assistant sur la rentrée scolaire, contrôler un échantillon de réponses et former le standard (maîtrise de l'IA).

**Réponses tolérées**
- Mention de l'hallucination pour la réponse fausse mais plausible.
- Autre usage (réponses en dehors des heures du standard, en plusieurs langues), s'il découle de l'annexe 1.4.
- Autre condition (contrat avec l'éditeur sur les données, journalisation des échanges), si elle est justifiée.

**Erreurs fréquentes**
- *IA générative confondue avec l'apprentissage automatique ou avec l'algorithme du transport à la demande* (ET-09).
- *Assistant présenté comme fiable « à 92 % » sans en tirer le risque, ou comme infaillible* (ET-19 ; F13 § 7).
- *Analyse juridique de l'AI Act ou du RGPD (classement du système, base légale, qualification des parties)* (`JUR-T07`) — non demandée.
- *Fonctionnement mathématique du modèle développé* (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| IA générative et apprentissage automatique | typologie, hallucination | F13 § 1 et § 3 ; ET-09 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act) | information des personnes depuis le 02/08/2026 ; maîtrise de l'IA, en principe | `ai_act` / F13 § 5 | en vigueur, application échelonnée [V] |
| RGPD | données des élèves mineurs et des familles, minimisation, en principe | `rgpd` | en vigueur [V] |

---

### 1.6 – Les risques et la négociation du contrat du futur SAE (2,5 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.d` « Méthodologie de négociation contractuelle et analyse des risques ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (extraits du projet de contrat, note de la directrice administrative et financière), 1.1 (SAE, conventions jusqu'en 2031) et 1.7 (contrats informatiques et négociation).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Premier risque identifié à partir de l'annexe 1.5, gravité évaluée et justifiée, position de négociation (exigence et concession possible) ; principe de la négociation (objectifs, concessions, points de rupture) | 0,5 |
| a-2 | Deuxième risque, gravité, exigence et concession | 0,5 |
| a-3 | Troisième risque, gravité, exigence et concession | 0,5 |
| a-4 | Quatrième risque, gravité, exigence et concession | 0,5 |
| b-1 | Solution de repli : prolongation du SAE actuel jusqu'au 30 juin 2029 et ses limites, calendrier de la négociation, refus de signer sans les points de rupture | 0,5 |

**Réponse attendue**

Négocier un contrat, c'est rechercher un accord en préparant sa position : ce que l'on exige (objectif), ce que l'on peut céder (concession), ce que l'on refuse en tout état de cause (point de rupture) et ce que l'on fera en cas d'échec (solution de repli) ; l'analyse des risques du projet de contrat fixe ces positions (annexe 1.7, notion de cours ; clauses et risques : F04 § 4 et § 6). La **gravité** s'apprécie ici par l'effet du risque sur l'exploitation, la sécurité des élèves et la liberté de l'entreprise. Le rapport de forces n'est pas défavorable : l'éditeur veut signer avant le 30 juin, et ESTRALVE dispose d'une solution de repli.

Quatre risques parmi les cinq suivants (0,5 pt chacun) :

| Risque | Ce que dit le projet | Gravité | Exigence | Concession possible |
|---|---|---|---|---|
| **1. Dépendance par la durée** | sept ans jusqu'au 31 décembre 2035, puis tacite reconduction par trois ans ; les conventions avec la région courent jusqu'en 2031 | **critique** : si l'entreprise n'exploite plus les lignes et circuits après 2031, elle paiera un SAE surdimensionné, voire inutile, pendant quatre ans | durée alignée sur 2031, ou faculté de résiliation sans frais si les conventions ne sont pas renouvelées ; reconduction expresse | durée de sept ans acceptée si la sortie anticipée en 2031 est garantie et si le nombre d'autocars peut baisser |
| **2. Perte de maîtrise des données et des équipements (réversibilité)** | données de géolocalisation et historiques hébergés par l'éditeur, restitués « sur devis », format non précisé ; boîtiers propriété de l'éditeur, retirés en fin de contrat | **critique** : en fin de contrat, l'entreprise perd l'historique des parcours et doit rééquiper 220 autocars ; elle doit continuer à protéger les données personnelles des conducteurs géolocalisés avec leur autocar (RGPD, en principe) | restitution complète des données, sans frais, dans un format exploitable et documenté, à tout moment et en fin de contrat ; assistance au changement de prestataire ; protection des données personnelles prévue au contrat : point de rupture | location des boîtiers acceptée, avec un prix de rachat fixé d'avance ou une période de transition où ils restent en place |
| **3. Service non garanti et responsabilité limitée** | disponibilité « au mieux », assistance de 8 h à 18 h en semaine, alors que les autocars roulent sept jours sur sept de 5 h 30 à 21 h 30 ; aucune pénalité ; responsabilité plafonnée à environ 22 k€ | **élevée** : une panne prive le poste de commandement de la vue des autocars et éteint l'information des voyageurs (objectif 2 : sécurité des élèves) | disponibilité mesurée (par exemple 99,5 % par mois sur les heures de service), assistance pendant toutes les heures de circulation pour les pannes bloquantes, délais de rétablissement et pénalités appliquées automatiquement | pénalités plafonnées ; assistance étendue réservée aux pannes bloquantes ; plafond de responsabilité relevé à une année de redevance plutôt que supprimé |
| **4. Dérive du prix** | prix révisable chaque année selon la grille de l'éditeur, sans plafond | **élevée** : le coût peut croître sans limite pendant sept ans, sans possibilité de sortie | révision annuelle selon un indice connu, plafonnée (par exemple 3 % par an) | renoncer à la remise de 10 % de la première année en échange du plafonnement |
| **5. Évolutions exigées par la région non garanties** | évolutions demandées par la région réalisées sur devis, sans délai ; nouveau format d'échange annoncé pour 2029 | **élevée** : sans mise à jour à temps, l'entreprise ne respecte plus les exigences de la région pour l'information des voyageurs | engagement de l'éditeur à suivre les exigences de la région dans un délai fixé, incluses dans la redevance | prise en charge partagée du coût de la première adaptation de 2029 |

**La solution de repli** (0,5 pt) : si l'éditeur refuse les points de rupture (sortie en 2031, réversibilité des données), ne pas signer. Le repli existe : l'éditeur actuel prolonge la maintenance du SAE jusqu'au 30 juin 2029, avec un supplément de 30 % ; ce surcoût, limité à six mois, est préférable à sept ans de dépendance. Il donne le temps de reprendre la négociation ou de faire un autre choix, sans procédure à organiser ici. Le calendrier est donc : négociation d'avril à juin 2028, avec la gérante comme décisionnaire et Mme CORDELAIS pour le prix ; décision au comité de direction avant le 30 juin ; à défaut d'accord, notification à l'éditeur actuel de la prolongation. La remise de 10 % ne doit pas dicter la signature (position de M. VIRANDEAU) : elle ne porte que sur la première année.

**Réponses tolérées**
- Gravité exprimée par une échelle (critique, élevée, modérée) ou par la combinaison de la probabilité et de l'impact, si elle est justifiée par le cas.
- Niveaux de service et pénalités sans chiffre précis, si l'exigence est mesurable.
- Autre solution de repli (contrat plus court, de trois ans, à un prix mensuel supérieur), si elle préserve la sortie en 2031 et la réversibilité.
- Vocabulaire de la négociation raisonnée (meilleure solution de rechange) sans auteur, s'il est appliqué au cas.

**Erreurs fréquentes**
- *Analyse juridique de la tacite reconduction, de la propriété des boîtiers ou de la clause de responsabilité* (`JUR-T07`) — exclue du programme.
- *Organiser une consultation ou une procédure de choix d'un autre éditeur, ou changer de type de contrat* (`JUR-T07`) — non demandé.
- *Hébergement et souveraineté des données du SAE développés* (`JUR-T07`) — non demandés : seule la restitution des données est un risque du contrat.
- *Exigences sans concession ni point de rupture, ou risques sans gravité* (`JUR-T08` ; F04 § 3 pour des niveaux de service sans mesure ni pénalité).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Niveaux de service et pénalités | engagements mesurables, pénalités appliquées | F04 § 3 | notion de cours |
| Clauses à négocier | durée, prix, responsabilité, réversibilité | F04 § 4 | notion de cours |
| Risques de la relation | dépendance, dérive de coûts, parades | F04 § 6 | notion de cours |
| RGPD | données des conducteurs géolocalisés, en principe | `rgpd` | en vigueur [V] |

---

### 1.7 – Les outils de gestion des connaissances du poste de commandement (2 points)

**Référence au programme**
- §1.6 – Mettre en œuvre et piloter la gestion des connaissances au sein du système d'information : `1.6.d` « Intégration des outils de KM dans l'environnement SI : GED, intranet, wiki, forums ». Limites : « La gestion des connaissances dépasse la seule numérisation de l'information. » « Le lien avec la gestion des compétences (RH) est complémentaire mais distinct. »

**Annexes mobilisées** : annexes 1.6 (note du chef du poste de commandement, témoignages), 1.1 (SAE, messagerie et bureautique en nuage) et 1.7 (gestion des connaissances).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des connaissances distinguée d'un outil documentaire (tacite et explicite ; outils, processus, culture) et appliquée aux consignes dispersées et au départ de M. TALUSSON | 0,5 |
| a-2 | Premier outil : base des consignes en GED, avec validation, version unique et validité, accessible depuis la console du SAE ; utilisateurs, point d'accès, liens | 0,5 |
| a-3 | Deuxième outil : wiki ou base de savoir-faire des régulateurs sur l'intranet ; utilisateurs, point d'accès, liens | 0,5 |
| a-4 | Troisième outil : fiches de ligne numériques pour les conducteurs, accessibles sans attendre les tablettes ; utilisateurs, point d'accès, liens | 0,5 |

**Réponse attendue**

La **gestion des connaissances** organise la création, le partage, la réutilisation et la mise à jour des connaissances **tacites** (le savoir-faire de M. TALUSSON sur les détours et les conducteurs, « écrit nulle part ») et **explicites** (consignes, fiches de ligne) ; elle combine des outils, des processus (validation, mise à jour, retrait) et une culture du partage (annexe 1.7 ; F06 § 1 et § 2.1). Un **outil documentaire** se contente de stocker : c'est le cas des classeurs, des courriels et du dossier partagé, où 400 consignes existent parfois en plusieurs versions, sans date de fin. Les outils doivent donc s'insérer dans le travail du poste de commandement (la console du SAE, ouverte en permanence) et des conducteurs (le téléphone professionnel aujourd'hui, la tablette peut-être demain), et capter avant juin 2029 ce que sait M. TALUSSON (0,5 pt).

Trois outils intégrés (0,5 pt chacun) :

| Outil | Utilisateurs | Point d'accès | Lien avec les autres applications |
|---|---|---|---|
| **1. Base des consignes** (GED avec circuit de validation) : une version unique de chaque consigne, classée par ligne, circuit et arrêt, avec un auteur, un valideur (le chef du poste de commandement), une date de début et de fin de validité | les quatre régulateurs (consultation, rédaction), le chef du poste de commandement (validation), les chefs de dépôt (consultation) | depuis la console du SAE : en sélectionnant un autocar ou une ligne, le régulateur voit les consignes en vigueur ; recherche par mot-clé | une consigne validée peut être envoyée en message court au pupitre des conducteurs concernés par le SAE ; elle alimente automatiquement les fiches de ligne (outil 3) ; les consignes expirées sont retirées d'office |
| **2. Wiki des régulateurs** : pages « que faire si… » (route coupée, panne, élève resté seul à un arrêt, intempéries) et retours d'expérience des déviations mal suivies | les régulateurs, qui contribuent et relisent ; M. TALUSSON et Mme PERCHERAY comme référents, avec des entretiens d'explicitation avant le départ de M. TALUSSON | sur l'intranet, avec un lien direct depuis la console du SAE ; recherche par lieu et par situation | relié à la base des consignes (une page renvoie aux consignes en vigueur, sans les recopier) et à la messagerie (signalement d'une page à mettre à jour) ; les meilleures pratiques deviennent des consignes validées : le savoir tacite devient explicite |
| **3. Fiches de ligne numériques** : 174 fiches (itinéraire, arrêts, points difficiles), produites à partir des circuits du logiciel d'exploitation et des consignes en vigueur | les conducteurs, dont les 40 nouveaux ou intérimaires de l'été ; les chefs de dépôt | sur le téléphone professionnel, consultées à la prise de service et à l'arrêt, jamais en conduite ; sur la tablette si elle est déployée ; une version imprimable à jour au dépôt en secours | itinéraires et arrêts repris du logiciel d'exploitation, sans ressaisie ; arrêts provisoires ajoutés dès la validation d'une consigne ; le conducteur reçoit un message du SAE quand sa fiche change |

Ces trois outils forment un ensemble : une consigne validée une seule fois est visible au poste de commandement, sur le wiki et dans la fiche du conducteur, au lieu d'exister en trois copies. Ils ne réussiront que si des règles de mise à jour sont tenues et si les régulateurs disposent de temps pour contribuer.

**Réponses tolérées**
- Forum ou fil de discussion des régulateurs à la place du wiki, si ses meilleures réponses alimentent la base des consignes.
- Courtes vidéos des points difficiles d'un circuit, rattachées aux fiches de ligne, comme complément.
- Assistant de recherche par IA générative sur la base des consignes, en principe, si ses réponses s'appuient sur les seules consignes validées et restent vérifiées par le régulateur.
- Fiches de ligne sur tablette comme point d'accès principal, à condition de prévoir une solution tant que les tablettes ne sont pas décidées.

**Erreurs fréquentes**
- *Gestion des connaissances réduite à la numérisation des classeurs dans un dossier partagé* (ET-21 ; limite du programme).
- *Outils sans utilisateurs, sans point d'accès ou sans lien avec le SAE et le logiciel d'exploitation* (`JUR-T08`).
- *Gestion des compétences, plan de formation ou remplacement de M. TALUSSON traités* (`JUR-T07`) — non demandés ; *produits du marché nommés*.
- *Fiches de ligne consultées en conduite* : contraire à la sécurité, sans qu'aucune règle de sécurité routière soit à citer.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Connaissances tacites et explicites | distinction appliquée aux régulateurs | F06 § 1 | notion de cours |
| Outils de gestion des connaissances | GED, wiki, intranet, intégration au travail | F06 § 2.1 et § 3 ; ET-21 | notion de cours |
