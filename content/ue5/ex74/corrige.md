# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 74 — Dossier 2 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1 à 4, modèle conceptuel, cardinalités et règles de passage ; § 6, entrepôt de données ; § 7, interopérabilité ; § 8.1, rôles ; § 8.4, cycle de vie ; § 8.6, valeur et monétisation des données), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 3, indicateurs ; § 4, qualité d'un extrait ; § 5, représentations et biais), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI ; § 3.1, coût complet et coûts cachés ; § 4, indicateurs à cinq champs), F15 RGPD opérationnel (§ 2, registre des traitements ; § 4, protection des données dès la conception ; § 5, prestataires), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèle logique exécuté, indicateurs, référentiels datés, calculs de tête, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les séances et les ventes | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 Les échanges avec les distributeurs et les plateformes | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 1,5 |
| 2.3 L'occupation des salles | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 Les données des abonnés | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.e` Aspects réglementaires (RGPD, archivage légal) et monétisation des données | 2 |
| 2.5 Le coût des bornes et le contrôle de gestion du système d'information | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI ; `3.1.b` Fondamentaux du contrôle de gestion appliqué aux SI | 3 |
| **Dossier 2 – Organiser, exploiter et valoriser les données des séances et des spectateurs, et maîtriser les coûts de la vente** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, interopérabilité et ses plans, chaîne de traitement et nettoyage, choix d'une représentation, cycle de vie, principes du RGPD, valeur d'usage et valeur d'échange, coût complet et coûts cachés, centres de responsabilité et imputation, indicateur à cinq champs) environ 3,5 points (les items 2.1-1 et 2.1-4, et la moitié des items 2.2-1, 2.3 a-1, 2.3 c-1, 2.4 a-1, 2.4 a-2, 2.5 a-1, 2.5 b-1 et 2.5 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 9,5 points, soit environ 73 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – Les séances et les ventes (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (neuf entités, sept associations hiérarchiques dont une à cardinalité minimale nulle du côté 1, une association plusieurs à plusieurs porteuse d'un attribut), puis usage du modèle pour répondre à un besoin de pilotage. Aucune requête ; modèle physique seulement nommé ; ni tarif, ni canal, ni plateforme, ni confiserie en entités.

**Annexes mobilisées** : annexe 2.1 (besoin de Mme MARCASSOL ; règles de gestion RG1 à RG8) ; annexe 1.1 (dix-huit cinémas, 150 salles dont 12 premium, carte « ALVERDAN Illimité », billetterie unique GUICHÈNE) ; annexe 2.3 A (capacités des salles non mises à jour, invitations et annulations comptées différemment).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Neuf entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG8, sans attribut répété ni calculé ; version dans la séance et non dans le film, format et capacité dans la salle, statut et tarif dans le billet, canal dans la vente | 0,5 |
| 2 | Six associations hiérarchiques à cardinalité 1,1 (distribuer, appartenir, projeter, avoir lieu, comprendre, donner accès), avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles | 0,5 |
| 3 | Association régler (billet 0,1, abonné 0,n) et association plusieurs à plusieurs réserver, porteuse du montant facturé, avec leurs cardinalités | 0,5 |
| 4 | Règles de passage énoncées ; modèle logique de dix tables : clés primaires, clés étrangères (#), clé étrangère facultative #num_carte dans Billet, table Reservation à clé composée | 0,5 |
| b | Chemin du taux d'occupation dans le modèle (billets valides d'une séance rapportés à la capacité de sa salle, puis regroupement par film, format, créneau, type de jour et cinéma) ; une condition de fiabilité | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour les associations régler et réserver) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Distributeur** (<u>code_distributeur</u>, raison_sociale, courriel_declarations) (RG1) ;
- **Film** (<u>code_film</u>, titre, type_film, duree_minutes, date_sortie) (RG2) ;
- **Cinéma** (<u>code_cinema</u>, nom_cinema, ville, statut_cinema) (RG3) ;
- **Salle** (<u>code_salle</u>, numero_salle, capacite, format) (RG3) ;
- **Séance** (<u>num_seance</u>, date_seance, heure_seance, version) (RG4) ;
- **Vente** (<u>num_vente</u>, date_heure_vente, canal) (RG5) ;
- **Billet** (<u>num_billet</u>, tarif, prix, statut_billet) (RG6) ;
- **Abonné** (<u>num_carte</u>, nom, prenom, courriel, date_adhesion, date_resiliation) (RG7) ;
- **Privatisation** (<u>num_privatisation</u>, date_privatisation, heure_debut, heure_fin, client, objet) (RG8).

Quatre choix font la qualité du modèle :
- la **version** appartient à la séance, et non au film : un même film est projeté en version française dans une séance et en version originale sous-titrée dans une autre (RG4) ; placée dans le film, elle obligerait à créer deux films ;
- le **format** et la **capacité** appartiennent à la salle : ce sont eux qui donnent le format d'une séance et le nombre de fauteuils offerts ;
- le **créneau** (matin, après-midi, début ou fin de soirée) et le **type de jour** ne sont pas stockés : ils se déduisent de l'heure et de la date de la séance ; de même, le montant d'une vente se déduit des prix de ses billets ;
- le **montant facturé** d'une privatisation n'appartient ni à la privatisation ni à la salle : il dépend du couple privatisation-salle, c'est un attribut d'association.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| distribuer | Film **1,1** — Distributeur **1,n** | un film est distribué par un seul distributeur ; un distributeur n'est enregistré qu'avec son premier film (RG1, RG2) |
| appartenir | Salle **1,1** — Cinéma **1,n** | une salle appartient à un seul cinéma ; un cinéma comprend plusieurs salles (RG3) |
| projeter | Séance **1,1** — Film **0,n** | une séance projette un seul film ; un film annoncé peut n'avoir encore aucune séance (RG4) |
| avoir_lieu | Séance **1,1** — Salle **0,n** | une séance a lieu dans une seule salle ; une salle fermée pour travaux peut n'en avoir aucune (RG4) |
| comprendre | Billet **1,1** — Vente **1,n** | un billet appartient à une seule vente ; une vente comprend au moins un billet (RG5, RG6) |
| donner_acces | Billet **1,1** — Séance **0,n** | un billet donne accès à une seule séance ; une séance peut n'avoir vendu aucun billet (RG6) |
| regler | Billet **0,1** — Abonné **0,n** | un billet au tarif abonné est réglé par une seule carte, les autres par aucune ; un nouvel abonné peut n'avoir encore réglé aucun billet (RG7) |
| reserver (montant_facture) | Privatisation **1,n** — Salle **0,n** | une privatisation réserve une ou plusieurs salles ; une salle peut être privatisée plusieurs fois, ou jamais ; le montant dépend du couple (RG8) |

**Le modèle logique** (0,5 pt pour les règles et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (distribuer, appartenir, projeter, avoir_lieu, comprendre, donner_acces, regler), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est obligatoire si la cardinalité est 1,1, facultative (valeur nulle admise) si elle est 0,1 : c'est le cas de #num_carte dans Billet ;
3. une association dont toutes les pattes ont une cardinalité maximale n (reserver) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; son attribut devient une colonne de cette table.

- Distributeur (<u>code_distributeur</u>, raison_sociale, courriel_declarations)
- Film (<u>code_film</u>, titre, type_film, duree_minutes, date_sortie, #code_distributeur)
- Cinema (<u>code_cinema</u>, nom_cinema, ville, statut_cinema)
- Salle (<u>code_salle</u>, numero_salle, capacite, format, #code_cinema)
- Seance (<u>num_seance</u>, date_seance, heure_seance, version, #code_film, #code_salle)
- Vente (<u>num_vente</u>, date_heure_vente, canal)
- Billet (<u>num_billet</u>, tarif, prix, statut_billet, #num_vente, #num_seance, #num_carte)
- Abonne (<u>num_carte</u>, nom, prenom, courriel, date_adhesion, date_resiliation)
- Privatisation (<u>num_privatisation</u>, date_privatisation, heure_debut, heure_fin, client, objet)
- Reservation (<u>#num_privatisation, #code_salle</u>, montant_facture)

Les cardinalités minimales 1 (une vente comprend au moins un billet, un cinéma au moins une salle, une privatisation au moins une salle) ne se traduisent pas par une clé : elles se contrôlent à la saisie. La règle « les salles d'une même privatisation appartiennent au même cinéma » se contrôle aussi à la saisie. Le modèle physique (types, index sur les clés étrangères, dont #num_seance dans Billet, que le calcul de l'occupation sollicite à chaque séance) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse au besoin de Mme MARCASSOL*

**Le chemin** (0,5 pt avec la condition) : pour chaque séance, on compte les billets dont le statut est « valide » (table Billet, #num_seance), et on les rapporte à la capacité de la salle où elle a eu lieu (Seance, #code_salle, puis Salle, capacite) : c'est le taux d'occupation de la séance, fauteuils occupés sur fauteuils offerts. On regroupe ensuite les séances par **film** (Seance, #code_film), par **format** (Salle, format), par **créneau** et par **type de jour** (déduits de heure_seance et de date_seance) et par **cinéma** (Salle, #code_cinema) : le taux d'un regroupement rapporte la somme des billets valides à la somme des capacités de ses séances, et non la moyenne des taux. Le même modèle donne le type de film (Film, type_film), la version (Seance) et le canal de vente (Vente), utiles pour les décisions de programmation.

**Une condition** de fiabilité parmi :
- une **définition commune du billet compté** : les billets annulés sont exclus, les invitations comptées comme fauteuils occupés mais distinguées par leur tarif, une vente en ligne retirée en caisse ne crée pas de second billet (annexe 2.3 A) ;
- des **capacités à jour** : la capacité d'une salle rénovée doit être modifiée dans la table Salle le jour de sa réouverture (neuf salles ne le sont pas, annexe 2.3 A) ;
- **toutes les ventes enregistrées dans la même base, en temps réel**, y compris celles des plateformes de réservation, avec leur canal : c'est ce que permettra GUICHÈNE, à condition que la programmation valide le modèle avant son paramétrage ;
- les **privatisations** tenues à part : une salle privatisée n'offre pas de fauteuils au public sur ce créneau ; elle ne doit pas apparaître comme une séance vide.

**Réponses tolérées**
- Entité Carte distincte de l'entité Abonné, reliée par une association 1,1 – 1,1, si le candidat justifie le choix (une carte remplacée en cas de perte) ; dix entités et onze tables.
- Créneau stocké comme attribut de la séance, si le candidat indique qu'il est déduit de l'heure.
- Attribut montant_total dans Vente, s'il est signalé comme calculé et conservé pour la rapidité.
- Plateforme de réservation traitée en entité reliée à la vente, malgré la consigne, si elle est justifiée par les déclarations des ventes de chaque plateforme ; aucune pénalité, aucun bonus.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour reserver.
- *Version placée dans le film* — le même film devrait être créé deux fois, et ses entrées seraient éclatées.
- *Billet relié directement à la salle ou au film* — la séance est le pivot : sans elle, ni l'heure, ni la date, ni le format ne sont connus pour un billet.
- *Clé étrangère #num_carte déclarée obligatoire* — elle empêcherait d'enregistrer les billets payés sans carte, soit la grande majorité.
- *Montant facturé placé dans la privatisation* — il ne peut alors prendre qu'une valeur pour plusieurs salles.
- *Requête écrite* (`JUR-T07`) — aucune requête n'est demandée.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Taux d'occupation : indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.2 – Les échanges avec les distributeurs et les plateformes (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », interopérabilité sur les plans technique, syntaxique, sémantique et organisationnel, rôle d'une API et d'un format ouvert et normalisé, sans détail de protocole. Limites : le programme exclut l'approfondissement technique des échanges et veut l'interopérabilité traitée « à la fois sur le plan technique et sur le plan organisationnel » ; aucun format réel de la profession, aucune réglementation des déclarations d'entrées, aucun code.

**Annexes mobilisées** : annexe 2.2 (déclarations hebdomadaires ressaisies, 60 distributeurs, 350 déclarations par semaine, écarts réclamés par MORLAVINE Films et ESTRELON Distribution, demande de MORLAVINE Films ; contingents et fichiers de SORTÉLIA et TICKORAL, 45 séances survendues ; API de GUICHÈNE) ; annexe 2.6 (plans de l'interopérabilité, API, format ouvert) ; annexe 1.1 (part des recettes reversée aux distributeurs, quatre logiciels de billetterie).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Interopérabilité définie ; trois défauts tirés de l'annexe 2.2, chacun rattaché à un plan (syntaxique, sémantique, technique ou organisationnel) et à sa conséquence | 0,5 |
| 2 | Solution pour les distributeurs : déclarations produites par la billetterie unique, format ouvert et commun, définitions communes, transmission automatique au moins quotidienne par API ou dépôt automatique, contrôle avant envoi | 0,5 |
| 3 | Solution pour les plateformes : disponibilités et ventes échangées en temps réel par API, contingent remplacé par les places réellement libres ; organisation : propriétaires des flux, contrat d'interface, traitement des écarts | 0,5 |

**Réponse attendue**

L'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans ressaisie (annexe 2.6 ; F07 § 7). Elle se joue sur quatre plans : technique (la façon d'échanger, par exemple une API), syntaxique (un format commun), sémantique (des données qui ont le même sens pour tous) et organisationnel (qui transmet quoi, quand, et qui traite les écarts). Pour CINÉMAS ALVERDAN, l'enjeu est financier (la moitié des recettes de billetterie revient aux distributeurs) et commercial (des spectateurs refusés en salle).

**Trois défauts** (0,5 pt), parmi :
1. **Une ressaisie dans autant de modèles de tableurs que de distributeurs** — plan **syntaxique** et **technique** : environ 350 déclarations par semaine, préparées à la main et envoyées par courriel, soit une demi-journée par cinéma et par semaine ; chaque ressaisie est une source d'erreur, et le distributeur doit à son tour ressaisir ce qu'il reçoit.
2. **Des données qui n'ont pas le même sens** — plan **sémantique** : entrées par séance ou par jour, invitations comptées ou omises, billets en ligne comptés deux fois dans un cinéma racheté ; d'où les 800 entrées d'écart réclamées par MORLAVINE Films et trois semaines de rapprochement, et la contestation d'ESTRELON Distribution. Un écart sur les entrées est un écart sur les sommes reversées, et il entame la confiance des distributeurs.
3. **Des ventes des plateformes connues le lendemain** — plan **technique** et **organisationnel** : un fichier par jour, dans le format de chaque plateforme, ressaisi en caisse ; la billetterie ignore pendant une journée les places vendues par SORTÉLIA et TICKORAL : 45 séances survendues et environ 300 spectateurs replacés ou remboursés, les soirs de forte affluence. À l'inverse, le contingent fixe de 20 places fait afficher « complet » alors que la salle a des places : des ventes perdues. La ressaisie en caisse fausse en outre la part des canaux (annexe 2.3 D).

**Pour les distributeurs** (0,5 pt) :
- **source unique** : les déclarations sont produites automatiquement par GUICHÈNE à partir des billets, et non plus ressaisies par les cinémas ;
- **format ouvert, normalisé et commun** à tous les distributeurs (une même structure : cinéma, salle, séance, film, entrées par tarif, invitations à part, annulations déduites, recettes), plutôt qu'un modèle par distributeur, de préférence un format déjà partagé par la profession s'il existe, sans dépendre d'un éditeur ;
- **définitions communes** écrites dans un dictionnaire de données et convenues avec les distributeurs : ce qu'est une entrée, une invitation, une annulation ; c'est le plan sémantique, que la technique ne règle pas ;
- **transmission automatique, au moins quotidienne**, par une API que le distributeur interroge ou par un dépôt automatique de fichier, comme le demande MORLAVINE Films ; un relevé hebdomadaire validé reste la référence pour les reversements ;
- **contrôle avant envoi** (cohérence entre billets vendus et entrées déclarées) et journal des envois.

**Pour les plateformes de réservation** (0,5 pt avec l'organisation) :
- **échange en temps réel par API** : la plateforme interroge les places réellement disponibles avant chaque vente, et la vente est enregistrée immédiatement dans GUICHÈNE, avec le canal « plateforme » et le nom de la plateforme ; plus de fichier du lendemain ni de ressaisie, donc plus de survente ;
- le **contingent fixe disparaît** au profit des places libres, éventuellement plafonnées par séance : la plateforme ne refuse plus de vendre une salle à moitié vide.

**L'organisation** (plan organisationnel) : un propriétaire de chaque flux (la direction de la programmation pour les déclarations, la direction du marketing et de la relation avec les spectateurs pour les plateformes), la DSI qui exploite les interfaces ; avec chaque partenaire, un **contrat d'interface** (données échangées, format, fréquence, disponibilité, sécurité des accès, procédure de traitement des écarts et des réclamations, interlocuteurs) ; un catalogue des flux. La mise en œuvre suit le déploiement de GUICHÈNE en 2028, ce qui permet de répondre à MORLAVINE Films avant 2029.

**Réponses tolérées**
- Trois plans seulement (technique, sémantique, organisationnel), si le format est traité avec la technique.
- XML ou JSON cités comme exemples de formats ouverts, sans détail.
- Échange de données informatisé (EDI) proposé pour les distributeurs, si la normalisation et la fréquence sont traitées.
- Portail mis à disposition des distributeurs, en complément de l'API, pour qu'ils consultent leurs entrées.
- Défaut « pas de responsable des échanges » retenu à la place d'un autre, s'il est tiré de l'annexe.

**Erreurs fréquentes**
- *Interopérabilité seulement technique* (`ET-36`) — « il suffit d'une API » : sans définitions communes, l'API transmettrait plus vite les mêmes écarts.
- *Détail technique des échanges* (`JUR-T07`) — authentification, méthodes d'appel, schémas : non demandés.
- *Réglementation des déclarations d'entrées ou partage des recettes analysé* — hors attente ; les demandes des distributeurs sont des faits.
- *Format propre à CINÉMAS ALVERDAN imposé aux 60 distributeurs* — il reproduit le défaut inverse ; le format doit être commun et ouvert.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité : plans technique, syntaxique, sémantique, organisationnel ; API ; formats ouverts ; contrat d'interface | définitions | F07 § 7 ; annexe 2.6 | notion de cours |
| Dictionnaire de données | définition | F07 § 1 | notion de cours |

---

### 2.3 – L'occupation des salles (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », nettoyage décrit et non exécuté ; `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation », constats reliés aux décisions de programmation ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucune approche prédictive ; aucun choix d'outil décisionnel ; les chiffres se lisent.

**Annexes mobilisées** : annexe 2.3 (production des chiffres et trois défauts ; taux d'occupation par créneau et type de jour, par format, par type de film ; canaux ; position de M. CALMONDE) ; annexe 2.6 (chaîne de traitement, moyenne et sous-groupes, corrélation et causalité) ; annexe 1.1 (« Écrans 2030 » : 7 millions de spectateurs, formats premium, événements ; horaires de 10 h à minuit) ; annexe 2.1 (besoin de la programmation).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne décrite de la collecte à la restitution, appliquée au cas (sources, nettoyage, entrepôt, analyse, restitution, fréquence, rôles) | 0,5 |
| a-2 | Règles de nettoyage pour deux défauts, appliquées aux faits de l'annexe | 0,5 |
| a-3 | Règle de nettoyage pour le troisième défaut ; correction à la source plutôt qu'en aval | 0,5 |
| b-1 | Premier constat argumenté par croisement et relié à une décision de programmation | 0,5 |
| b-2 | Deuxième et troisième constats argumentés par croisement et reliés à une décision | 0,5 |
| b-3 | Affirmation de M. CALMONDE appréciée : vraie pour les matins de semaine hors vacances, fausse pour ceux du mercredi, du week-end et des vacances ; après-midi et fins de soirée de semaine ; prudence sur les chiffres | 0,5 |
| c-1 | Représentation choisie et justifiée (carte de chaleur créneau × jour, ou barres groupées avec repère du réseau) | 0,5 |
| c-2 | Diagnostic en cinq lignes au plus, chiffré et relié à « Écrans 2030 » | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – La chaîne de traitement et le nettoyage*

**La chaîne de traitement** (0,5 pt) transforme des données brutes en information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (annexe 2.6 ; F08 § 1). Elle est une démarche, avec des règles et des responsables, et non un outil. Appliquée à la fréquentation :

| Étape | Aujourd'hui | Demain |
|---|---|---|
| Collecte | dix-huit extractions de quatre logiciels, fichiers de l'agence et du fabricant des bornes, une fois par mois | extraction automatique, chaque nuit, des billets, des séances et des salles de GUICHÈNE (dès 2028 ; d'ici là, des quatre billetteries), avec le canal et le statut de chaque billet |
| Nettoyage | à la main, dans un tableur, environ quatre jours par mois | règles écrites et automatisées (ci-dessous), journal des lignes rejetées ou corrigées, renvoyé aux cinémas |
| Structuration | un tableur | un entrepôt de données organisé en faits (billets valides et fauteuils offerts par séance) et en dimensions (film, salle et format, cinéma, date et type de jour, créneau, canal), historisé |
| Analyse | consolidation de totaux | taux d'occupation par croisement de dimensions, comparaison avec la semaine précédente et avec le réseau |
| Restitution | un tableau vers le 20 du mois suivant | tableau de bord mis à jour chaque matin pour la programmation (décisions du mardi) et les directeurs de cinéma, synthèse mensuelle pour le comité de direction |

Les rôles : la direction de la programmation est propriétaire des définitions (séance, billet compté, taux d'occupation), le contrôleur de gestion en est l'intendant, la DSI exploite la chaîne.

**Trois règles de nettoyage** (0,5 pt pour deux règles justes, 0,5 pt pour la troisième et la correction à la source) :
1. **Doublons** : un billet est identifié par son numéro unique ; un billet vendu en ligne puis retiré en caisse reste un seul billet, dont seul le statut change (« retiré ») ; à la consolidation, les lignes qui portent le même numéro de billet, ou la même vente pour la même séance, ne sont comptées qu'une fois, et le fichier de l'agence ne sert plus qu'au contrôle. Environ 30 000 billets en 2026, de l'ordre de 0,5 % du réseau, mais concentrés dans cinq cinémas, dont ils gonflent l'occupation et les déclarations.
2. **Invitations et annulations** : une règle unique pour les dix-huit cinémas : les billets annulés et remboursés sont exclus de l'occupation et des recettes ; les invitations comptent comme fauteuils occupés, mais restent identifiées par leur tarif et à prix nul, pour être isolées dans les recettes et dans les déclarations.
3. **Films et séances codés différemment** : un référentiel unique des films (un code par film, la version portée par la séance, et non par le titre) et des salles ; une table de correspondance entre les codes des quatre logiciels et ce code unique, le temps de la transition ; l'heure des séances convertie dans un format horaire unique, puis rattachée à un créneau par une règle écrite (matin : 10 h – 13 h, etc.). Les 3 000 lignes recodées à la main disparaissent.

Quatrième défaut acceptable à la place d'un des trois : **capacités des salles** périmées : une liste des salles tenue par la direction du patrimoine et des travaux, mise à jour à chaque réouverture, seule source de la capacité.

Dans tous les cas, la correction se fait **à la source** (une saisie unique dans GUICHÈNE, un référentiel commun des films et des salles) plutôt qu'en aval, dans le tableur : nettoyer chaque mois les mêmes erreurs coûte plus cher que les empêcher.

*2.3 b) – Trois constats et l'affirmation de M. CALMONDE*

**Trois constats** parmi les suivants (0,5 pt pour le premier, 0,5 pt pour les deux autres : les informations croisées, leur interprétation et la décision de programmation) :

1. **Les fauteuils vides sont surtout en semaine, l'après-midi et en fin de soirée, bien plus que le matin.** La semaine porte 56 % des séances à 11 % d'occupation, contre 29 % le week-end. Au sein de la semaine, les matins sont les plus vides (3 %), mais ils ne font que 6 % des séances ; les après-midi de semaine, à 10 %, en font 24 %, quatre fois plus, et les fins de soirée de semaine, à 9 %, 11 %. *Décision* : réduire d'abord le nombre de séances l'après-midi et en fin de soirée en semaine (moins de films projetés en même temps, moins de salles ouvertes), et réserver une partie de ces créneaux à des propositions ciblées (séances pour les seniors, ciné-clubs, événements).

2. **Le premium et les événements remplissent, mais l'offre est trop rare.** Les salles premium font 8 % des séances et 19 % des spectateurs, à 43 % d'occupation, et 85 % le samedi en début de soirée : la demande y dépasse presque l'offre. Les événements font 2 % des séances pour 6 % des spectateurs, à 55 %, mais sept cinémas n'en ont organisé aucun : ils se décident cinéma par cinéma. *Décision* : plus de séances premium aux heures fortes, et un programme d'événements construit par la programmation pour les dix-huit cinémas, placé sur les soirs creux de la semaine, conformément au premier objectif d'« Écrans 2030 » (formats premium, événements).

3. **Le film d'auteur occupe beaucoup de séances pour peu de spectateurs.** Il fait 33 % des séances et 16 % des spectateurs, à 9 % d'occupation, contre 25 % pour le grand film populaire (40 % des séances, 55 % des spectateurs). *Décision* : moins de séances par film d'auteur, dans des salles plus petites, à des horaires choisis selon son public, plutôt que la suppression, qui priverait le réseau d'un public fidèle ; à vérifier par cinéma, car la moyenne peut masquer des écarts.

4. **Le film pour enfants dépend du calendrier.** 30 % d'occupation le mercredi et le week-end, 6 % en semaine hors vacances scolaires : *décision* : concentrer les films pour enfants sur le mercredi, le week-end et les vacances scolaires.

**L'affirmation de M. CALMONDE** (0,5 pt) n'est vraie qu'en partie :
- **vraie pour les matins de semaine hors vacances** : 2 % d'occupation (3 % sur l'année), quelques spectateurs par séance ; les supprimer, ou les réserver à des propositions ciblées (séances scolaires, séances pour les seniors), est fondé ;
- **fausse pour les matins du mercredi et du week-end** : 16 % et 20 %, autour du taux du réseau (18 %), avec les films pour enfants ; ils attirent plusieurs fois plus de spectateurs que les matins de semaine ; et pendant les vacances scolaires, les matins de semaine montent à environ 6 %, le triple, avec les films pour enfants ;
- le chiffre « matin : 11 % » est une **moyenne qui masque des écarts** entre sous-groupes (annexe 2.6) : c'est elle qui fonde l'affirmation ; supprimer tous les matins ferait perdre le public familial, que « Écrans 2030 » veut reconquérir ;
- les **créneaux faibles qui pèsent le plus** ne sont pas les matins (6 % des séances), mais l'après-midi et la fin de soirée en semaine (24 % et 11 % des séances, à 10 % et 9 %) ;
- les chiffres eux-mêmes sont **fragiles** (doublons, invitations et annulations, capacités de 2019) : les écarts entre créneaux sont assez nets pour conclure, pas pour trancher cinéma par cinéma ;
- l'économie d'énergie et de personnel invoquée n'est pas chiffrée par l'annexe : à vérifier avant de décider.

Conclusion : supprimer ou transformer les matins de semaine hors vacances, garder ceux du mercredi, du week-end et des vacances, qui accueillent les familles et les films pour enfants, et revoir d'abord les après-midi et les fins de soirée de semaine.

*2.3 c) – La représentation et le diagnostic*

**La représentation** (0,5 pt) : une **carte de chaleur** (matrice colorée) croisant les quatre créneaux et les trois types de jour, chaque case colorée selon son taux d'occupation, avec la valeur inscrite et la part des séances en étiquette ; elle montre d'un coup d'œil où sont les fauteuils vides (semaine : matins, après-midi et fins de soirée) et où sont les fauteuils pleins (week-end, début de soirée). Des **barres groupées** du taux par créneau, une barre par type de jour, avec une ligne horizontale au taux du réseau (18 %), sont équivalentes. Une note signale les limites des chiffres. À éviter : un secteur, de la 3D, des valeurs sans le taux du réseau, ou les seules moyennes par créneau, qui reproduisent l'erreur de M. CALMONDE.

**Le diagnostic** (0,5 pt, cinq lignes au plus) :

<!-- note -->
En 2026, 18 % des fauteuils offerts ont été occupés. La semaine pèse 56 % des séances à 11 % ; après-midi (24 % des séances, 10 %) et fins de soirée (11 %, 9 %) de semaine sont les créneaux faibles qui pèsent le plus, loin devant les matins de semaine (6 %, 3 %). Les matins du mercredi et du week-end (16 % et 20 %) sont à garder. Premium (43 %) et événements (55 %) sont trop rares. Réduire l'offre de semaine, développer premium et événements.
<!-- /note -->

**Réponses tolérées**
- Chaîne présentée sous la forme collecte, ETL, entrepôt, restitution, si le nettoyage y figure.
- Règles de nettoyage plus simples (« dédoublonner sur le numéro de billet »), si elles sont précises et appliquées aux faits.
- Autres constats (part des ventes en ligne le samedi soir, poids du début de soirée), s'ils croisent au moins deux informations de l'annexe et débouchent sur une décision.
- Appréciation plus favorable à M. CALMONDE, si elle se limite aux matins de semaine et s'appuie sur les chiffres.
- Barres empilées ou tableau à mise en forme conditionnelle, si le choix est justifié par le message.

**Erreurs fréquentes**
- *Chaîne réduite à un outil* (`ET-05`, `JUR-D02`) — « il faut un logiciel de tableaux de bord » sans définitions communes ni nettoyage à la source.
- *Nettoyage par suppression* — supprimer les invitations ou les lignes douteuses sans règle ni journal.
- *Moyenne lue sans les sous-groupes* (`JUR-D06`) — accepter « matin : 10 %, donc tous les matins sont vides ».
- *Corrélation présentée comme causalité* (`ET-26`) — « le film d'auteur vide les salles » : il est aussi programmé sur des créneaux faibles.
- *Calcul statistique, prévision ou algorithme* (`JUR-T07`) — non demandés.
- *Constat sans décision* (`JUR-T03`) — décrire le tableau sans dire ce que la programmation doit changer.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle : collecte, nettoyage, structuration, analyse, restitution ; entrepôt en faits et dimensions | définitions | F08 § 1 ; F07 § 6 | notion de cours |
| Qualité d'un extrait : doublons, incohérences, correction à la source | méthode | F08 § 4 | notion de cours |
| Choix d'une représentation, moyenne et sous-groupes, corrélation et causalité | méthode | F08 § 5 ; annexe 2.6 | notion de cours |

---

### 2.4 – Les données des abonnés (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression » ; `2.3.e` « Aspects réglementaires (RGPD, archivage légal) et monétisation des données », monétisation abordée de façon critique (modèle économique, éthique). Limites : RGPD en principe, d'après l'annexe 2.6, sans analyse juridique, sans bases légales ni qualification des parties (UE 1) ; aucun calcul de valeur ; aucun droit de la consommation.

**Annexes mobilisées** : annexe 2.4 (données recueillies, conservation, copies, désinscriptions, registre de 2019, propositions de MORLAVINE Films et d'AUDIVANE Médias, positions) ; annexe 2.6 (cycle de vie, principes du RGPD, valeur et monétisation) ; annexe 1.1 (38 000 abonnés, chiffre d'affaires de 78 M€, « Écrans 2030 »).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle de vie décrit étape par étape avec les faits de l'annexe 2.4, archivage distingué du stockage | 0,5 |
| a-2 | Trois manquements aux principes du RGPD, chacun rattaché à un principe de l'annexe 2.6 et à un fait | 0,5 |
| b-1 | Proposition de MORLAVINE Films appréciée (valeur d'usage contre 76 k€, finalité, confiance) ; refus, ou statistiques agrégées sans données nominatives | 0,5 |
| b-2 | Proposition d'AUDIVANE Médias appréciée (suivi des utilisateurs, données chez la régie, image) ; conditions d'acceptabilité ou refus motivé | 0,5 |

**Réponse attendue**

*2.4 a) – Le cycle de vie et les manquements*

**Le cycle de vie des données** (0,5 pt) va de leur création à leur suppression : création, stockage, usage, archivage, suppression ; à chaque donnée correspondent une durée de conservation et un sort final (annexe 2.6 ; F07 § 8.4). Pour les abonnés :

| Étape | Chez CINÉMAS ALVERDAN |
|---|---|
| Création | à l'adhésion (identité, date de naissance, coordonnées, photo, coordonnées bancaires, questionnaire sur les enfants, la profession et les goûts) ; à chaque passage (film, cinéma, date et heure) ; achats de confiserie copiés chaque mois |
| Stockage | quatre fichiers dans quatre billetteries, une copie complète dans l'outil d'envoi de courriels, des tableurs de trois directeurs de cinéma |
| Usage | contrôle de la carte, prélèvement, lettre mensuelle identique pour tous ; les historiques ne sont pas exploités |
| Archivage | aucun : les données des anciens abonnés restent dans les fichiers en service, ce qui est du stockage, non de l'archivage |
| Suppression | aucune : 25 000 anciens abonnés, certains depuis 2012, avec leurs coordonnées bancaires |

**Trois manquements** (0,5 pt), parmi :
- **conservation illimitée** (durée limitée) : les données des abonnés résiliés, dont leurs coordonnées bancaires, sont gardées jusqu'à quinze ans après la résiliation ; aucune durée n'est fixée, aucune purge n'est faite ;
- **minimisation** : l'outil d'envoi de courriels ne sert qu'à la lettre, mais reçoit chaque mois tous les fichiers, historiques compris ; le questionnaire (enfants, profession) et les achats de confiserie sont recueillis sans usage défini ; la date de naissance n'est utile que si un tarif dépend de l'âge ;
- **finalités et respect des choix des personnes** : un abonné désinscrit est réinscrit à la copie suivante, alors qu'il peut s'opposer à tout moment à la prospection (40 réclamations en 2027) ;
- **sécurité et maîtrise des copies** : copies dans un outil souscrit sans la DSI et dans des tableurs de directeurs de cinéma ; aucun responsable désigné ; un registre des traitements de 2019 qui ignore l'outil d'envoi et la confiserie (F15 § 2).

Le remède tient en une règle de gestion : pour chaque catégorie de données, une finalité, une durée de conservation (par exemple, effacement des coordonnées bancaires à la fin du dernier prélèvement et de l'historique quelques années après la résiliation, durées à fixer par l'entreprise), un propriétaire (la direction du marketing et de la relation avec les spectateurs), une purge programmée, une seule base de référence, et une mise à jour du registre ; la reprise des données dans GUICHÈNE est l'occasion de ne pas reprendre ce qui n'a plus d'utilité.

*2.4 b) – Les deux propositions*

Une donnée a une **valeur d'usage** (ce qu'elle permet à l'entreprise de décider ou de produire) et une **valeur d'échange** (ce qu'un tiers paierait pour l'obtenir) ; la monétisation s'apprécie au regard du modèle économique, de l'éthique et de la confiance (annexe 2.6 ; F07 § 8.6). Les deux offres réunies, 76 k€ et au moins 150 k€ par an, pèsent environ 0,3 % du chiffre d'affaires de 78 M€ ; la valeur d'usage des données des abonnés, qui doivent aider à retrouver 7 millions de spectateurs, est bien supérieure, comme le dit Mme BRONVILLE.

**La proposition de MORLAVINE Films** (0,5 pt) doit être refusée sous cette forme :
- la **finalité** : les abonnés ont donné leurs données pour leur carte et leurs séances, non pour être ciblés sur les réseaux sociaux par un distributeur ; vendre leurs profils nominatifs, avec leur adresse électronique, chaque mois, est un usage incompatible avec ce qu'ils pouvaient attendre ;
- la **confiance** : une revente découverte par les abonnés, par exemple par un écho dans la presse, ferait fuir le meilleur atout du réseau face aux plateformes ; et une fois vendues, les données échappent à tout contrôle ;
- le **modèle économique** : 2 € par abonné et par an, c'est peu face à ce que rapporte un abonné fidèle ; et le fichier, non nettoyé, avec 25 000 anciens abonnés, vaut moins qu'il n'y paraît ;
- *ce qui serait acceptable* : des **statistiques agrégées** (fréquentation d'un type de film par cinéma, par tranche d'âge, sans aucune donnée nominative), éventuellement intégrées à un partenariat de lancement : CINÉMAS ALVERDAN informe lui-même ses abonnés qui l'ont accepté des sorties de MORLAVINE Films, sans transmettre leurs données.

**La proposition d'AUDIVANE Médias** (0,5 pt) n'est acceptable qu'à des conditions strictes, sinon à refuser :
- les **risques** : un module de suivi installé dans l'application, qui observe chaque utilisateur et rapproche ses écrans de l'historique des abonnés, avec des données conservées par la régie : CINÉMAS ALVERDAN ne maîtriserait plus ni les données, ni leur durée, ni leurs usages ; des publicités pour des automobiles ou des opérateurs dans l'application de réservation dégraderaient l'expérience que « Écrans 2030 » veut améliorer ; l'image d'une entreprise familiale ancrée dans ses villes en souffrirait ;
- les **conditions** qui la rendraient acceptable : des publicités **contextuelles** (liées au film ou au cinéma choisi, restaurants du quartier), sans profil individuel ni rapprochement avec l'historique des abonnés ; à défaut, un ciblage seulement pour les utilisateurs qui y ont **consenti** au préalable, librement et en connaissance de cause, avec un retrait aussi simple que l'accord ; aucune conservation des données par la régie au-delà de la diffusion, un contrat qui l'encadre et une durée limitée ; des annonceurs choisis, un volume limité ; un avis du responsable des données et la mise à jour du registre avant tout lancement ;
- sinon, refuser : 150 k€ garantis ne compensent pas une perte de confiance.

Conclusion : valoriser d'abord les données en interne, une fois nettoyées (recommandations de films aux abonnés, programmation), et n'envisager une monétisation externe que sous forme agrégée ou consentie.

**Réponses tolérées**
- Cycle de vie présenté en sept étapes (collecte, stockage, traitement, partage, archivage, destruction…), s'il est appliqué aux faits.
- Manquements différents (exactitude des quatre fichiers non rapprochés, photo conservée après la résiliation), s'ils sont rattachés à un principe de l'annexe 2.6.
- Refus pur et simple de la proposition d'AUDIVANE Médias, s'il est motivé.
- Acceptation d'un partenariat agrégé avec MORLAVINE Films contre rémunération, si aucune donnée nominative n'est transmise.
- Mention du registre des traitements, de la protection des données dès la conception, ou de la désignation d'un délégué à la protection des données, en principe.

**Erreurs fréquentes**
- *Stockage et archivage confondus* — garder les anciens abonnés dans les fichiers en service n'est pas archiver.
- *Analyse juridique du RGPD* (`JUR-T07`) — bases légales, droits des personnes en détail, sanctions : non attendus ; la question porte sur les principes et sur la décision.
- *Monétisation acceptée sans regard critique* — « 226 k€ sans dépense » ; ou refusée sans examen de la valeur d'usage.
- *Valeur des données calculée* — aucun calcul de valeur n'est demandé.
- *Droit de la consommation mobilisé* — hors attente.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données, durées de conservation, purge, archivage | définitions | F07 § 8.4 | notion de cours |
| Valeur et monétisation des données (approche critique) | méthode | F07 § 8.6 ; annexe 2.6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) : finalités déterminées, traitement ultérieur compatible, minimisation, exactitude, conservation limitée, sécurité, consentement, opposition à la prospection, registre des traitements, en principe | principe donné en annexe 2.6 | `rgpd` / F15 § 2 et 4 | applicable depuis le 25/05/2018 |

---

### 2.5 – Le coût des bornes et le contrôle de gestion du système d'information (3 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI », coût complet annuel par addition de sommes rondes et coûts cachés ; `3.1.b` « Fondamentaux du contrôle de gestion appliqué aux SI », centres de responsabilité, imputation des coûts du SI par inducteurs, en principe. Limites : aucune analyse d'écarts, aucun calcul actualisé, aucun retour sur investissement chiffré, aucune écriture ; le calcul des coûts de revient relève de l'UE 3.

**Annexes mobilisées** : annexe 2.5 (parc, coûts suivis, coûts cachés, ventes par borne, budget unique du SI, projet d'extension, positions) ; annexe 2.3 D (10 % des billets vendus sur borne, 50 % en ligne ou sur borne le samedi soir) ; annexe 2.6 (coût complet, centres de responsabilité, imputation et inducteurs) ; annexe 1.1 (dépenses du SI de 2,3 M€, 60 % des billets en ligne ou sur borne visés en 2030, GUICHÈNE reliée aux bornes).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Coût complet défini ; coûts suivis : 200 k€ par an, dont l'achat ramené à 80 k€ par an | 0,5 |
| a-2 | Coûts cachés : 40 k€ chiffrés (30 + 10), soit 240 k€ par an et 6 k€ par borne ; coûts non chiffrés (ventes perdues, temps des projectionnistes) | 0,5 |
| a-3 | Ce qu'il faut prendre en compte avant l'extension (usage par borne, cinémas plus petits, GUICHÈNE et l'application, coûts cachés) et avis motivé | 0,5 |
| b-1 | Centres de responsabilité : DSI centre de coûts ou de services, cinémas centres de profit (ou de coûts, si le choix est justifié) | 0,5 |
| b-2 | Imputation des coûts du SI par inducteurs (bornes, billets vendus, postes, demandes de support), coûts propres au siège non imputés ; intérêt et réponse à M. LESTOURNEL | 0,5 |
| b-3 | Indicateur du coût de la vente sur borne complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*2.5 a) – Le coût complet des quarante bornes et le projet d'extension*

**Le coût complet** (0,5 pt) d'un équipement réunit ses coûts directs, ses coûts indirects et ses coûts cachés, qui ne figurent dans aucun budget (annexe 2.6 ; F09 § 2 et 3.1). C'est la logique du coût total de possession, ramenée ici à une année.

| Composante | Poste | k€ par an |
|---|---|---|
| Coûts suivis | achat (400 k€ sur cinq ans) | 80 |
| | logiciel des bornes | 40 |
| | maintenance du fabricant | 30 |
| | papier, terminaux de paiement | 20 |
| | connexion | 10 |
| | support de la DSI | 20 |
| | **sous-total** | **200** |
| Coûts cachés chiffrés (0,5 pt) | temps des agents d'accueil (environ 2 000 heures) | 30 |
| | caisses ouvertes en plus pendant les pannes | 10 |
| | **sous-total** | **40** |
| **Coût complet** | | **240 k€ par an** |

Soit **6 k€ par borne et par an**, ou 24 k€ par cinéma équipé de quatre bornes, et environ **0,40 € par billet** vendu sur borne (240 k€ pour environ 620 000 billets). Les coûts cachés chiffrés ajoutent un cinquième aux coûts suivis, et d'autres ne sont pas chiffrés : les ventes perdues quand des spectateurs repartent pendant une panne un soir d'affluence, le temps des projectionnistes-techniciens qui redémarrent les bornes, et l'image donnée par une borne en panne. Les 200 k€ suivis représentent moins d'un dixième des 2,3 M€ du système d'information, mais ils sont aujourd'hui invisibles pour les cinémas.

**Avant d'équiper les huit autres cinémas** (0,5 pt) :
- **l'usage réel** : les ventes par borne vont de 5 000 à 30 000 billets par an ; les huit cinémas restants, plus petits, vendraient sans doute peu par borne : quatre bornes par cinéma n'y sont pas justifiées d'office ; au même coût complet par borne, 32 bornes coûteraient près de 200 k€ par an (32 × 6 = 192 k€), pour moins de billets, donc un coût par billet plus élevé ;
- **les coûts cachés** croissent avec le parc : aide des agents d'accueil, pannes les soirs d'affluence, support de la DSI (déjà 20 k€ par an pour quarante bornes), redémarrages par les projectionnistes-techniciens, non comptés (annexe 2.5 B) ;
- **la cohérence avec « Écrans 2030 » et GUICHÈNE** : l'objectif de 60 % des billets vendus en ligne ou sur borne peut être atteint en partie par l'application et le billet sur téléphone, qui ne demandent pas de matériel dans le cinéma ; les bornes devront en outre être reliées à GUICHÈNE en 2028, adaptation dont le coût n'est pas connu ;
- **l'affluence** : les bornes sont utiles là où les files se forment (le samedi soir, la moitié des billets sont vendus en ligne ou sur borne).

**Avis** : ne pas décider l'extension en bloc. Mesurer d'abord l'usage et le coût complet par borne et par cinéma ; attendre la mise en service de GUICHÈNE pour choisir des bornes compatibles ; équiper d'abord les cinémas où les files sont les plus longues, avec deux bornes plutôt que quatre, et reporter des bornes peu utilisées vers ces cinémas ; pousser en parallèle la vente dans l'application.

*2.5 b) – Le contrôle de gestion du système d'information*

**Les centres de responsabilité** (0,5 pt) :
- la **DSI** est un **centre de coûts** (son responsable répond du coût des services qu'elle maîtrise : support, infrastructures, contrats des éditeurs et des fabricants) ; elle peut devenir un **centre de services**, qui « facture » ses services aux cinémas au coût complet ;
- chaque **cinéma** peut être érigé en **centre de profit** : son directeur répondrait de ses recettes (billetterie, confiserie, privatisations) et de ses coûts, avec la limite que la programmation (films, salles, horaires) est décidée au siège (annexe 2.1 A) ; il doit voir aussi les coûts du système d'information qu'il consomme et sur lesquels il agit (nombre de bornes et de postes, usage du support) ;
- le **siège** garde les coûts communs qu'aucun cinéma ne commande (comptabilité, paie, sécurité, projets du réseau).

**L'imputation** (0,5 pt avec l'intérêt) : les coûts du SI sont imputés aux cinémas au moyen d'**inducteurs** simples et compris :

| Coût du SI | Inducteur |
|---|---|
| bornes (achat, logiciel, maintenance, consommables) | nombre de bornes, ou billets vendus sur borne |
| billetterie (demain, GUICHÈNE) | billets vendus |
| postes de travail et terminaux de caisse | nombre de postes et de terminaux |
| support de la DSI | nombre de demandes de support |
| applications et projets communs du siège | non imputés, ou répartis par une clé simple (nombre de spectateurs) |

**L'intérêt** : rendre visibles des coûts aujourd'hui « gratuits » pour les cinémas (« les bornes ne coûtent rien à mon cinéma », dit M. PORVELLEC) et responsabiliser leurs demandes ; répondre à M. MAUGENDRE sur le coût d'un billet vendu selon le canal ; éclairer la décision d'extension des bornes et les arbitrages du comité de direction. **Réponse à M. LESTOURNEL** : l'imputation n'est pas une facturation détaillée ; elle se fait une fois par trimestre ou par an, sur des inducteurs tirés automatiquement des outils (nombre de bornes, billets vendus, demandes de support), sans écriture ni négociation, et ne porte que sur les coûts que les cinémas peuvent influencer ; elle protège aussi la DSI, en montrant d'où viennent ses coûts. Aucune analyse d'écarts n'est nécessaire.

**Un indicateur** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Coût complet de la vente sur borne par billet | (coûts suivis des bornes + coûts cachés estimés) / billets vendus sur borne, par cinéma et pour le réseau | budget du SI (coûts imputés aux bornes), estimations des directeurs de cinéma (temps d'accueil, caisses ouvertes), billets par canal de la billetterie | trimestrielle | maintenu sous 0,40 € malgré une éventuelle extension, puis 0,35 € en 2030, à mesure que la vente sur borne progresse vers l'objectif de 60 % en ligne ou sur borne | financier |

Un indicateur du taux d'occupation des séances (billets valides / fauteuils offerts, billetterie, hebdomadaire, environ 20 % en 2030 pour 7 millions de spectateurs à offre égale, axe client ou processus) peut compléter le pilotage (valorisé, non exigé).

**Réponses tolérées**
- Coût complet présenté sur cinq ans (1 200 k€), s'il est ramené à l'année ou si le raisonnement reste juste.
- Coûts cachés non chiffrés seulement cités, si les 40 k€ chiffrés sont retenus.
- Avis favorable à une extension limitée et progressive, ou défavorable, s'il est motivé par l'usage, le coût par billet et GUICHÈNE.
- DSI présentée comme centre de services d'emblée, avec une refacturation au coût complet.
- Cinéma traité en centre de coûts, si le choix est justifié par la programmation et les tarifs décidés au siège.
- Indicateur de coût par borne (coût complet / nombre de bornes) ou de part des billets vendus sur borne, s'il porte ses cinq champs.

**Erreurs fréquentes**
- *Coût complet limité au prix d'achat* (`ET-33`) — 400 k€ présentés comme le coût des bornes.
- *Calcul actualisé ou retour sur investissement chiffré* — non demandés.
- *Analyse d'écarts ou procédure budgétaire détaillée* — hors programme de l'UE 5.
- *Imputation détaillée transformée en facturation ligne à ligne* — elle donnerait raison à M. LESTOURNEL.
- *Indicateur sans cible ni source* (`ET-18`, `JUR-A02`).
- *Coût de revient d'un billet calculé selon une méthode de comptabilité de gestion* — relève de l'UE 3.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Coût complet, coûts cachés, coût total de possession | définitions et méthode | F09 § 2 et 3.1 ; annexe 2.6 | notion de cours |
| Centres de coûts, de services, de profit ; imputation par inducteurs | définitions | F09 § 2 ; annexe 2.6 | notion de cours |
| Indicateur à cinq champs | méthode | F09 § 4 ; F08 § 3 | notion de cours |
