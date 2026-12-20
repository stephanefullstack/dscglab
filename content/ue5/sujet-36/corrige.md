# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 36

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Situer le système d'information dans la stratégie et conduire son évolution | 13 | 1.1 à 1.7 | `exercices/ex106_chaine_valeur_maturite_transport_scolaire_ia_contrat_sae_consignes` |
| 2 – Organiser et analyser les données et maîtriser les coûts du système d'information | 13 | 2.1 à 2.6 | `exercices/ex107_referentiel_offre_qualite_frequentation_restructuration_geolocalisation_tco` |
| 3 – Contrôler, sécuriser et rendre plus sobre le système d'information | 14 | 3.1 à 3.7 | `exercices/ex108_controle_scolaire_incidents_identites_autocars_empreinte_numerique` |
| **Total** | **40** | | |

---

## DOSSIER 1 – SITUER LE SYSTÈME D'INFORMATION DANS LA STRATÉGIE ET CONDUIRE SON ÉVOLUTION (13 points)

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

---

## DOSSIER 2 – ORGANISER ET ANALYSER LES DONNÉES ET MAÎTRISER LES COÛTS DU SYSTÈME D'INFORMATION (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données de référence de l'offre | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes | 2 |
| 2.2 La qualité et le cycle de vie des données de fréquentation et de ponctualité | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 2,5 |
| 2.3 La démarche d'analyse pour les quatre lignes les moins fréquentées | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation | 2,5 |
| 2.4 Le classeur de suivi et l'outil de visualisation des données | `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 1,5 |
| 2.5 L'hébergement des données du futur SAE | `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique | 2 |
| 2.6 Le coût total de possession des deux options d'équipement des conducteurs | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI | 2,5 |
| **Dossier 2 – Organiser et analyser les données et maîtriser les coûts du système d'information** |  | **13** |

Répartition indicative : connaissances (données de référence, dimensions de la qualité des données, dictionnaire, cycle de vie, chaîne de valeur des données, choix d'un graphique et biais de lecture, informatique décisionnelle, Big Data, modèles de l'informatique en nuage, souveraineté numérique, TCO, coûts directs, indirects et cachés, ROI et délai de récupération) environ 3 points (la moitié des items 2.1-1, 2.2-1, 2.2-3, 2.2-4, 2.3-1, 2.4-2, 2.5-1, 2.5-2, 2.5-3, 2.6-1 et 2.6-4, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10 points, soit plus de 75 %. Durée conseillée : 13 points × 4,5 minutes, soit environ 58 minutes.

Aucune règle de droit n'est attendue : le droit applicable au fournisseur de nuage est un fait donné par l'annexe 2.3, l'offre des lignes est décidée par la région (fait donné, sans négociation à analyser) et les textes de l'annexe 2.5 ne se citent qu'en principe. Aucun modèle de données, aucune requête, aucun détail technique des échanges, aucun calcul statistique, aucune expertise technique des infrastructures, aucun calcul actualisé, aucune analyse d'écarts et aucune règle comptable ne sont demandés.

---

### 2.1 – Les données de référence de l'offre (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ». Limites : aucun détail technique des échanges ; « L'interopérabilité doit être abordée à la fois sur le plan technique et sur le plan organisationnel. »

**Annexes mobilisées** : annexe 2.1 (données de l'offre décrites dans le logiciel d'exploitation, le SAE, le site de réservation, le tableur des circuits et par la région ; un même arrêt sous quatre désignations ; arrêt déplacé mis à jour dans le seul SAE ; horaires publiés décalés ; 250 arrêts sans code régional connu ; douze autocars inconnus du SAE ; responsabilités dispersées ; fichier unique demandé par la région) ; annexe 1.1 (applications, données partagées avec la région, plan « ESTRALVE 2032 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Données de référence définies (stables, partagées par plusieurs applications, un seul propriétaire, saisies une fois) et diagnostic appliqué : quatre descriptions de l'offre, codes différents, conséquences de 2027 | 0,5 |
| 2 | Référentiel unique de l'offre et identifiants : système maître désigné, identifiant unique et stable par objet, code régional porté par chaque arrêt, dates de validité | 0,5 |
| 3 | Responsabilités de mise à jour : propriétaire par domaine, intendant du référentiel, circuit de modification des arrêts provisoires et des horaires | 0,5 |
| 4 | Diffusion aux logiciels (saisie unique, interfaces, fin des ressaisies) et interopérabilité avec la région sur les plans technique, sémantique et organisationnel (fichier unique produit par le référentiel, contrôle avant envoi, calendrier, interlocuteur) | 0,5 |

**Réponse attendue**

**Les données de référence** (item 1) sont les données stables et partagées par plusieurs applications et plusieurs services, qui décrivent les objets de base de l'activité : ici les lignes, les arrêts, les horaires théoriques, les circuits scolaires et les autocars. Elles se gèrent dans un **référentiel unique** : chaque donnée a un seul propriétaire, elle est saisie une seule fois, puis diffusée aux applications qui l'utilisent (F07 § 1). Elles se distinguent des données de mouvement (validations, positions, courses réalisées), qui s'y rattachent.

Diagnostic : l'offre d'ESTRALVE est décrite quatre fois, plus une cinquième par la région, avec des identifiants différents (« COLL-L6 », arrêt n° 2215, « parking du collège », « R06-0412 » pour un même arrêt). Les conséquences sont visibles : un arrêt déplacé pendant six semaines sans que la région le sache, des fiches horaires fausses pendant deux mois, 250 arrêts du SAE impossibles à relier aux validations, douze autocars inconnus du SAE. La région rejettera en 2029 tout fichier qui contiendrait un arrêt inconnu.

**L'organisation proposée**, en quatre éléments :

1. **Le référentiel unique de l'offre** (item 2) : le logiciel d'exploitation, où le service des méthodes construit déjà les lignes, les horaires et les circuits, devient le **système maître** de l'offre ; les arrêts y sont complétés de leur position et les circuits y sont décrits avec leurs arrêts (le tableur des circuits disparaît pour la description de l'offre ; les élèves restent hors de ce référentiel). Si le logiciel ne le permet pas, un référentiel dédié des données de l'offre joue ce rôle. Les autres outils (SAE, site de réservation, logiciel de l'atelier) deviennent **consommateurs** : ils ne créent plus d'arrêt ni d'horaire.
2. **Les identifiants** (item 2) : un identifiant unique et stable par objet, jamais réutilisé. Chaque arrêt porte son **code régional** comme identifiant d'échange (la table de correspondance tenue à la main disparaît ; les 250 arrêts sans code sont rapprochés une fois pour toutes avec la région) ; chaque autocar a un identifiant unique (le numéro de parc, par exemple), avec l'immatriculation et le numéro de boîtier comme attributs, ce qui fait entrer les douze autocars du tourisme dans le SAE ; chaque ligne, course et circuit a un code commun à tous les outils. Les objets portent des **dates de début et de fin de validité** : un arrêt provisoire pour travaux est créé avec sa date de fin, au lieu d'écraser l'arrêt habituel.
3. **Les responsabilités de mise à jour** (item 3), à titre illustratif : le **service des méthodes**, propriétaire des lignes, des horaires et des arrêts ; le **service du transport scolaire**, propriétaire des circuits ; l'**atelier**, propriétaire des autocars ; un **intendant des données de l'offre** au service des méthodes (Mme DOUVRESSAC ou une personne de son service) tient le référentiel au quotidien et contrôle sa qualité. Le poste de commandement ne modifie plus le SAE : il **demande** un arrêt provisoire, que l'intendant crée dans le référentiel et qui est diffusé partout. La DSI fournit les outils et les interfaces ; elle n'est pas propriétaire du contenu.
4. **La diffusion et l'interopérabilité** (item 4) : à l'intérieur, chaque modification saisie dans le référentiel est diffusée automatiquement, par des interfaces, au SAE, au site de réservation et au logiciel de l'atelier : les ressaisies des 1 200 modifications annuelles d'horaires disparaissent. Vers la région :
   - plan **technique et syntaxique** : le fichier unique de l'offre est produit par le référentiel, dans le format d'échange publié par la région, et non plus par des tableurs envoyés par courriel ;
   - plan **sémantique** : les codes d'arrêts de la région et des définitions partagées (ligne, course, circuit, arrêt provisoire) ;
   - plan **organisationnel** : contrôle de cohérence avant chaque envoi (aucun arrêt inconnu, horaires identiques à ceux du SAE), envoi chaque trimestre et à chaque modification, un interlocuteur désigné de part et d'autre, un traitement des rejets dans un délai convenu.

Ce référentiel sert aussi les questions suivantes : sans codes d'arrêts communs, les validations ne se rattachent ni aux arrêts ni aux courses.

**Réponses tolérées**
- Référentiel de données maîtres dédié, distinct du logiciel d'exploitation, si le système maître et le sens des échanges sont clairs.
- Référentiel des arrêts tenu en commun avec la région (la région maître des codes, ESTRALVE maître des positions et des arrêts provisoires), si les responsabilités sont réparties sans ambiguïté.
- Proposition d'un comité des données de l'offre réunissant les propriétaires, si ce n'est pas la seule réponse sur les responsabilités.
- Mention des API comme moyen de diffusion, sans détail technique.

**Erreurs fréquentes**
- *Interopérabilité traitée sur le seul plan technique* (ET-36 ; limite du programme).
- *Réponse réduite à « acheter un outil »*, sans propriétaire ni règle de mise à jour (`JUR-T03` analyser et argumenter ; ET-01).
- *Modèle de données ou détail technique des échanges*, non demandés (`JUR-T07`).
- *Référentiel unique proposé sans traiter le cas réel de l'arrêt provisoire ni la demande de la région* (`JUR-T08` exploiter toutes les annexes).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Données de référence, référentiel unique | définition, système maître, diffusion | F07 § 1 et § 6.2 | notion de cours |
| Interopérabilité | niveaux technique, syntaxique, sémantique, organisationnel | F07 § 7 ; F03 § 3 | notion de cours |
| Propriétaire et intendant des données | rôles illustratifs | F07 § 8.1 | notion de cours |

---

### 2.2 – La qualité et le cycle de vie des données de fréquentation et de ponctualité (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données ». Limite : aucune durée légale de conservation à rechercher ; aucun modèle de données.

**Annexes mobilisées** : annexe 2.2 (sources : validations, comptages, ponctualité calculée par le SAE ; défauts relevés : validations sans arrêt, autocars sans boîtier actif, doublons, autocars sans valideur sur la ligne 13 ; tableaux 1 à 3) ; annexe 2.5 (ISO/IEC 25012, RGPD) ; annexe 1.1 (valideurs de la région, SAE, plan « ESTRALVE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Qualité des données définie ; trois défauts tirés de l'annexe 2.2, chacun rattaché à une dimension de la qualité et assorti de sa conséquence pour l'analyse (1 pt pour trois défauts complets, 0,5 pour deux) | 1 |
| 2 | Trois règles de qualité précises et contrôlables, reliées aux défauts relevés | 0,5 |
| 3 | Dictionnaire de données défini (rubriques) et trois entrées, dont la ponctualité d'une course précisée comme indicateur à cinq champs (formule, source, fréquence, cible, axe) | 0,5 |
| 4 | Étapes du cycle de vie appliquées aux données de fréquentation et de ponctualité, avec les données personnelles en principe | 0,5 |

**Réponse attendue**

**La qualité des données** (item 1) est leur aptitude à servir l'usage qu'on en attend, ici décider de l'offre des lignes et suivre la ponctualité. ISO/IEC 25012 la décrit par des caractéristiques (annexe 2.5 ; F07 § 8.3) : exactitude, complétude, cohérence, actualité, accessibilité, auxquelles on ajoute l'unicité. Trois défauts, parmi :

| Défaut (annexe 2.2) | Dimension | Conséquence pour l'analyse |
|---|---|---|
| 6 % des validations sans arrêt identifié, 15 % au dépôt D ; 5 % des courses sans mesure de ponctualité, 25 % sur la ligne 13 | **complétude** | la fréquentation par arrêt est inconnue pour une part des voyages ; la ponctualité de la ligne 13 (86 %) ne porte que sur trois courses sur quatre, peut-être les moins perturbées |
| environ 30 000 validations reçues deux fois en mars et en avril 2027, jamais retirées | **unicité** | fréquentation surestimée sur ces deux mois et évolutions faussées (de l'ordre de 1 % du total annuel, mais davantage sur une ligne ou un mois) |
| retard mesuré au départ (Tarvenne, B) ou à chaque arrêt (C, D, E) ; seuil de 3 ou de 5 minutes selon le document ; avances non comptées | **cohérence** | les taux ne sont pas comparables : 92 à 95 % au départ contre 78 à 86 % à chaque arrêt ; deux chiffres différents pour une même course ; un autocar en avance, qui fait manquer l'arrêt, est compté « à l'heure » |
| les validations ne comptent qu'environ trois voyages sur quatre, de 60 % à 85 % selon la ligne ; tickets vendus à bord sur la ligne 13 pendant quatre mois | **exactitude** | la fréquentation est sous-estimée, et inégalement d'une ligne à l'autre : le classement des lignes et la baisse de la ligne 13 sont faussés |
| validations reçues une fois par mois ; comptages un seul jour par an | **actualité** | pas de suivi réactif, comptages peu représentatifs d'une année |

**Trois règles de qualité** (item 2), parmi :
- **rattachement** : toute validation porte un code d'arrêt connu du référentiel de l'offre ; à défaut, elle est rattachée à la course par la ligne et l'heure, et signalée ; le taux de validations rattachées est suivi par dépôt ;
- **unicité** : chaque envoi de la région porte un numéro de lot, et un lot ou une ligne identique en tous points déjà reçus sont rejetés à la réception ; les doublons de 2027 sont retirés et inscrits dans un journal des rejets ;
- **définition unique de la ponctualité** : une seule mesure pour les cinq dépôts (à chaque arrêt, seuil unique, avances comptées), et aucun taux publié sans la part des courses mesurées ;
- **complétude de la mesure** : un autocar ne part pas sans boîtier actif, contrôlé à la sortie du dépôt, et les autocars de remplacement sont équipés ;
- **fréquentation corrigée** : toute comparaison entre lignes utilise les validations corrigées par la part des voyageurs qui valident, mesurée par les comptages.

**Le dictionnaire de données** (item 3) est le référentiel qui décrit chaque donnée de façon partagée : nom, définition, format et domaine de valeurs, règle de calcul ou de contrôle, source (système maître), propriétaire, fréquence de mise à jour, caractère personnel ou non (F07 § 1). Ce n'est pas un modèle de données. Trois entrées, par exemple :

| Donnée | Définition et règle | Format | Source | Propriétaire | Caractère personnel |
|---|---|---|---|---|---|
| Validation | passage d'un titre de transport sur un valideur, rattaché à une course et à un arrêt ; jamais enregistrée deux fois | date, heure, valideur, code régional de l'arrêt, ligne, course, type de titre | fichier mensuel de la région | service des méthodes (propriétaire) ; intendant des données de l'offre | non : le fichier ne comporte aucun identifiant de voyageur |
| Voyageurs comptés | montées comptées sur une course un jour donné | nombre entier par course et par arrêt | comptages manuels | service des méthodes | non |
| Ponctualité d'une course | voir l'indicateur ci-dessous | pourcentage | horaires réalisés du SAE | direction de l'exploitation | non dans l'indicateur ; les positions détaillées sont rattachées au conducteur |

**L'indicateur de ponctualité**, dans le dictionnaire :

| Champ | Contenu |
|---|---|
| Formule | courses parties de chaque arrêt avec moins de 5 minutes de retard et sans avance / courses dont la ponctualité est mesurée × 100, par ligne, dépôt, tranche horaire et mois, publié avec le taux de courses mesurées |
| Source | horaires réalisés du SAE, rapprochés des horaires théoriques du référentiel de l'offre |
| Fréquence | quotidienne pour l'exploitation, mensuelle pour le comité de direction et la région |
| Cible | au moins 90 % des courses mesurées à l'heure en 2029 sur chaque ligne, avec au moins 98 % des courses mesurées |
| Axe | client (BSC) ; il sert l'objectif 2 d'« ESTRALVE 2032 » |

**Le cycle de vie** (item 4) des données de fréquentation et de ponctualité (F07 § 8.4) :
- **création et collecte** : validations par les valideurs de la région, positions et horaires réalisés par les boîtiers, comptages par les agents ;
- **contrôle et stockage** : à la réception, dédoublonnage, rattachement aux arrêts et aux courses du référentiel, puis stockage dans une base unique et historisée (et non dans des classeurs) ;
- **usage et partage** : analyses des lignes, tableau de bord de ponctualité, rapport à la région, chiffres des chefs de dépôt ;
- **archivage** : conservation des agrégats par ligne, course et mois, qui suffisent aux comparaisons sur plusieurs années ;
- **suppression** : purge des données détaillées au terme d'une durée fixée par une règle interne, selon la finalité. Les positions rattachées aux conducteurs sont des données personnelles protégées par le RGPD : seules les données nécessaires sont conservées, pour une durée limitée (annexe 2.5, en principe).

**Réponses tolérées**
- Autres dimensions (traçabilité, conformité, représentativité des comptages rattachée à l'exactitude), si le rattachement est justifié.
- Défaut « codes d'arrêts différents de ceux de la région » (annexe 2.1) rattaché à la cohérence, s'il est relié aux données de validation.
- Autre cible justifiée (par exemple 95 % au départ du terminus, si la définition retenue est la mesure au départ), ou axe processus.
- Seuil de 3 minutes retenu dans la définition unique, si le choix est expliqué.
- Cycle de vie en sept étapes du guide (collecte, stockage, traitement, partage, archivage, destruction…), si les étapes sont appliquées au cas.

**Erreurs fréquentes**
- *Défauts cités sans dimension ni conséquence, ou dimensions récitées sans les annexes* (`JUR-T01` ; ET-39).
- *Dictionnaire de données confondu avec un modèle de données* (ET-23) ; indicateur sans cible ni source (ET-18).
- *Suppression proposée des courses sans mesure ou des valeurs gênantes, sans les tracer* (F08 § 7).
- *Durées légales de conservation recherchées ou analyse juridique* (`JUR-T07`) — non demandées.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012:2008 | modèle de qualité des données, en principe | `iso_iec_25012` / F07 § 8.3 | en vigueur [S] |
| Dictionnaire de données, cycle de vie | rubriques, étapes | F07 § 1 et § 8.4 | notion de cours |
| Indicateur à cinq champs | formule, source, fréquence, cible, axe | F08 § 3 ; F09 § 4 | notion de cours |
| RGPD | minimisation et conservation limitée des positions rattachées aux conducteurs, en principe | `rgpd` / F15 | en vigueur [V] |

---

### 2.3 – La démarche d'analyse pour les quatre lignes les moins fréquentées (2,5 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ». Limites : « L'usage des outils ne dispense pas d'une lecture critique des corrélations et biais. » « L'interprétation doit être reliée à la stratégie globale, non isolée de son contexte. »

**Annexes mobilisées** : annexe 2.2 (question de la gérante ; comité de suivi de juin 2028 ; offre décidée par la région ; transport à la demande dans les communautés de communes A et B, une demande sur cinq refusée, huit places ; tableaux 1 à 3 ; défauts relevés) ; annexe 1.1 (objectifs 1 et 2 d'« ESTRALVE 2032 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de valeur des données présentée et appliquée : trois questions à traiter et données à mobiliser, tirées de l'annexe 2.2 | 0,5 |
| 2 | Analyses adaptées (description par ligne et par tranche horaire, correction des validations par les comptages, offre rapportée à la fréquentation, capacité du transport à la demande, scénarios) | 0,5 |
| 3 | Deux visualisations construites sur les données de l'annexe (type, axes, message, piège de lecture évité) | 0,5 |
| 4 | Restitution au comité de suivi : support court, message, limites, scénarios et recommandation, décision laissée à la région | 0,5 |
| 5 | Ce que les données permettent de conclure et ce qu'elles ne permettent pas, argumenté par les chiffres de l'annexe (biais de mesure, artefact de la ligne 13, comparabilité, données manquantes) | 0,5 |

**Réponse attendue**

**La chaîne de valeur des données** (item 1) conduit de la donnée brute à la décision : collecte, préparation et contrôle de la qualité, stockage, analyse, visualisation et restitution, puis décision et suivi (F08 § 1). Chaque maillon ajoute de la valeur ou en perd : une analyse sur des données biaisées conduit à une mauvaise décision. Appliquée à la question de la gérante :

- **trois questions à traiter**, parmi : quelle est la fréquentation réelle de chacune des quatre lignes, par tranche horaire, et son évolution ? Quelles courses pourraient être assurées par le transport à la demande sans dégrader le service (capacité de huit places, demandes déjà refusées) ? Quel rôle ces lignes jouent-elles dans le réseau (déplacements domicile-travail et domicile-études aux heures de pointe, communes sans transport à la demande, ponctualité) ?
- **données à mobiliser** : validations dédoublonnées et rattachées aux courses (question 2.2) ; comptages manuels, pour corriger les validations ; courses et kilomètres du logiciel d'exploitation ; ponctualité recalculée selon une définition unique ; réservations et demandes refusées du transport à la demande ; périmètre du transport à la demande (communauté de communes A pour les lignes 13 et 14).

**Les analyses** (item 2) sont descriptives et exploratoires, sans calcul statistique (F08 § 2) :
- fréquentation par ligne et par tranche horaire, et évolution depuis 2025 ;
- correction des validations par la part des voyageurs qui valident (comptages) avant de classer les lignes ;
- offre rapportée à la fréquentation : les quatre lignes représentent 16 % des kilomètres pour 6 % des validations ;
- comparaison des validations par course de chaque tranche à la capacité d'un véhicule du transport à la demande (huit places) ;
- examen des anomalies avant toute conclusion (ligne 13 sans valideur l'été, courses sans mesure) ;
- construction de scénarios gradués (maintien des pointes, transport à la demande aux heures creuses là où il existe) et de leurs effets sur les voyageurs.

**Deux visualisations** (item 3), parmi :
- **barres groupées** des validations par course des quatre lignes, par tranche horaire (tableau 2), avec une ligne horizontale à huit places : elles montrent que la journée, la soirée et le week-end comptent 2 à 8 validations par course, de l'ordre de la capacité d'un véhicule du transport à la demande, alors que les pointes la dépassent nettement (14 à 22, sauf la ligne 13 : 8 et 9). Une fois corrigées par la part des voyageurs qui valident, les courses de journée de la ligne 12 dépassent toutefois dix voyageurs (8 / 0,7) et celles de la ligne 11 atteignent huit (7 / 0,85) : seules les heures creuses des lignes 13 et 14 restent nettement sous huit places (5 environ en journée, 3 en soirée) ;
- **barres côte à côte** de la part des kilomètres et de la part des validations des quatorze lignes (tableau 1), triées par validations : l'écart des lignes 11 à 14 (16 % de l'offre pour 6 % des validations) apparaît, ainsi que celui de la ligne 13 (5 % des kilomètres pour 1 % des validations) ;
- **barres comparant validations et voyageurs comptés** pour les quatre lignes (tableaux 1 et 3) : à validations égales, la ligne 12 transporte plus de voyageurs (230 par jour) que la ligne 11 (190), et la ligne 13 plus que la ligne 14.

Pièges à éviter : axe tronqué qui exagère les écarts, valeurs absolues au lieu de valeurs par course, ponctualité de dépôts différents présentée sur un même graphique sans avertissement (F08 § 5).

**La restitution au comité de suivi** (item 4) : une note d'une ou deux pages, construite autour d'un message (« les heures creuses des lignes 13 et 14, même corrigées des voyageurs qui ne valident pas, transportent moins de voyageurs qu'un véhicule du transport à la demande ne peut en prendre ; les pointes des quatre lignes doivent être maintenues »), des deux visualisations, des limites des données dites clairement, et de scénarios gradués : par exemple, transport à la demande aux heures creuses des lignes 13 et 14, où il existe déjà, en renforçant sa capacité ; maintien de la ligne 11, en croissance ; amélioration de la ponctualité de la ligne 12 avant toute décision ; nouveaux comptages avant de trancher. Elle sert l'objectif 1 d'« ESTRALVE 2032 » (développer le transport à la demande sans dégrader le service rendu pour la région). La décision appartient à la région : la note l'éclaire, elle ne la prend pas.

**Ce que les données permettent et ne permettent pas de conclure** (item 5) :
- **elles permettent** de dire que les heures creuses des quatre lignes sont très peu fréquentées (2 à 8 validations par course), que les pointes concentrent 65 à 80 % de leurs validations, que l'offre de ces lignes est forte au regard de leur fréquentation (16 % des kilomètres, 6 % des validations), et que la ligne 11 progresse (+ 20 % de validations, + 19 % de voyageurs comptés) : la réduire irait à contre-courant ;
- **elles ne permettent pas** :
  - de **classer** sûrement les quatre lignes : les validations ne couvrent que 60 % à 85 % des voyageurs selon la ligne ; d'après les comptages, la ligne 12 transporte plus que la ligne 11, la ligne 13 plus que la ligne 14 ;
  - de conclure à l'**effondrement de la ligne 13** : sa baisse de 20 % des validations vient en partie des autocars sans valideur de l'été ; les comptages ne baissent que de 7 % ; et un quart de ses courses n'a aucune mesure de ponctualité ;
  - de **comparer la ponctualité** des lignes : la ligne 12 (78 %, mesurée à chaque arrêt) n'est pas forcément moins ponctuelle que la ligne 11 (92 %, mesurée au départ). Le recul de la ligne 12 (− 10 %) va avec une ponctualité faible, mais une corrélation ne prouve pas que les retards font fuir les voyageurs ;
  - de connaître les **trajets** (montées seulement, aucune descente, aucune correspondance), les voyageurs qui ne prennent pas l'autocar faute d'horaire adapté, ni la capacité du transport à la demande à absorber des voyageurs nouveaux, alors qu'il refuse déjà une demande sur cinq ; les lignes 11 et 12 desservent d'ailleurs des communes où il n'existe pas ;
  - d'extrapoler à l'année un comptage d'un seul jour de novembre.

**Réponses tolérées**
- Autres questions, données ou visualisations (carte de chaleur des validations par course, ligne × tranche ; nuage de points kilomètres et validations), si elles s'appuient sur les tableaux de l'annexe et portent un message.
- Proposition de comptages complémentaires ou d'une enquête auprès des voyageurs avant la décision.
- Restitution sous forme de tableau de bord commenté, si le message et les limites y figurent.
- Recommandation différente (expérimentation sur une seule ligne), si elle découle des données et de leurs limites.
- Remarque que les validations comptent des montées et non la charge du véhicule (les voyageurs descendent en route) : la comparaison à huit places est un ordre de grandeur.

**Erreurs fréquentes**
- *Validations prises pour la fréquentation, classement des lignes accepté sans critique* (ET-26 ; `JUR-D06` prudence d'interprétation).
- *Corrélation entre ponctualité et baisse de fréquentation présentée comme une causalité* (ET-26).
- *Visualisation citée sans données de l'annexe ni message* (`JUR-T01`).
- *Analyse prédictive, calcul statistique ou négociation avec la région* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne de valeur des données, chaîne décisionnelle | collecte, préparation, stockage, analyse, restitution, décision | F08 § 1 | notion de cours |
| Analyses descriptive et exploratoire | méthodes, sans calcul statistique | F08 § 2 | notion de cours |
| Choix d'un graphique, biais de lecture, corrélation et causalité | barres, axes, biais de sélection | F08 § 5 | notion de cours |

---

### 2.4 – Le classeur de suivi et l'outil de visualisation des données (1,5 point)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. ». Limite : aucune manipulation d'un outil n'est demandée ; aucun produit du marché n'est à choisir.

**Annexes mobilisées** : annexe 2.2 (classeur de suivi des lignes : quatre extractions fusionnées à la main en trois jours, macros d'un salarié parti, graphiques recopiés, aucune mise à jour automatique, quatre versions aux totaux différents, chefs de dépôt sans chiffres ; doublons jamais retirés) ; annexe 2.1 (table de correspondance des arrêts non mise à jour depuis 2025).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois limites du classeur tirées de l'annexe et argumentées (fiabilité, dépendance et maintenance, absence de version unique, délai et diffusion) | 0,5 |
| 2 | Apports d'un outil de visualisation des données appliqués au cas, présenté comme l'outil d'une démarche décisionnelle et non comme une solution en soi | 0,5 |
| 3 | Conditions : données sources, droits d'accès, compétences, gouvernance des rapports, appliquées au cas | 0,5 |

**Réponse attendue**

**Trois limites du classeur** (item 1), parmi :
- **fiabilité** : quatre extractions fusionnées à la main chaque mois, des arrêts rapprochés par une table de correspondance de 2025, des doublons jamais retirés : chaque mois peut introduire des erreurs, que personne ne voit ;
- **dépendance et maintenance** : des macros écrites par un salarié parti, que personne ne sait modifier ; le contrôleur de gestion y passe trois jours par mois ; une seule personne sait produire les chiffres ;
- **absence de version unique** : quatre versions aux totaux différents en janvier 2028 ; des graphiques recopiés dans une présentation, figés et sans lien avec les données : le comité de direction peut décider sur des chiffres faux ;
- **délai et diffusion** : des chiffres mensuels, tardifs, sans détail par tranche horaire ni possibilité d'approfondir ; les chefs de dépôt, qui pourraient agir sur la ponctualité, ne reçoivent rien.

**Ce qu'apporterait un outil de visualisation des données** (item 2) : un outil de visualisation se connecte directement aux sources, prépare les données selon des règles écrites, les réunit dans un modèle unique et publie des tableaux de bord interactifs, rafraîchis automatiquement (F08 § 6). Pour ESTRALVE : la fin des fusions manuelles et des macros ; une **version unique** des chiffres, fondée sur les définitions du dictionnaire (question 2.2) ; des filtres par ligne, dépôt, tranche horaire et mois, avec la possibilité d'approfondir d'un total à une course ; des tableaux publiés en ligne pour le comité de direction et les chefs de dépôt, et des visualisations prêtes pour le comité de suivi avec la région. Mais l'outil ne vaut que dans une démarche décisionnelle : collecte, préparation, stockage, restitution, décision (ET-05).

**Les conditions** (item 3) :
- **données sources** : des données fiabilisées à la source et préparées automatiquement (dédoublonnage, rattachement aux arrêts par le référentiel de l'offre de la question 2.1, définition unique de la ponctualité), stockées dans une base historisée ; sinon, l'outil diffusera plus vite des chiffres faux ;
- **droits d'accès** : des droits par rôle (chaque chef de dépôt voit son dépôt ; le comité de direction voit tout ; la région ne reçoit que les données de son réseau) ; aucune donnée rattachée à un conducteur dans les tableaux de suivi des lignes (RGPD, en principe) ;
- **compétences** : un référent de l'outil (à la DSI ou au contrôle de gestion), qui ne soit plus une seule personne irremplaçable ; une formation des utilisateurs à la lecture des tableaux et à leurs limites ; une culture de la donnée au comité de direction ;
- **gouvernance des rapports** : un propriétaire pour chaque tableau de bord, un catalogue des rapports qui distingue les rapports validés des analyses personnelles, un circuit de demande d'évolution, et l'abandon du classeur à une date annoncée, pour qu'aucune version parallèle ne survive.

**Réponses tolérées**
- Mention d'un tableur avancé connecté aux sources comme étape transitoire, si ses limites sont dites.
- Conditions de coût et d'hébergement de l'outil, en plus des quatre demandées.
- Autres limites tirées de l'annexe (aucune mise à jour automatique, aucun détail par tranche horaire).

**Erreurs fréquentes**
- *Informatique décisionnelle réduite à un outil ou à un produit du marché* (ET-05 ; `JUR-D02`).
- *Limites génériques des tableurs, sans les faits de l'annexe* (`JUR-T01`).
- *Conditions oubliées : un outil branché sur des données non fiabilisées* (`JUR-D03` culture de la donnée et gouvernance).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Outils décisionnels | tableur avancé, outils de visualisation : fonctions, limites, critères | F08 § 6 | notion de cours |
| Démarche décisionnelle | collecte, préparation, stockage, restitution | F08 § 1 | notion de cours |
| RGPD | données rattachées aux conducteurs exclues des tableaux, en principe | `rgpd` | en vigueur [V] |

---

### 2.5 – L'hébergement des données du futur SAE (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ». Limites : « L'expertise technique des infrastructures (serveurs, réseaux) n'est pas attendue. »

**Annexes mobilisées** : annexe 2.3 (données produites, volumes, temps réel, historique sans limite, rattachement aux conducteurs, hébergement chez un fournisseur de nuage établi hors de l'Union européenne, sauvegardes non localisées, support depuis plusieurs pays, droit applicable signalé par la région, exigences de la région, point de vue du directeur de l'exploitation) ; annexe 2.5 (RGPD, Data Act, SecNumCloud, référentiel du Cigref) ; annexe 1.1 (DSI de sept personnes, données partagées avec la région).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Big Data défini (volume, vitesse, variété, véracité, valeur) et appliqué aux données du futur SAE ; « tout conserver » discuté (valeur, coût, minimisation) | 0,5 |
| 2 | Informatique en nuage et centres de données : modèle SaaS sur nuage public, apports et dépendances (éditeur et fournisseur de nuage, continuité du temps réel, responsabilité partagée) appliqués au cas | 0,5 |
| 3 | Souveraineté numérique définie (localisation, droit applicable, dépendance, maîtrise des données) et appliquée : fournisseur établi hors de l'Union, sauvegardes non localisées, exigences de la région, repères de l'annexe 2.5 | 0,5 |
| 4 | Trois conditions précises à poser à MOBIRANDE Systèmes, reliées aux enjeux | 0,5 |

**Réponse attendue**

**Le Big Data** (item 1) désigne des données dont le volume, la vitesse de production et la variété dépassent les outils habituels ; on y ajoute la véracité et la valeur (F07). Le futur SAE en présente tous les traits :
- **volume** : jusqu'à 1,3 million de positions par jour, de l'ordre de 300 millions par an, un demi-téraoctet par an, soit environ 5 téraoctets en dix ans d'historique ;
- **vitesse** : une position toutes les dix secondes, une information des voyageurs mise à jour toutes les trente secondes ;
- **variété** : positions, événements de conduite et d'ouverture des portes, horaires réalisés, messages, et demain les validations rattachées aux courses ;
- **véracité** : des autocars sans boîtier actif certains jours (annexe 2.2) ;
- **valeur** : ponctualité, information des voyageurs, analyse des lignes (question 2.3).

La valeur ne vient pas de la quantité : « tout conserver sans limite » (l'éditeur, M. ORBEZAC) accroît les coûts de stockage et les risques, et se heurte au RGPD pour les positions et les événements rattachés aux conducteurs : finalités déterminées, données limitées au nécessaire, conservation limitée (annexe 2.5, en principe). Des agrégats par course et par ligne suffisent pour les analyses de plusieurs années.

**L'informatique en nuage et les centres de données** (item 2) : le futur SAE est fourni en **SaaS** par MOBIRANDE Systèmes, sur l'infrastructure d'un **nuage public**, c'est-à-dire des ressources mutualisées dans les centres de données d'un grand fournisseur (F03 § 5.1). Apports : capacité qui suit les volumes, disponibilité, aucune infrastructure à exploiter pour une DSI de sept personnes. Limites : une **double dépendance**, envers l'éditeur et envers son fournisseur de nuage, que l'entreprise ne choisit pas ; un service temps réel, qui conditionne la régulation et l'information des voyageurs de 5 h 30 à 21 h 30, dépendant du réseau et de ces deux prestataires ; des coûts qui croissent avec l'historique. Le modèle de **responsabilité partagée** s'applique : même en SaaS, ESTRALVE reste responsable de ses données et de leur usage (F03 § 5.2 ; RGPD, en principe).

**La souveraineté numérique** (item 3) est la capacité à garder la maîtrise de ses données : savoir où elles sont, quel droit s'applique à ceux qui les hébergent, qui peut y accéder, et pouvoir les récupérer ou changer de prestataire (F07 § 8.5). Elle ne se réduit pas à la localisation (ET-37) :
- les données de production sont dans l'Union, mais le fournisseur a son siège hors de l'Union : selon la région, le droit de son pays peut l'obliger à communiquer des données, où qu'elles soient stockées ;
- les sauvegardes ne sont pas localisées, et le support intervient depuis plusieurs pays ;
- les données sont en partie celles du réseau de la région, qui exige de les récupérer à tout moment, dans un format ouvert, et de connaître leur lieu de stockage ;
- repères (annexe 2.5) : une offre **qualifiée SecNumCloud** par l'ANSSI est protégée contre les lois extra-européennes ; le **référentiel du Cigref** permet d'apprécier une offre selon la sécurité, l'immunité aux lois extra-européennes et la maîtrise de la dépendance ; le **Data Act** facilite le changement de fournisseur de services en nuage et l'accès aux données des produits connectés, comme les boîtiers (en principe).

**Trois conditions à poser à MOBIRANDE Systèmes** (item 4), parmi :
- **localisation et droit applicable** : toutes les données, sauvegardes comprises, stockées dans l'Union européenne, avec la liste des prestataires et des lieux d'accès du support ; pour les données du réseau, une offre qualifiée SecNumCloud ou qui réponde aux critères d'immunité du référentiel du Cigref, ou, à défaut, une évaluation écrite du risque présentée à la gérante et à la région ;
- **récupération des données** : un export régulier et à la demande des données du réseau (horaires réalisés, positions, ponctualité), sans frais, dans un format ouvert, à ESTRALVE et à la région, et la possibilité de changer de prestataire sans perte ;
- **conservation et minimisation** : des durées de conservation fixées par ESTRALVE selon la finalité (positions détaillées pendant une durée courte, puis agrégats par course), des données de conduite rattachées aux conducteurs limitées à une finalité définie et à quelques personnes, et une purge effective ;
- **continuité du temps réel** : un engagement mesurable de disponibilité aux heures d'exploitation, sept jours sur sept, et un fonctionnement dégradé connu en cas de coupure.

**Réponses tolérées**
- Proposition d'un hébergement de l'éditeur chez un prestataire européen, si elle est présentée comme une condition et non comme un choix entre plusieurs hébergements.
- Mention des cinq V réduite à trois (volume, vitesse, variété), si la valeur est discutée.
- Mention, en principe, de l'encadrement des transferts de données hors de l'Union par le RGPD, sans analyse juridique.

**Erreurs fréquentes**
- *Hébergement « souverain » réduit à la localisation des serveurs* (ET-37).
- *Confusion entre SaaS, PaaS et IaaS, ou « le nuage, c'est la sécurité du fournisseur »* (ET-30 ; `JUR-G11`).
- *Analyse juridique du transfert ou des droits des conducteurs* (`JUR-T07`) — non demandée.
- *Conditions générales, sans lien avec les volumes, la région ou les conducteurs* (`JUR-N01` diagnostiquer puis proposer).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Big Data | volume, vitesse, variété, véracité, valeur | F07 § 0 | notion de cours |
| Informatique en nuage | SaaS, nuage public, responsabilité partagée, réversibilité | F03 § 5 | notion de cours |
| RGPD | finalités, minimisation, conservation limitée, responsabilité envers les prestataires, en principe | `rgpd` / F15 | en vigueur [V] |
| Data Act | changement de fournisseur en nuage, accès aux données des produits connectés, en principe | `data_act` / F07 § 8.5 | en vigueur [V] |
| SecNumCloud 3.2 | qualification d'une offre, protection contre les lois extra-européennes | `secnumcloud_3_2` / F03 § 5.3 | en vigueur [S] |
| Référentiel du cloud de confiance du Cigref | sécurité, immunité, maîtrise de la dépendance ; ni label ni certification | `cigref_cloud_confiance` / F03 § 5.3 | publié [V] |

---

### 2.6 – Le coût total de possession des deux options d'équipement des conducteurs (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », appliquée à la comparaison de deux options d'équipement : coûts sur cinq ans additionnés de tête, coûts directs, indirects et cachés distingués, retour annoncé apprécié. Limites : aucun calcul actualisé, aucune analyse d'écarts, aucune règle comptable ; ce n'est pas le coût complet d'un produit au sens du contrôle de gestion.

**Annexes mobilisées** : annexe 2.4 (deux options ; coûts des offres et coûts non mentionnés ; garantie et durée d'usage des tablettes ; loyer et renouvellement des smartphones ; argumentaire de QUENDRALE Mobilité ; remarques de la directrice administrative et financière ; position de la gérante) ; annexe 1.1 (250 conducteurs, 220 autocars, dépenses du SI d'environ 1,5 M€).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | TCO défini (tous les coûts du cycle de vie, y compris ceux que personne ne facture, sans actualisation) et opposé au prix des offres | 0,5 |
| 2 | Coûts directs, indirects et cachés distingués pour les deux options, avec les montants de l'annexe | 0,5 |
| 3 | Comparaison : 1 000 k€ contre 1 050 k€ (offre B moins chère de 180 k€ mais coût total supérieur de 50 k€), lecture (par an, investissement et fonctionnement, au-delà de cinq ans, postes non chiffrés) | 0,5 |
| 4 | ROI et délai de récupération définis ; retour « en un an » apprécié (prix de l'offre au lieu du coût total, gains non monétaires, première année incomplète, gains identiques pour les deux options) | 0,5 |
| 5 | Option recommandée et justifiée, avec une condition | 0,5 |

**Réponse attendue**

**Le coût total de possession (TCO)** (item 1) est la somme de tous les coûts d'un équipement ou d'un service sur sa durée de vie : acquisition ou loyer, mise en œuvre, exploitation, support, formation, remplacements et sortie, y compris les coûts que personne ne facture (F09 § 3.1). Il ne s'actualise pas ; il se compare entre options sur un même horizon. Les offres ne donnent que leur prix (780 k€ et 600 k€) : ce n'est pas ce que chaque option coûtera à ESTRALVE.

**Les trois catégories de coûts** (item 2), sur cinq ans, en milliers d'euros :

| Catégorie | Option A : tablettes achetées | Option B : smartphones loués |
|---|---|---|
| **Coûts directs**, imputables au seul projet | tablettes 330, installation 50, licence 120, maintenance du logiciel 100, formation 30, données mobiles 120 : **750** | loyer 400, déploiement 20, abonnement 150, formation 30 : **600** |
| **Coûts indirects**, ressources partagées dont une part revient au projet | support par l'ESN, qui gère déjà le réseau et les postes : **150** | assistance aux conducteurs par la DSI : **100** |
| **Coûts cachés**, absents de tout budget | remplacements après casse ou vol 60, temps des chefs de dépôt 40 : **100** | remplacements après casse ou vol 150, temps des chefs de dépôt 200 : **350** |
| **Coût total sur cinq ans** | **1 000**, soit 200 par an | **1 050**, soit 210 par an |

**La comparaison** (item 3) :
- le prix affiché de l'option B est inférieur de 180 k€, mais son coût total est **supérieur de 50 k€** : ses coûts non mentionnés (450 k€) représentent les trois quarts de son offre, contre 220 k€ pour l'option A. Les smartphones confiés à chaque conducteur se perdent, se cassent, s'oublient, et doivent être remis et repris à chaque arrivée de saisonnier ; les tablettes restent dans l'autocar ;
- chaque option coûte environ 200 k€ par an, soit plus du huitième des dépenses du SI de 2027 (1,5 M€) : c'est une décision de comité de direction ;
- **investissement et fonctionnement** : l'option A demande 500 k€ la première année (tablettes, installation, licence), la moitié de son coût, puis des dépenses de fonctionnement ; l'option B n'est faite que de dépenses de fonctionnement, plus souples, sans immobiliser de capitaux ;
- **au-delà de cinq ans** : les tablettes, d'une durée d'usage estimée à sept ans, restent utilisables (seuls la maintenance, le support et les données continuent) ; le loyer de l'option B continue et les appareils sont rendus ;
- **postes non chiffrés** : la sortie (récupérer les données de l'application de QUENDRALE en fin d'abonnement), le renouvellement des tablettes après sept ans, les interfaces avec le logiciel d'exploitation et la paie si elles ne sont pas comprises.

**Le retour sur investissement** (item 4) rapporte le gain net au coût : ROI = (gains − coûts) / coûts ; le délai de récupération est le temps nécessaire pour que les gains cumulés couvrent le coût (F09 § 3.3). L'argumentaire de QUENDRALE Mobilité ne résiste pas à l'examen :
- **le mauvais coût** : il rapporte son prix (600 k€ sur cinq ans) à 500 k€ de gains annuels, soit un peu plus d'un an ; avec le coût total de l'option B (1 050 k€), il faut un peu plus de deux années de gains annoncés ;
- **des gains qui ne sont pas des économies** : les 10 minutes des conducteurs (300 k€) ne réduisent la paie que si les services sont replanifiés, ce qui n'est pas prévu ; les deux agents (100 k€) ne sont pas remplacés mais affectés au standard du transport à la demande ; les erreurs de paie évitées (60 k€) sont une estimation du fournisseur. Seuls le papier, l'impression et l'archivage (40 k€ par an, 200 k€ sur cinq ans) sont une économie certaine, soit le cinquième du coût total ; même en y ajoutant les erreurs de paie, les économies monétaires (500 k€ sur cinq ans) ne couvrent que la moitié du coût ;
- **une première année incomplète** : six mois de déploiement pendant lesquels le papier et le numérique coexistent ;
- **des gains qui ne départagent pas les options** : ils viennent de la fin du papier, que les deux options procurent ; le retour annoncé ne justifie pas le choix de l'option B ;
- **ce que le calcul oublie** : la valeur des données (heures fiables pour la paie, incidents saisis à la source, données pour la ponctualité), le renfort du standard du transport à la demande, qui refuse une demande sur cinq (objectif 1 d'« ESTRALVE 2032 »). Le projet se justifie par ces gains, plus que par un retour financier en un an.

**La recommandation** (item 5) : **l'option A**, tablettes durcies achetées. Elle a le coût total le plus faible sur cinq ans (1 000 k€ contre 1 050 k€), des coûts cachés plus faibles et plus prévisibles (100 k€ contre 350 k€), un appareil qui reste dans l'autocar (aucune remise ni reprise par les chefs de dépôt), une durée d'usage qui dépasse l'horizon de comparaison, et un support par l'ESN déjà en place. Condition : financer 500 k€ la première année et vérifier que les interfaces avec le logiciel d'exploitation et la paie sont comprises. L'option B se défend si QUENDRALE Mobilité inclut dans son loyer la casse, le vol et le support, et si la souplesse des dépenses de fonctionnement est jugée prioritaire.

**Réponses tolérées**
- Autre classement justifié : support de l'ESN classé parmi les coûts directs (contrat propre au projet), données mobiles parmi les coûts cachés (non mentionnées par l'offre), assistance de la DSI parmi les coûts cachés ; l'essentiel est le total de chaque option et la distinction argumentée.
- Recommandation de l'option B, si elle s'appuie sur la souplesse des dépenses de fonctionnement et sur des conditions qui réduisent ses coûts cachés.
- Proposition d'équiper les téléphones professionnels existants, écartée si le candidat relève qu'ils ne permettent pas d'installer l'application (annexe 2.4).
- Coût ramené par appareil ou par conducteur, si la différence entre 220 tablettes et 250 smartphones est expliquée.
- Mention qu'un ratio simple ne tient pas compte du moment où gains et coûts surviennent.

**Erreurs fréquentes**
- *TCO confondu avec le prix de l'offre* (ET-33) ; coûts cachés oubliés.
- *Retour du fournisseur accepté sans critique, ou gains de temps traités comme des économies de trésorerie* (`JUR-T03` ; F09 § 3.3).
- *Choix fondé sur le seul total, sans investissement, fonctionnement ni durée de vie* (`JUR-A03`).
- *Calcul actualisé, analyse d'écarts ou traitement comptable de l'achat* — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| TCO, coûts directs, indirects et cachés, dépenses d'investissement et de fonctionnement | définition, postes, horizon | F09 § 2 et 3.1 | notion de cours |
| ROI et délai de récupération | définitions, calcul de tête, limites | F09 § 3.3 | notion de cours |

---

## DOSSIER 3 – CONTRÔLER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION (14 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La mission de contrôle interne avant l'audit de la région | `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 3 |
| 3.2 Les incidents de 2027 et la typologie des risques du système d'information | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 2 |
| 3.3 Règlement, norme et méthode au service du traitement des risques | `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 1,5 |
| 3.4 La gestion des identités et des accès | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 2 |
| 3.5 L'architecture de confiance des autocars connectés et des dépôts | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 1,5 |
| 3.6 La mesure de l'empreinte du numérique | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 2,5 |
| 3.7 La trajectoire de réduction de l'empreinte du numérique | `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 1,5 |
| **Dossier 3 – Contrôler, sécuriser et rendre plus sobre le système d'information** |  | **14** |

Répartition indicative : connaissances (contrôle interne du SI et audit externe, typologie des risques, nature des référentiels, gestion des identités et des accès, architecture de confiance et modèle Zero Trust, démarche de mesure, sobriété : items 3.1 a-1, 3.2 a-1, 3.3 a-3, 3.4 a-1, 3.5 a-1, 3.6 a-2 et 3.7 a-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 75 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes.

---

### 3.1 – La mission de contrôle interne avant l'audit de la région (3 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ». Limites : aucun constat à rédiger ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; aucun essai technique de sécurité ; RGPD en principe, sans analyse juridique ; aucune réglementation des transports.

**Annexes mobilisées** : annexe 3.1 (courrier de la région, note de la gérante, SI du transport scolaire, constats connus, moyens et contraintes de calendrier), annexe 3.2 (incidents n° 2, 5 et 6 et registre de la DSI), annexe 3.5 (RGPD, ISO/IEC 27001:2022) et annexe 1.1 (160 circuits, 9 000 élèves chaque jour d'école, SAE et logiciel d'exploitation, conventions jusqu'en 2031).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Contrôle interne du SI et mission de contrôle interne définis, distingués de l'audit externe mandaté par la région ; la limite d'indépendance de la DSI, relevée et compensée (gérante mandante, déléguée à la protection des données et responsable du transport scolaire associées, constats fondés sur des preuves), est valorisée | 0,5 |
| a-2 | Objectifs déclinés selon la performance, la conformité et la gouvernance, chacun appuyé sur un fait de l'annexe 3.1 ou 3.2, et périmètre précisé (applications, données, acteurs, période, exclusions, grille de contrôle) | 0,5 |
| a-3 | Deux travaux de contrôle précis, appliqués au cas, avec les preuves à réunir | 0,5 |
| a-4 | Troisième travail de contrôle avec ses preuves, et exigences de qualité des preuves (datées, sourcées, conservées, vérifiables par un tiers) | 0,5 |
| a-5 | Calendrier tenable entre le 18 avril et le 30 juin 2028 (dix jours par personne, indisponibilité du service du transport scolaire à partir de la mi-juillet) et restitution au comité de direction du 6 juillet 2028 (rapport, plan d'action, dossier de preuves) | 0,5 |
| a-6 | Apport de la mission pour l'audit de la région : corrections avant la rentrée 2028, dossier documentaire demandé par la région, responsabilités et interlocuteurs, transparence sur les faiblesses et le plan d'action ; limite (le cabinet garde son jugement) | 0,5 |

**Réponse attendue**

Le **contrôle interne du système d'information** est l'ensemble des règles, des procédures et des contrôles (gestion des accès, gestion des changements, exploitation, contrôles des données à la saisie et dans les échanges) qui donnent à la direction une confiance suffisante dans le fait que le SI fournit des informations fiables, protège les données, reste disponible et respecte les obligations de l'entreprise (F10 § 2). Une **mission de contrôle interne** vérifie, au regard d'une grille fixée à l'avance, que ces contrôles existent (conception) et qu'ils sont appliqués (fonctionnement), à partir de preuves, et débouche sur un plan d'action. Elle se distingue de l'**audit annoncé par la région** : celui-ci est un audit externe, mandaté par un tiers en application de la convention, conduit par un cabinet indépendant de l'entreprise, dont le rapport est remis à la région ; la mission interne est commandée par la gérante, conduite par l'entreprise et ses conclusions lui sont destinées (F10 § 1.1). Sa limite est l'indépendance : la DSI contrôle un SI dont elle est responsable. Pour garder une posture critique, la gérante signe la lettre de mission et reçoit directement les conclusions ; la déléguée à la protection des données, Mme TALMORIN, et la responsable du transport scolaire, Mme ESCOUBRAC, sont membres de l'équipe ; chaque constat repose sur une preuve et non sur une déclaration (a-1).

**Objectifs** (a-2), alignés sur les quatre thèmes annoncés par la région :

| Axe | Question posée par la mission | Faits des annexes qui la justifient |
|---|---|---|
| Performance | Les listes d'élèves par circuit et les horaires de passage sont-ils exacts et à jour, et l'information en temps réel est-elle disponible ? | affectations tenues dans un tableur sans trace des modifications ; horaires recopiés à la main du logiciel d'exploitation dans le SAE ; disponibilité du SAE et du logiciel d'exploitation non mesurée ; boîtiers du dépôt D muets deux jours (n° 2) ; panne du matin de la rentrée, 12 circuits et environ 700 élèves en retard (n° 5) |
| Conformité | Les données des élèves et de leurs familles sont-elles protégées selon les principes du RGPD (annexe 3.5) et selon la convention ? | tableur ouvert à une quarantaine de personnes ; fichiers des rentrées 2019 à 2027 conservés sans durée fixée ; fichier de 48 élèves envoyé à une mauvaise adresse, sans suite (n° 6) ; traitement absent du registre ; région jamais informée, alors que la convention le prévoit |
| Gouvernance | Les responsabilités sont-elles définies, y compris celles des éditeurs, et les incidents sont-ils pilotés ? | aucune procédure écrite ; rôles du service du transport scolaire, du poste de commandement, de la DSI et des éditeurs non écrits ; mises à jour des éditeurs non annoncées (n° 2) ; registre des incidents classé selon la seule interruption du service |

**Périmètre** (a-2) : le SI du transport scolaire tel qu'il fonctionne aujourd'hui : réception des fichiers de la région, tableur des affectations et dossier partagé, listes par circuit, horaires dans le logiciel d'exploitation et dans le SAE, position des autocars et information en temps réel, données de validation reçues de la région, messageries où circulent les fichiers ; les comptes et les droits sur ces outils ; les acteurs (service du transport scolaire, poste de commandement, dépôts, DSI, ESN, éditeurs). Période examinée : l'année scolaire 2027-2028, rentrée de septembre 2027 comprise. **Hors périmètre** : les lignes régulières, le tourisme et le transport à la demande, sauf pour les outils partagés ; la paie et le PGI ; les systèmes propres à la région (portail d'inscription, billettique) ; le choix du futur SAE ; toute refonte du processus, la mission contrôlant l'existant ; les comptes et l'audit légal ; tout essai d'attaque. **Grille de contrôle** : les quatre thèmes et les documents demandés par la région, les principes du RGPD (annexe 3.5) et, comme liste de mesures de référence, l'annexe A d'ISO/IEC 27001:2022 (contrôle d'accès, relations avec les fournisseurs, gestion des changements, gestion des incidents), utilisée comme grille et non comme démarche de certification.

**Trois travaux de contrôle** (a-3 pour les deux premiers, a-4 pour le troisième) :

| Travail | Ce qui est contrôlé et comment | Preuves à réunir |
|---|---|---|
| 1. Fiabilité des listes d'élèves et des horaires | sur un échantillon de circuits (par exemple une dizaine des 160, dont des circuits en retard à la rentrée 2027), rapprochement des élèves du tableur avec le dernier fichier de la région et avec les données de validation du mois ; rapprochement des horaires de passage du logiciel d'exploitation et du SAE ; recherche de la trace des modifications | extraits datés du fichier de la région, du tableur, des validations et des horaires des deux logiciels ; tableau des écarts relevés ; constat de l'absence d'historique des modifications |
| 2. Accès aux données des élèves et conservation | liste des personnes et des comptes qui accèdent au tableur, au dossier partagé et aux circuits dans le logiciel d'exploitation, rapprochée de la liste du personnel à jour (départs, intérimaires) ; inventaire des fichiers d'élèves conservés, par rentrée ; examen du traitement de l'incident n° 6 ; vérification de l'inscription du transport scolaire au registre des traitements | exports des droits et des comptes, liste du personnel à la même date, inventaire des fichiers, registre des traitements tenu par Mme TALMORIN, fiche et courriels de l'incident n° 6, trace de l'information de la région (absente) |
| 3. Disponibilité de l'information en temps réel et encadrement des éditeurs | reconstitution des incidents n° 2 et n° 5 (durée, cause, information du poste de commandement, de la région et des familles) ; demande aux éditeurs du SAE et du logiciel d'exploitation de leurs relevés de disponibilité de 2027 ; examen de leurs engagements (niveau de service, annonce des mises à jour, horaires d'assistance) ; recherche d'une consigne écrite en cas de panne | registre des incidents, relevés des éditeurs, journaux du SAE, extraits des contrats, consignes du poste de commandement ; à défaut, constat de leur absence |

Les preuves sont datées, rattachées à leur source, conservées dans un dossier de travail et assez précises pour qu'un tiers, le cabinet de la région, puisse refaire le contrôle (a-4).

**Calendrier** (a-5) : dix jours de travail par personne, répartis sur onze semaines, avant l'indisponibilité du service du transport scolaire.

| Étape | Période | Contenu |
|---|---|---|
| Cadrage | semaine du mardi 18 avril 2028 (le lundi 17 avril est le lundi de Pâques) | lettre de mission signée par la gérante : objectifs, périmètre, grille, rôles (DSI : pilotage et travaux sur les outils ; Mme ESCOUBRAC : listes et horaires ; Mme TALMORIN : données personnelles), calendrier, accès aux données et aux personnes |
| Prise de connaissance | du lundi 24 avril au vendredi 5 mai | inventaire des applications et des échanges du transport scolaire, lecture du registre des incidents, entretiens avec le service du transport scolaire, le poste de commandement, des chefs de dépôt, l'ESN et les éditeurs |
| Travaux de contrôle | du mardi 9 mai au vendredi 9 juin | travaux 1 à 3, collecte des preuves |
| Analyse et validation | du lundi 12 au vendredi 23 juin | constats validés avec les responsables concernés ; recommandations hiérarchisées |
| Rapport | du lundi 26 au vendredi 30 juin | rapport, plan d'action, dossier de preuves |
| Restitution | jeudi 6 juillet 2028 | présentation au comité de direction, décisions |
| Corrections et préparation | de juillet à septembre 2028 | corrections prioritaires avant et pendant la rentrée, point d'avancement à la mi-septembre, avant l'audit du 2 au 13 octobre 2028 |

**Restitution** (a-5) : un rapport court, organisé par thème de la région (constat, preuve, risque, recommandation, priorité, responsable, échéance) ; une synthèse au comité de direction du 6 juillet 2028, qui arbitre le plan d'action ; le dossier de preuves, conservé.

**Apport pour l'audit de la région** (a-6) :
- **corriger avant d'être audité** : les mesures prioritaires (comptes des personnes parties désactivés, accès au tableur restreint, durée de conservation des fichiers fixée, envoi des fichiers d'élèves sécurisé, règles d'information de la région) sont en place pour la rentrée 2028, que le cabinet observera en octobre ;
- **réunir les documents demandés par la région** : description des applications et des échanges, liste des personnes qui accèdent aux données des élèves, procédures écrites, registre des incidents complété, relevés de disponibilité obtenus des éditeurs ;
- **clarifier les responsabilités** et désigner les interlocuteurs du cabinet, y compris chez les éditeurs ;
- **montrer la maîtrise** : présenter au cabinet les faiblesses identifiées et le plan d'action engagé, plutôt que de les laisser découvrir, renforce la confiance de la région, qui pèse les trois quarts du chiffre d'affaires et dont les conventions s'achèvent en 2031.
La mission ne remplace pas l'audit : le cabinet garde son jugement et peut s'appuyer sur les travaux internes s'ils sont documentés.

**Réponses tolérées**
- Autre découpage des étapes (cadrage, collecte, analyse, restitution) ou autre calendrier, s'il tient dans la fenêtre du 18 avril au 30 juin 2028 et respecte la restitution du 6 juillet.
- Troisième travail portant sur l'organisation et les responsabilités (qui crée, modifie, transmet et protège chaque donnée, éditeurs compris), avec ses preuves (entretiens, documents, contrats).
- Mission confiée en premier rang à la déléguée à la protection des données pour les questions de données, si l'argument de l'indépendance est développé.
- Calendrier présenté sous forme de diagramme de Gantt.

**Erreurs fréquentes**
- *Méthodologie incomplète* : oubli du périmètre, des preuves ou du calendrier (`JUR-A01`).
- *Mission confondue avec l'audit légal des comptes* (`ET-34`) ou avec l'audit de la région ; *contrôle interne confondu avec la mission qui l'évalue* (F10 § 7).
- *Essais d'attaque ou balayages techniques proposés comme travaux* : hors programme.
- *Analyse ou refonte du processus du transport scolaire* à la place du contrôle de l'existant, et *objectifs génériques* sans lien avec les annexes (`JUR-T07`, `JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle interne et audit du SI | définitions, types d'audit, démarche, livrables | F10 § 1.1, § 1.2 et § 2 | notion de cours |
| RGPD | principes de finalité, minimisation, conservation limitée, sécurité, violation de données | `rgpd` ; F15 § 2 et § 6 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | mesures de l'annexe A comme grille de contrôle | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.2 – Les incidents de 2027 et la typologie des risques du système d'information (2 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ». Limites : aucun traitement des risques demandé ; aucune analyse d'impact chiffrée ; aucun essai technique de sécurité ; RGPD en principe.

**Annexes mobilisées** : annexe 3.2 (registre des sept incidents, classement et gravité selon la DSI, remarques), annexe 3.1 (part de la région dans le chiffre d'affaires, convention qui prévoit l'information de la région, audit d'octobre 2028) et annexe 1.1 (9 000 élèves chaque jour d'école, plan « ESTRALVE 2032 » : sécurité des élèves, données partagées avec la région).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Typologie présentée : les quatre catégories définies, avec la remarque qu'un incident peut relever de plusieurs catégories (cause et conséquences) | 0,5 |
| a-2 | Incidents n° 1 à 4 classés, chaque rattachement justifié par un fait de l'annexe | 0,5 |
| a-3 | Incidents n° 5 à 7 classés et justifiés, conséquences métiers relevées | 0,5 |
| a-4 | Catégorie sous-estimée identifiée (risques réglementaires) et justifiée : échelle de la DSI fondée sur la seule interruption, incidents n° 4 et n° 6 notés « faible » sans suite, données de mineurs, région non informée, audit d'octobre et conventions de 2031 | 0,5 |

**Réponse attendue**

Un risque du SI est un événement redouté et incertain qui affecterait les objectifs de l'entreprise ; la **typologie** sert à n'oublier aucune famille de risques et à confier chacune au bon responsable (F12 § 0) (a-1) :

| Catégorie | Définition |
|---|---|
| Cybermenaces | actes malveillants contre le SI : hameçonnage, intrusion, fraude, attaque par un prestataire ou un équipement connecté |
| Défaillances opérationnelles | pannes, erreurs humaines, changements mal maîtrisés, processus défaillants, sans intention de nuire, y compris chez un prestataire |
| Risques réglementaires | manquement à une obligation légale ou contractuelle, notamment de protection des données personnelles |
| Risques métiers | atteinte à l'activité, à la qualité du service, à l'image ou à la relation avec les clients, ici d'abord la région et les familles |

Un même incident peut relever de plusieurs catégories : on le rattache à celle qui exprime son enjeu principal, le plus souvent sa cause, et on signale les autres catégories touchées.

**Classement** (a-2 pour les incidents n° 1 à 4, a-3 pour les n° 5 à 7) :

| N° | Incident | Catégorie principale | Justification | Autres catégories touchées |
|---|---|---|---|---|
| 1 | hameçonnage du chef du dépôt C | cybermenace | acte malveillant d'un tiers qui vole un identifiant, puis utilise le compte pour attaquer 600 destinataires | métier (image auprès des clients du tourisme et des établissements scolaires) ; réglementaire (la messagerie contient des données personnelles) |
| 2 | boîtiers du dépôt D muets deux jours | défaillance opérationnelle | aucune malveillance : mise à jour de l'éditeur diffusée sans annonce et sans essai, dépendance à un prestataire | métier (45 autocars invisibles, écrans éteints sur les deux lignes du dépôt, information des voyageurs dégradée) |
| 3 | tentative depuis le wifi des voyageurs | cybermenace | tentative délibérée d'atteindre la page d'administration du boîtier, rendue possible par un réseau commun à bord ; repérée trois semaines plus tard | métier si elle avait réussi (boîtier atteint et, dans les autocars qui en sont équipés, valideur de la région) |
| 4 | feuille de service envoyée à un conducteur parti | défaillance opérationnelle | départ non répercuté sur les comptes : le processus de départ n'est pas relié au SI | métier (circuits scolaires, arrêts, horaires et code d'accès du parking connus d'un tiers : sécurité des élèves et du dépôt) ; cybermenace possible si l'ancien salarié était malveillant |
| 5 | panne du logiciel d'exploitation le matin de la rentrée | défaillance opérationnelle | indisponibilité du service en ligne chez l'éditeur, assistance fermée avant 8 h, aucun moyen de repli prévu | métier, fortement (12 circuits et environ 700 élèves en retard le jour de la rentrée, image auprès de la région et des familles) |
| 6 | fichier de 48 élèves envoyé à une mauvaise adresse | risque réglementaire | divulgation non autorisée de données personnelles d'élèves mineurs et de leurs familles : violation de données au sens du RGPD, à documenter et, si elle présente un risque, à notifier dans les 72 heures (annexe 3.5) ; information de la région prévue par la convention | défaillance opérationnelle (erreur humaine, envoi non sécurisé) ; métier (confiance de la région et des familles) |
| 7 | paie minorée après une mise à jour | défaillance opérationnelle | changement de l'éditeur non répercuté sur l'interface, sans contrôle des données transmises | métier (70 conducteurs touchés, une centaine d'appels aux chefs de dépôt, climat social) |

**Catégorie sous-estimée** (a-4) : les **risques réglementaires**. L'échelle de gravité de la DSI ne mesure que l'interruption du service : les deux seuls incidents notés « élevée » sont des pannes (n° 2 et n° 5), tandis que l'envoi des données de 48 élèves (n° 6) et l'envoi des circuits à un ancien salarié (n° 4) sont notés « faible », sans suite. Le registre ignore les données personnelles touchées ; l'incident n° 6 n'a été ni documenté comme violation, ni évalué, ni porté à la connaissance de la région, alors que la convention le prévoit. Or ces données concernent des mineurs, la protection des données est l'un des quatre thèmes de l'audit d'octobre 2028, et la région pèse les trois quarts du chiffre d'affaires : un risque réglementaire mal traité devient un **risque métier** majeur, celui de perdre la confiance de la région avant l'échéance des conventions en 2031.

**Réponses tolérées**
- Incident n° 4 classé en risque réglementaire ou en cybermenace (menace interne), si le classement est justifié par l'annexe.
- Incident n° 6 classé en défaillance opérationnelle (erreur humaine, envoi non sécurisé), si sa dimension réglementaire (violation de données personnelles de mineurs) est relevée.
- Catégorie sous-estimée : les cybermenaces (tentative n° 3 jugée « sans conséquence » et repérée par l'éditeur trois semaines plus tard, hameçonnage n° 1 traité par un simple changement de mot de passe), ou les risques métiers, si l'argument s'appuie sur l'annexe ; la note complète de l'item suppose d'avoir relevé la dimension réglementaire de l'incident n° 6.
- Classement présenté sous forme de matrice incidents × catégories.

**Erreurs fréquentes**
- *Classement sans justification*, ou une seule catégorie retenue pour tous les incidents « techniques » (`JUR-T03`).
- *Violation de données confondue avec une simple erreur d'envoi*, sans référence aux principes du RGPD (`JUR-T01`).
- *RGPD confondu avec NIS 2*, ou NIS 2 mobilisé comme obligation de l'entreprise (`ET-10`).
- *Traitement des risques développé* (mesures, plan d'action) alors que la question demande un classement (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI | quatre catégories, menaces (hameçonnage, chaîne d'approvisionnement) | F12 § 0 et § 5 | notion de cours |
| RGPD | violation de données, notification en 72 heures si risque | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |

---

### 3.3 – Règlement, norme et méthode au service du traitement des risques (1,5 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. » (distinction norme, référentiel et solution). Limites : aucune démarche de certification, aucune sanction, aucune analyse juridique ; NIS 2 non mobilisé.

**Annexes mobilisées** : annexe 3.5 (RGPD, ISO/IEC 27001:2022, ISO/IEC 27005:2022, EBIOS Risk Manager) et annexe 3.2 (incidents n° 1 à 7).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | RGPD présenté comme un règlement qui s'impose, avec ce qu'il exige en principe, appliqué aux incidents (n° 6 surtout, n° 1 et n° 4) | 0,5 |
| a-2 | ISO/IEC 27001:2022 présentée comme une norme d'exigences d'application volontaire (système de management fondé sur les risques, annexe A de 93 mesures), avec son apport pour les incidents, sans certification | 0,5 |
| a-3 | Méthode d'analyse des risques (EBIOS Risk Manager ou ISO/IEC 27005) présentée avec son apport (scénarios, écosystème, priorités, plan de traitement), et articulation des trois référentiels | 0,5 |

**Réponse attendue**

Les trois référentiels n'ont pas la même nature : un **règlement** européen est un texte obligatoire, directement applicable, qui s'impose à l'entreprise ; une **norme** est un document d'exigences établi par consensus, que l'entreprise applique volontairement ; une **méthode** est une démarche outillée pour apprécier et traiter les risques, qui ne fixe pas d'exigences par elle-même (F12 § 2).

| Référentiel | Nature | Ce qu'il impose ou apporte | Application aux incidents de 2027 |
|---|---|---|---|
| RGPD (a-1) | règlement (UE) 2016/679, applicable depuis le 25/05/2018 | il **impose** de traiter les données personnelles pour des finalités déterminées, de les limiter au nécessaire, de les conserver pendant une durée limitée et de les protéger par des mesures de sécurité appropriées ; toute violation est documentée et, si elle présente un risque pour les personnes, notifiée à l'autorité de contrôle dans les 72 heures | l'incident n° 6 (données de 48 élèves mineurs et de leurs parents divulguées) aurait dû être documenté et évalué, puis notifié si le risque était avéré ; l'incident n° 1 (messagerie compromise) appelait la même analyse ; l'incident n° 4 révèle un accès non retiré ; les fichiers d'élèves conservés depuis 2019 (annexe 3.1) contredisent la conservation limitée |
| ISO/IEC 27001:2022 (a-2) | norme internationale d'exigences, d'application volontaire | elle **apporte** un cadre de management de la sécurité : politique approuvée par la direction, appréciation et traitement des risques, rôles, amélioration continue ; son annexe A propose 93 mesures organisationnelles, liées aux personnes, physiques et technologiques, parmi lesquelles l'entreprise choisit celles que ses risques justifient | mesures de contrôle d'accès et de gestion des identités (incidents n° 1 et n° 4), de relations avec les fournisseurs et de gestion des changements (n° 2, n° 5 et n° 7), de gestion des incidents (un registre qui évalue aussi les données touchées), de sensibilisation (n° 1 et n° 6), de séparation des réseaux (n° 3) ; aucune certification n'est nécessaire pour s'en servir comme référence, ni pour la présenter à la région |
| EBIOS Risk Manager, version 1.5 (2024), ou ISO/IEC 27005:2022 (a-3) | méthode (EBIOS RM, ANSSI) ; lignes directrices (ISO/IEC 27005) | elles **apportent** la démarche pour identifier, analyser, évaluer et traiter les risques ; EBIOS RM, en cinq ateliers, part des sources de risque et construit des scénarios d'attaque, y compris par l'écosystème, puis un plan de traitement et les risques résiduels acceptés | les incidents viennent surtout de l'écosystème : éditeurs du SAE et du logiciel d'exploitation (n° 2, n° 5, n° 7), voyageurs du wifi (n° 3), anciens salariés et affréteurs (n° 4, annexe 3.3) ; la méthode hiérarchise ces scénarios selon leurs conséquences pour les élèves et pour la région, au lieu de la seule durée de panne |

**Articulation** (a-3) : le RGPD fixe ce que l'entreprise doit obligatoirement protéger et documenter ; la méthode dit quels risques traiter en priorité ; la norme organise ce traitement dans la durée. Pour une PME de 310 salariés avec une DSI de sept personnes, une démarche réaliste consiste à conduire une analyse EBIOS RM ciblée sur le transport scolaire et les autocars connectés, puis à choisir les mesures dans l'annexe A d'ISO/IEC 27001:2022, sans viser de certification.

**Réponses tolérées**
- Candidat qui relève que la notification à l'autorité de contrôle incombe au responsable du traitement et que l'entreprise doit au moins alerter la région sans délai, sans développer le rôle de chaque partie.
- ISO/IEC 27005 retenue plutôt qu'EBIOS RM, si elle est présentée comme des lignes directrices de gestion des risques et appliquée aux incidents.
- Mention du guide d'hygiène informatique de l'ANSSI comme recueil de bonnes pratiques, s'il est distingué d'une norme.
- Présentation sous forme de texte plutôt que de tableau, si les trois natures sont distinguées.

**Erreurs fréquentes**
- *Norme, méthode et solution confondues* (« installer ISO 27001 », « acheter EBIOS ») ; *ISO/IEC 27001 présentée comme une obligation légale* (`ET-01`, `JUR-S06`).
- *Démarche de certification développée*, hors programme ; *sanctions du RGPD détaillées* (`JUR-T07`).
- *NIS 2 mobilisé comme obligation de l'entreprise* ou confondu avec le RGPD (`ET-10`) ; statut d'un texte affirmé sans date (`ET-41`).
- *Référentiels présentés sans lien avec les incidents* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| RGPD | principes, sécurité, violation de données | `rgpd` ; F15 § 6 | applicable depuis le 25/05/2018 |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 | lignes directrices de gestion des risques | `iso_27005_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager, version 1.5 (2024) | méthode en cinq ateliers, écosystème | `ebios_rm_1_5` ; F12 § 2 | en vigueur |

---

### 3.4 – La gestion des identités et des accès (2 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) », ici par la gestion des identités et des accès (cycle de vie des accès, moindre privilège, revues). Limites : aucun produit du marché, aucun paramétrage d'équipement ; ni surveillance, ni continuité d'activité à traiter.

**Annexes mobilisées** : annexe 3.3 (personnes, arrivées et départs, comptes partagés, affréteurs, ESN, DSI, authentification et droits), annexe 3.2 (incidents n° 1 et n° 4) et annexe 1.1 (310 salariés dont 250 conducteurs, DSI de sept personnes, réseau et postes confiés à une ESN).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie (cycle de vie des identités et des droits, référentiel des personnes, rôles, moindre privilège, traçabilité ; identification, authentification et autorisation distinguées) et appliquée aux populations de l'entreprise | 0,5 |
| a-2 | Cycle des arrivées, des mobilités et des départs relié au référentiel des personnes, intérimaires avec date de fin, désactivation le jour du départ, rattrapage des 35 comptes et des 15 boîtes, mobilité du régulateur devenu chef de dépôt | 0,5 |
| a-3 | Fin des comptes partagés (pupitres, consoles du SAE, futurs équipements des conducteurs) et accès propres et limités des affréteurs, en lien avec l'incident n° 1 | 0,5 |
| a-4 | Accès de l'ESN et comptes à privilèges (comptes nominatifs distincts, accès à la demande, traces) et revue périodique des habilitations par les responsables des applications, dont une revue après l'été | 0,5 |

**Réponse attendue**

La **gestion des identités et des accès** organise le cycle de vie des identités numériques et de leurs droits, de la création à la suppression, pour que chaque personne n'accède qu'aux ressources nécessaires à sa fonction (**moindre privilège**), pendant la seule durée de cette fonction, et que chaque action lui soit imputable. Elle distingue l'**identification** (qui est la personne), l'**authentification** (la preuve de cette identité) et l'**autorisation** (les droits accordés) ; elle s'appuie sur un référentiel des personnes, des rôles types, des circuits de demande et de validation, la gestion des comptes à privilèges et des revues périodiques (F12 § 3 ; F10 § 3.1). À Autocars ESTRALVE, elle doit couvrir des populations très différentes : 250 conducteurs sans poste fixe, environ 40 intérimaires ou saisonniers l'été, les salariés du siège et des dépôts, six affréteurs, les techniciens de l'ESN et les éditeurs (a-1).

**Le dispositif proposé** :

1. **Arrivées, mobilités et départs** (a-2) :
   - le référentiel des personnes est tenu par les ressources humaines (logiciel de paie et de gestion des temps pour les salariés, liste des missions pour les intérimaires, avec leur date de fin) ; aucune création ni suppression de compte ne part plus d'un simple courriel ;
   - à l'arrivée, chaque personne reçoit un compte nominatif et les droits d'un rôle type (conducteur, régulateur, chef de dépôt, service du transport scolaire, siège) ; les comptes des intérimaires portent une date d'expiration égale à la fin de leur mission ;
   - à chaque mobilité, les droits du nouveau rôle sont accordés et ceux de l'ancien retirés : le régulateur devenu chef de dépôt en 2026 perd ses droits de régulation ;
   - au départ, tous les comptes (logiciel d'exploitation, messagerie, SAE, futurs équipements des conducteurs) sont désactivés le jour même, ce qui arrête aussi l'envoi automatique des feuilles de service (incident n° 4) ; les 35 comptes et les 15 boîtes de messagerie de personnes parties sont désactivés immédiatement.
2. **Fin des comptes partagés** (a-3) : chaque conducteur ouvre le pupitre du SAE avec un identifiant personnel, par exemple un badge et un code ; chaque régulateur, chef de dépôt et adjoint ouvre la console du SAE avec son propre compte ; les comptes communs à chaque site, inchangés depuis 2015, sont supprimés ; les équipements des conducteurs prévus pour 2029 reçoivent dès leur conception des accès nominatifs. Chaque action redevient imputable à une personne.
3. **Accès des affréteurs** (a-3) : chaque affréteur reçoit un compte propre, nominatif, limité aux services qui lui sont confiés, sans accès aux noms et aux téléphones des conducteurs ni aux autres circuits, et désactivé quand la relation cesse ; l'usage des identifiants des chefs de dépôt cesse, d'autant que ceux du chef du dépôt C ont déjà été victimes d'hameçonnage (incident n° 1).
4. **Accès de l'ESN et comptes à privilèges** (a-4) : chaque technicien de l'ESN dispose d'un compte d'administration nominatif ; l'accès à distance n'est plus permanent mais ouvert à la demande, pour une intervention et une durée limitées, avec une authentification renforcée, et ses connexions sont tracées et conservées ; les éditeurs qui interviennent à distance suivent la même règle. Les sept membres de la DSI utilisent un compte ordinaire pour la messagerie et le travail courant, et un compte d'administration distinct, réservé aux tâches d'administration.
5. **Revue des habilitations** (a-4) : chaque semestre, la DSI extrait la liste des comptes et des droits de chaque application ; le responsable de chaque application la valide (le directeur de l'exploitation pour le logiciel d'exploitation et le SAE, la responsable du transport scolaire pour les données des élèves, la directrice administrative et financière pour la paie et le PGI) ; une revue supplémentaire a lieu à la fin de septembre, après le départ des intérimaires de l'été ; les décisions sont conservées.

**Réponses tolérées**
- Revue annuelle des habilitations, si une revue après l'été est prévue pour les intérimaires.
- Référentiel des personnes tenu dans un annuaire central alimenté par les ressources humaines.
- Identification des conducteurs au pupitre par un code personnel, une carte ou le futur équipement, si elle est nominative.
- Envoi aux affréteurs des seuls services qui les concernent, sans compte dans le logiciel d'exploitation.

**Erreurs fréquentes**
- *Identification, authentification et autorisation confondues* ; *authentification à plusieurs facteurs réduite à un mot de passe complexe* (`ET-28`).
- *Comptes partagés conservés* avec un mot de passe changé, sans rendre les actions imputables (`JUR-S05`).
- *Dispositif réduit à un produit* ou à un paramétrage technique (`JUR-T12`).
- *Intérimaires, affréteurs ou ESN oubliés*, alors que l'annexe 3.3 les cite (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, comptes à privilèges, revues | F12 § 3 ; F10 § 3.1 | notion de cours |

---

### 3.5 – L'architecture de confiance des autocars connectés et des dépôts (1,5 point)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) ». Limites : le modèle Zero Trust est un cadre d'architecture et non un produit ; aucun paramétrage d'équipement ; aucune mise en œuvre technique détaillée.

**Annexes mobilisées** : annexe 3.3 (authentification par mot de passe seul, autocars connectés, flux en clair, réseau des dépôts), annexe 3.2 (incidents n° 1, n° 3 et n° 6) et annexe 3.5 (modèle Zero Trust de l'ANSSI).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Architecture de confiance présentée et modèle Zero Trust situé comme cadre d'architecture et non comme produit ; mesure d'authentification (plusieurs facteurs pour la messagerie, le logiciel d'exploitation et les accès à distance, authentification des boîtiers) reliée à l'incident n° 1 ou au constat des mots de passe seuls | 0,5 |
| a-2 | Mesure de chiffrement (échanges entre les boîtiers et le SAE, échanges de fichiers d'élèves) reliée au constat des flux en clair ou à l'incident n° 6 | 0,5 |
| a-3 | Mesure de segmentation (wifi des voyageurs séparé du boîtier et du valideur ; zones des dépôts séparées entre elles et du siège) reliée à l'incident n° 3 ou au constat du réseau des dépôts | 0,5 |

**Réponse attendue**

Une **architecture de confiance** combine des mesures qui garantissent que seules des personnes et des équipements identifiés et autorisés accèdent aux ressources, par des échanges protégés, dans des zones séparées, de sorte qu'une compromission reste contenue. Le **modèle Zero Trust** (avis de l'ANSSI, 2021, annexe 3.5) en est un **cadre d'architecture**, ni produit ni solution : aucune confiance n'est accordée par défaut parce qu'on se trouve dans l'autocar, au dépôt ou sur le réseau du siège ; chaque accès est authentifié, autorisé et évalué selon son contexte, avec le moindre privilège, une segmentation fine et une surveillance continue ; il se met en place progressivement (F12 § 3). Autocars ESTRALVE fait aujourd'hui l'inverse : des réseaux communs dans les autocars et les dépôts, reliés au siège, où un simple mot de passe ouvre tout.

| Mesure | Contenu | Incident ou constat qui la justifie |
|---|---|---|
| Authentification (a-1) | authentification à plusieurs facteurs de nature différente (mot de passe et code reçu sur le téléphone professionnel, par exemple) pour la messagerie en nuage, le logiciel d'exploitation lorsqu'il est utilisé hors des dépôts, notamment par les affréteurs, et tous les accès d'administration à distance de l'ESN et des éditeurs ; chaque boîtier embarqué est lui-même authentifié par le SAE avant de transmettre | incident n° 1 : le mot de passe saisi sur une fausse page n'aurait pas suffi à ouvrir le compte ; constat de l'annexe 3.3 : toutes les applications s'ouvrent avec un mot de passe seul |
| Chiffrement (a-2) | chiffrement des positions et des messages échangés entre les boîtiers et le SAE, à demander à l'éditeur actuel jusqu'à son remplacement et à exiger du SAE mis en service en 2029 ; fin de l'envoi des fichiers d'élèves par courriel, remplacé par un espace d'échange chiffré, à accès nominatif et journalisé, avec la région et les mairies | constat de l'annexe 3.3 : les échanges circulent en clair sur le réseau mobile ; incident n° 6 : un fichier de 48 élèves envoyé en clair à une mauvaise adresse |
| Segmentation (a-3) | dans l'autocar, le wifi des voyageurs est séparé du réseau du boîtier et du valideur, et la page d'administration du boîtier n'est plus accessible depuis le wifi, en accord avec la région pour le valideur ; dans les dépôts, des zones séparées pour les bureaux, le poste de diagnostic de l'atelier, les bornes de recharge et les caméras, avec des échanges entre zones et vers le siège limités au nécessaire | incident n° 3 : un voyageur a pu tenter d'atteindre le boîtier depuis le wifi ; constat de l'annexe 3.3 : réseau commun dans les dépôts, relié sans séparation au siège, qui permettrait à une attaque de se propager |

Ces trois mesures se complètent : l'authentification ferme la porte d'entrée, le chiffrement protège ce qui circule, la segmentation contient une compromission ; elles s'appuient sur la gestion des identités de la question 3.4 et se demandent à l'ESN et aux éditeurs, sans paramétrage à décrire.

**Réponses tolérées**
- Autre mesure d'authentification nominative au pupitre (badge, carte), si elle est reliée aux comptes partagés de l'annexe 3.3.
- Chiffrement des postes portables ou des futurs équipements des conducteurs, s'il est relié à un constat.
- Segmentation présentée comme une micro-segmentation qui limite les déplacements d'un attaquant d'une zone à l'autre.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit à acheter* ou comme une réponse à tous les risques (`ET-04`, `JUR-S03`).
- *Segmentation du réseau confondue avec la séparation des droits dans une application* (`ET-14`).
- *Mesures techniques détaillées* (description du paramétrage des équipements), hors programme (`JUR-T12`).
- *Mesures sans lien avec un incident ou un constat* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Le modèle Zero Trust (ANSSI, 2021) | cadre d'architecture, ni produit ni solution | `zero_trust_anssi` ; F12 § 3 | en vigueur |
| Architecture de confiance | authentification à plusieurs facteurs, chiffrement, micro-segmentation | F12 § 3 | notion de cours |

---

### 3.6 – La mesure de l'empreinte du numérique (2,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'empreinte ; aucun chiffre d'étude nationale ; aucun cadre de reporting de durabilité appliqué à l'entreprise ; analyse du cycle de vie citée en principe.

**Annexes mobilisées** : annexe 3.4 (mesure existante, équipements et services non pris en compte, données de géolocalisation, questions ouvertes, demande de la gérante), annexe 3.5 (GHG Protocol, méthode Bilan Carbone, EcoIndex) et annexe 1.1 (220 autocars, cinq dépôts, SI et plan « ESTRALVE 2032 », objectif n° 4).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Trois limites de la mesure actuelle, chacune appuyée sur l'annexe 3.4 : périmètre réduit à la salle informatique, usage seul sans fabrication ni fin de vie, méthode non maîtrisée et chiffre présenté comme l'empreinte du numérique | 0,5 |
| a-2 | Démarche : objectif (une référence 2028 et une trajectoire), périmètre défini (équipements et services possédés ou achetés, scopes), réponse argumentée aux questions des valideurs et des bornes de recharge | 0,5 |
| a-3 | Cycle de vie (fabrication, transport, usage, fin de vie ; plusieurs critères), données à collecter et outils (méthode Bilan Carbone ou GHG Protocol, facteurs d'émission, EcoIndex), incertitudes et pilotage | 0,5 |
| a-4 | Premier indicateur complet (formule, source, fréquence, cible, axe), cohérent avec la demande de la gérante | 0,5 |
| a-5 | Second indicateur complet, portant sur un autre levier | 0,5 |

**Réponse attendue**

**Trois limites de la mesure actuelle** (a-1) :
1. **Un périmètre réduit à la salle informatique** : la mesure ignore les 95 postes, les 310 téléphones, les 220 boîtiers, la quarantaine d'écrans aux arrêts, les équipements des conducteurs prévus pour 2029, les réseaux et les services en nuage (logiciel d'exploitation, messagerie et bureautique, site de réservation), c'est-à-dire l'essentiel du numérique d'une entreprise dont les équipements sont dispersés dans 220 autocars et cinq dépôts.
2. **L'usage seul, sans fabrication ni fin de vie** : seule l'électricité consommée est comptée, alors que, pour les terminaux, la fabrication pèse le plus souvent davantage que l'usage (F14 § 1) ; or les postes sont tous remplacés tous les quatre ans quel que soit leur état, et le devenir des 220 boîtiers retirés en 2029 et des postes repris par l'ESN est inconnu.
3. **Une méthode non maîtrisée, un chiffre trompeur** : le calculateur d'un fournisseur ne précise pas son facteur d'émission ; le résultat n'est ni vérifiable ni reproductible, il ne porte que sur le carbone, et, présenté comme « l'empreinte du numérique d'ESTRALVE », ses 2,4 tonnes équivalent CO2 laissent croire au comité de direction que l'enjeu est négligeable.

**La démarche de mesure** (a-2 et a-3) :

| Étape | Contenu appliqué au cas |
|---|---|
| Objectif | donner à la gérante, pour le comité de direction de décembre 2028, une mesure de référence de 2028, assortie de son incertitude, qui serve de point de départ à la trajectoire d'ici 2031 ; pilotage conjoint du responsable qualité-sécurité-environnement et de la DSI |
| Périmètre (a-2) | les équipements et services que l'entreprise possède ou achète pour son SI : salle informatique, postes, téléphones, boîtiers, écrans, futurs équipements des conducteurs, réseaux des dépôts, liaisons mobiles et wifi des autocars, services en nuage ; répartis selon les scopes du GHG Protocol ou de la méthode Bilan Carbone : électricité consommée par la salle informatique, les postes et les écrans aux arrêts (scope 2), fabrication des équipements achetés, services en nuage et fin de vie (scope 3), émissions directes de la salle informatique, comme les fluides de sa climatisation (scope 1). Les **valideurs**, possédés et gérés par la région, sont exclus du périmètre de l'entreprise et signalés à la région, ou comptés à part si l'on retient leur usage à bord ; les **bornes de recharge** relèvent de la flotte, déjà suivie : les compter dans le numérique ferait double emploi ; de même, la consommation des boîtiers, alimentés par l'autocar, est déjà comprise dans celle de la flotte : on compte leur fabrication et leur fin de vie, pas leur usage |
| Cycle de vie (a-3) | raisonner sur tout le cycle de vie, selon les principes de l'analyse du cycle de vie : fabrication, transport, usage, fin de vie ; suivre au moins le climat, et si possible les ressources et les déchets, pour ne pas réduire l'empreinte au carbone |
| Données à collecter (a-3) | inventaire du parc (type, quantité, date d'achat, durée d'usage, devenir) ; consommation de la salle (sous-compteur) et estimation de celle des postes, des boîtiers et des écrans ; données environnementales à demander à l'ESN, aux éditeurs et aux hébergeurs ; volumes de données stockés et copies de sauvegarde (positions conservées depuis 2015) ; facteurs d'émission tirés d'une base reconnue |
| Outils (a-3) | méthode Bilan Carbone ou GHG Protocol pour compter les émissions par scope ; tableau de collecte tenu par la DSI ; EcoIndex pour noter les pages du site de réservation du tourisme, indicateur relatif qui n'est pas une analyse du cycle de vie ; incertitudes et hypothèses écrites, pour que la mesure soit refaite à l'identique chaque année |

**Deux indicateurs** (a-4 et a-5) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du numérique (a-4) | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements mis en service dans l'année (scope 3), de l'électricité consommée par la salle informatique, les postes et les écrans aux arrêts (scope 2) et des services en nuage achetés (scope 3), chaque donnée d'activité étant multipliée par son facteur d'émission | inventaire du parc et factures d'achat, sous-compteur de la salle informatique, données de consommation des équipements, données demandées à l'ESN et aux éditeurs, facteurs d'émission de la méthode retenue | annuelle | mesure de référence sur 2028 présentée en décembre 2028, puis baisse d'au moins 20 % en 2031 | environnement |
| Part des équipements retirés du parc qui sont réemployés ou reconditionnés (a-5) | nombre d'équipements retirés dans l'année et réemployés, donnés ou reconditionnés / nombre total d'équipements retirés dans l'année | inventaire du parc et bordereaux de reprise de l'ESN et des repreneurs | annuelle | au moins 80 % dès 2029, y compris les 220 boîtiers du SAE actuel | environnement |

**Réponses tolérées**
- Autres indicateurs complets et appliqués au cas : durée d'usage moyenne des postes retirés (cible six ans), volume de données de géolocalisation conservé au-delà de la durée fixée (cible nulle), consommation électrique de la salle informatique, note EcoIndex des pages du site de réservation.
- Valideurs inclus dans le périmètre, ou bornes de recharge comptées pour leur seule partie communicante, si le choix est justifié et le double emploi évité.
- Cible de baisse différente, si elle est datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Empreinte du SI limitée à l'électricité*, oubli de la fabrication et de la fin de vie (`ET-38`).
- *Indicateurs génériques ou incomplets* (sans source, fréquence ou cible) (`ET-18`, `JUR-A02`).
- *Chiffre d'étude nationale cité de mémoire* ou facteur d'émission inventé présenté comme réel (F14 § 8).
- *Assujettissement à un cadre de reporting de durabilité recherché*, hors sujet (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| GHG Protocol | scopes 1, 2 et 3 | `ghg_protocol` ; F14 § 4 | en vigueur |
| Méthode Bilan Carbone | comptabilité des émissions, facteurs d'émission | `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | en vigueur |
| Empreinte du numérique et cycle de vie | terminaux, réseaux, centres de données ; fabrication, usage, fin de vie | F14 § 1 | notion de cours |

---

### 3.7 – La trajectoire de réduction de l'empreinte du numérique (1,5 point)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ». Limites : aucun calcul ; aucun choix d'hébergement du futur SAE ; aucun retour sur le choix des équipements des conducteurs.

**Annexes mobilisées** : annexe 3.4 (renouvellement des postes, boîtiers retirés en 2029, positions conservées depuis 2015, salle informatique du siège, services en nuage sans données environnementales, demande de la gérante), annexe 3.3 (remplacement du SAE en 2029) et annexe 1.1 (plan « ESTRALVE 2032 », objectif n° 4).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Sobriété numérique distinguée de la seule économie d'énergie et trajectoire posée (référence 2028, cible et jalons jusqu'en 2031, pilotage par le comité de direction, lien avec l'objectif n° 4 d'« ESTRALVE 2032 ») | 0,5 |
| a-2 | Action sur les équipements et action sur les données, chacune appuyée sur l'annexe 3.4 et assortie de son effet attendu | 0,5 |
| a-3 | Action sur l'hébergement ou les services en nuage, avec son effet attendu et sa limite (déplacement de l'empreinte vers le fournisseur, effet rebond), et suivi par les indicateurs | 0,5 |

**Réponse attendue**

La **sobriété numérique** consiste à interroger d'abord le besoin : renoncer à ce qui n'est pas utile, dimensionner au juste nécessaire, faire durer, avant de chercher à rendre plus efficace ce qui reste. Elle ne se réduit pas à une **économie d'énergie**, qui ne réduit que la consommation pendant l'usage, alors qu'à Autocars ESTRALVE l'empreinte tient aussi au nombre d'équipements fabriqués et au volume de données conservées (F14 § 3). La **trajectoire** part de la mesure de référence de 2028 (question 3.6), fixe une cible pour 2031, par exemple une baisse d'au moins 20 %, et des jalons annuels ; elle est portée par la DSI avec le responsable qualité-sécurité-environnement, revue chaque année par le comité de direction et inscrite dans l'objectif n° 4 du plan « ESTRALVE 2032 » (a-1).

| Année | Action | Effet attendu |
|---|---|---|
| 2028-2029 | **Équipements** (a-2) : remplacer les postes selon leur état et non plus tous les quatre ans, avec un objectif de six ans d'usage, en réparant et en achetant du reconditionné quand c'est possible, ce qui suppose de revoir la règle du contrat de l'ESN ; organiser le réemploi ou le reconditionnement des 220 boîtiers retirés en 2029 et des postes repris, avec une preuve de leur devenir ; exiger durabilité, réparabilité et reprise pour les équipements des conducteurs prévus en 2029, quel que soit le choix | environ un tiers de postes achetés en moins chaque année (de l'ordre de 16 au lieu de 24 pour 95 postes), donc moins d'émissions de fabrication (scope 3) et moins de déchets |
| 2028-2029 | **Données** (a-2) : fixer, avec la déléguée à la protection des données et le poste de commandement, une durée de conservation des positions détaillées adaptée à leur usage (quelques mois, puisqu'elles ne sont jamais consultées au-delà de trois mois, sauf réclamation ou accident, dont les données sont alors gardées à part), puis des données agrégées et anonymisées ; purger l'historique depuis 2015 et limiter le nombre de copies | moins de stockage et de sauvegardes, donc moins de serveurs et de disques à acheter et à alimenter ; respect du principe de conservation limitée du RGPD |
| 2029-2031 | **Hébergement** (a-3) : avec l'arrêt du SAE actuel en 2029, dont les serveurs quittent la salle, regrouper les serveurs restants de la salle informatique (PGI, fichiers, sauvegardes), puis choisir entre une salle réduite et un hébergement externe retenu sur des critères environnementaux (efficacité énergétique du centre de données, mesurée notamment par le PUE, électricité bas carbone, localisation dans l'Union européenne, données d'émissions fournies) ; exiger de tous les fournisseurs de services en nuage les données environnementales de leurs services | moins d'électricité et de climatisation au siège ; une empreinte des services en nuage enfin mesurable |

La migration vers un hébergeur ne réduit l'empreinte que si elle est mesurée : elle peut la **déplacer** vers le scope 3 du fournisseur, et un service plus facile à étendre peut entraîner davantage d'usages (**effet rebond**). Le suivi annuel par les deux indicateurs de la question 3.6 permet de vérifier que la trajectoire est tenue (a-3).

**Réponses tolérées**
- Autre action sur les équipements (durée d'usage des téléphones, écrans aux arrêts), si son effet est expliqué.
- Action sur les services en nuage plutôt que sur la salle (choix des offres, suppression des services inutilisés, critères environnementaux dans les contrats), si elle est appliquée au cas.
- Cible de baisse différente, datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie* ; actions limitées à des gestes d'extinction (`ET-12`).
- *Migration vers le nuage présentée comme toujours plus sobre*, sans mesure ni effet rebond (F14 § 5) ; *empreinte réduite à l'électricité* (`ET-38`).
- *Actions génériques*, sans effet attendu ni lien avec l'annexe 3.4 (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Sobriété numérique et actions | durée de vie, réemploi, données, hébergement | F14 § 3 et § 5 | notion de cours |
| RGPD | conservation limitée des données | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| GHG Protocol | scope 3 des services achetés | `ghg_protocol` ; F14 § 4 | en vigueur |
