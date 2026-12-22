# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 117 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, audit du SI, constat, risque, recommandation, priorité et échéance ; § 3.1 et § 3.2, séparation des tâches et piste d'audit ; § 5, note de synthèse d'audit), F11 blockchain et cryptoactifs (§ 1, registre distribué, consensus et énergie ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 1, critères de sécurité et acteurs ; § 2, ISO/IEC 27001:2022 ; § 3, Zero Trust, gestion des identités et des accès, authentification multifacteur, micro-segmentation, gestion de flotte mobile, indicateurs d'efficacité), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 3, risques ; § 4, gouvernance et maîtrise de l'IA ; § 5.2, calendrier de l'AI Act), F14 numérique responsable (§ 2, CSRD et ESRS côté SI, rôle de la DSI), F15 RGPD opérationnel (§ 1, délégué à la protection des données ; § 4, protection des données dès la conception ; § 5, prestataires qui traitent des données pour le compte du groupe), F06 connaissances (§ 5, signature électronique et niveaux du règlement eIDAS), `commun/fiches/CSRD_ESRS_omnibus.md` (§ 1, § 2 et § 5), `ue4/fiches/F12_reporting_durabilite_ESRS.md` (§ 7, § 13 et § 17 : périmètre du groupe, estimations expliquées, caractéristiques qualitatives), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1 point, environ 4 minutes et demie), quelques lignes par item suffisent.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Le diagnostic d'audit du retour des matériels et de la refacturation des dommages | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2 |
| 3.2 Un registre distribué des matériels volés ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques de la location connectée et de la tarification dynamique | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 Une architecture de confiance pour les clients, les comptoirs et les boîtiers | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) ; `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques | 4 |
| 3.5 Des données de durabilité du parc fiables et traçables | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (diagnostic d'audit, registre distribué et base centralisée, risque lié au SI et ses trois dimensions, modèle Zero Trust, CSRD et ESRS) environ 2 points (la moitié des items 3.1-1 et 3.2-1, les items 3.3 a-1, 3.4-1 et 3.5 a-1) ; analyse des annexes et recommandations environ 12 points, soit environ 86 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – Le diagnostic d'audit du retour des matériels et de la refacturation des dommages (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'audit, ni facteurs de succès ; aucun droit de la location ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit.

**Annexes mobilisées** : annexe 3.1 (processus, point fort et six constats de Mme BRAVERNE, auditrice interne) et annexe 1.1 (trois réseaux, 220 agences du réseau historique, logiciel de gestion des ateliers, trois logiciels de gestion de la location, premier objectif de « ROVANDIS 2031 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Diagnostic d'audit défini (constats établis sur des faits vérifiables, dont l'auditeur tire le risque, une recommandation qui traite la cause, une priorité et une échéance) ; trois constats choisis, établis par les chiffres de l'annexe et assortis de leur risque (chiffre d'affaires perdu, litiges, fraude ou complaisance, relation client) | 0,5 |
| 2 | Recommandations précises qui traitent la cause et non le symptôme (liaison du logiciel des ateliers et des logiciels de gestion de la location ; état de départ et de retour électronique, photographies horodatées rattachées au contrat ; plafond, validation par une autre personne, motif obligatoire et revue des réductions) | 0,5 |
| 3 | Priorité et échéance justifiées et cohérentes avec le calendrier du groupe (priorité 1 aux réductions sans contrôle et aux dommages non refacturés, priorité 2 à l'état de retour électronique, à achever avant la location connectée du second semestre 2029) ; la désignation d'un responsable est appréciée, sans être exigée | 0,5 |
| 4 | Note de dix lignes au plus adressée à Mme TARDAVEL : appréciation d'ensemble qui reconnaît le point fort, enjeu chiffré, trois priorités avec leur échéance, suite donnée (plan d'action, suivi) | 0,5 |

Les items 1 à 3 sont acquis pour trois constats quelconques de l'annexe, isolés ou regroupés, dès lors que chacun porte ses cinq rubriques. Un constat sans risque ou sans échéance vaut au plus la moitié de sa part d'item.

**Réponse attendue**

*Le diagnostic d'audit* (item 1). Un **diagnostic d'audit** présente, pour chaque faiblesse relevée, le **constat** établi sur des faits vérifiables, le **risque** qu'il fait courir à l'organisation, la **recommandation** qui en traite la cause, la **priorité** qui hiérarchise l'action et l'**échéance** à laquelle elle doit être réalisée, avec un responsable (F10 § 1.2 : feuilles de constats ; F10 § 5).

| | Constat (annexe 3.1) | Risque | Recommandation | Priorité, responsable et échéance |
|---|---|---|---|---|
| **D1 – Des dommages jamais refacturés, ou trop tard** (constats 3 et 6) | environ **30 %** des quelque 40 000 dommages constatés à l'atelier, soit environ **12 000**, ne sont jamais refacturés ; au montant moyen d'environ 500 €, environ **6 M€** de réparations restent à la charge du groupe ; le chef d'atelier signale le dommage par courriel, car le logiciel des ateliers et les trois logiciels de gestion de la location **ne sont pas reliés** ; la refacturation part en moyenne **deux mois** après la restitution, contre une dizaine de jours pour la facture de location | perte de chiffre d'affaires récurrente d'environ 6 M€ par an ; refacturations tardives plus souvent contestées, le chantier étant terminé ; dommages répétés d'un même client non détectés | **relier le logiciel des ateliers aux logiciels de gestion de la location** : chaque dommage constaté crée une proposition de refacturation rattachée au contrat, que l'agence valide ou justifie ; refacturation émise avec la facture de location ou au plus tard quinze jours après la restitution ; en attendant, **rapprochement chaque semaine** de la liste des dommages du logiciel des ateliers et des refacturations émises | **priorité 1** (enjeu financier le plus élevé) ; directeur des opérations et DSI ; rapprochement hebdomadaire dès avril 2028 ; liaison pour le réseau historique fin 2028, pour les filiales au premier semestre 2029 |
| **D2 – Un état du matériel impossible à prouver** (constats 1, 2 et 4) | dans les **220 agences** du réseau historique, état de départ et de retour sur **bon papier**, ressaisi, incomplet ou illisible **une fois sur dix** ; environ **40 %** des retours sans le client ; photographies **sans date ni heure fiables**, prises parfois avec un téléphone personnel, sans lien avec le contrat ; **une refacturation sur cinq** contestée, **deux contestations sur trois** annulées faute de preuve de l'état au départ | refacturations perdues et litiges ; relation client dégradée ; photographies des matériels et des chantiers hors du contrôle du groupe ; processus inadapté au libre-service prévu au second semestre 2029, où le client rendra seul le matériel | **état de départ et de retour électronique** sur la tablette du comptoir ou du chauffeur, déjà utilisée dans les filiales : photographies prises dans l'application, **horodatées** et rattachées au contrat, état signé électroniquement par le client ou, en son absence, établi par le chauffeur et confirmé par l'atelier, puis envoyé aussitôt au client ; téléphones personnels proscrits | **priorité 2** (déploiement plus long, dans 220 agences) ; directeur des opérations et DSI ; généralisation au réseau historique avant le second semestre 2029 |
| **D3 – Des réductions accordées sans validation ni trace** (constat 5) | toute personne d'agence peut réduire ou annuler une refacturation **sans plafond, sans validation par une autre personne et sans motif** ; environ **3 M€** réduits ou annulés en 2027 ; dans une agence, un client a obtenu l'annulation de **toutes** ses refacturations de l'année | fraude interne ou complaisance commerciale indétectable ; séparation des tâches absente (celui qui accorde la réduction n'est contrôlé par personne) ; pratiques différentes d'une agence à l'autre | **plafond** de réduction par niveau (aucune réduction par l'agent seul, plafond pour le responsable d'agence, au-delà validation par le directeur du réseau) ; **motif obligatoire** choisi dans une liste ; **journal** des réductions et des annulations (qui, quand, quel montant, quel motif) ; **revue mensuelle** des réductions par agence et par client ; examen immédiat du cas de l'agence signalée (F10 § 3.1 et § 3.2) | **priorité 1** (risque de fraude, correction rapide) ; directeur des réseaux, contrôle de gestion et DSI pour les droits dans les logiciels ; examen du cas signalé dès mars 2028, plafonds et motifs en juin 2028 |

<!-- note -->
À Mme TARDAVEL – Retour des matériels et refacturation des dommages (mars 2028)
Les ateliers enregistrent bien les 40 000 dommages de l'année, mais leur refacturation
fuit : 30 % jamais refacturés (environ 6 M€), 3 M€ réduits ou annulés sans motif, deux
mois de délai et une contestation sur cinq, souvent perdue faute de preuve.
1. Priorité 1, juin 2028 : plafond, validation, motif et revue mensuelle des réductions.
2. Priorité 1, fin 2028 : relier ateliers et location pour refacturer sous quinze jours ;
d'ici là, rapprochement chaque semaine.
3. Priorité 2, avant le libre-service de 2029 : état de retour électronique et photos
horodatées. Suite : plan d'action en comité exécutif, suivi trimestriel par l'audit.
<!-- /note -->

Points d'appui de la correction :
- la note **hiérarchise** et ne recopie pas les six constats ; elle commence par l'appréciation d'ensemble et reconnaît le point fort (l'atelier sait ce qui est abîmé : le problème est la chaîne qui va du constat à la facture) ;
- la priorité se justifie par l'enjeu et par la facilité de correction : la réduction sans contrôle est un risque de fraude qui se corrige en quelques semaines ; la liaison entre logiciels demande un projet ; l'état électronique suppose de changer le travail de 220 agences ;
- D2 prépare la location connectée : sans état de retour fiable, le libre-service de 2029 multipliera les litiges.

**Réponses tolérées**
- Tout autre choix ou regroupement de trois constats (par exemple les photographies traitées seules), si chaque diagnostic porte ses cinq rubriques et s'appuie sur les chiffres de l'annexe.
- Diagnostic présenté en paragraphes plutôt qu'en tableau, si les cinq rubriques sont identifiables.
- Priorités différentes, si elles sont justifiées (par exemple l'état de retour électronique en priorité 1 dans les agences où les contestations sont les plus nombreuses).
- Note rédigée en phrases, dans la limite de dix lignes.

**Erreurs fréquentes**
- *Constats recopiés sans risque ni hiérarchie*, ou note qui dépasse dix lignes (`JUR-T03`, `JUR-S07`).
- *Recommandations qui traitent le symptôme* (« relancer les agences », « sensibiliser ») sans traiter la cause, ou sans responsable ni échéance (`JUR-T01`).
- *Démarche d'audit décrite* à la place du diagnostic demandé (`JUR-T07`) ; *audit du SI confondu avec l'audit légal* ou analyse comptable des refacturations (`ET-34`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit et note de synthèse | constat, risque, recommandation, priorité, responsable, échéance ; note bornée et hiérarchisée | F10 § 1.2 et § 5 | notion de cours |
| Séparation des tâches et piste d'audit | validation par une autre personne, journal des modifications, revue périodique | F10 § 3.1 et § 3.2 | notion de cours |

---

### 3.2 – Un registre distribué des matériels volés ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, solution centralisée, intégration au SI existant, consommation d'énergie selon le mécanisme de consensus). Limites : ni cryptoactifs ni jetons, ni typologie des applications ; aucun développement de chaîne de blocs ; aucune règle fiscale.

**Annexes mobilisées** : annexe 3.2 (constat commun, proposition de CROZALIS, solution de MATRÉVIA), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (trois logiciels de gestion de la location, quatrième objectif de « ROVANDIS 2031 »).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Registre distribué distingué d'une base centralisée (registre répliqué entre les nœuds de plusieurs participants, mis à jour par consensus, inscriptions horodatées, chaînées et pratiquement inaltérables, sans administrateur unique ; une base centralisée a un administrateur qui peut modifier les données) ; valeur ajoutée appréciée au regard du besoin réel (acteurs multiples qui ne se font pas confiance : loueurs concurrents, assureurs qui refusent une base tenue par des loueurs ; vérification par les acheteurs d'occasion) et de la solution centralisée existante | 0,5 |
| 2 | Coûts comparés sur une même durée (sur trois ans, environ 370 k€ contre environ 80 k€, face à environ 5 M€ de vols par an) et limites (adhésion encore faible, aucun assureur engagé ; données saisies non garanties ; données personnelles dans un registre inaltérable ; énergie selon le consensus ; raccordement des trois logiciels) ; conclusion motivée | 0,5 |

**Réponse attendue**

*Registre distribué et valeur ajoutée* (item 1). Un **registre distribué** est répliqué entre les **nœuds** de plusieurs participants et mis à jour selon une règle de **consensus**, sans administrateur unique : chaque inscription est horodatée et chaînée aux précédentes, donc pratiquement inaltérable ; une **base de données centralisée** est tenue par un administrateur, qui peut la corriger, et suppose que tous les utilisateurs lui fassent confiance (F11 § 1). La norme ISO 22739:2024 en fixe le vocabulaire, sans exigence (annexe 3.6). La valeur ajoutée se juge au **besoin réel** (F11 § 2.2) :
- **plusieurs acteurs écrivent** dans le registre (constructeurs, loueurs, assureurs) et **ne se font pas confiance** : les loueurs sont concurrents, la base de MATRÉVIA est administrée par une association présidée par un concurrent de ROVANDIS et peut être corrigée par elle, et les deux assureurs contactés refusent de lui confier leurs données ; c'est précisément le cas où un registre distribué apporte quelque chose ;
- l'enjeu existe : environ 2 000 vols par an dans la profession, dont un sur dix seulement retrouvé, et environ 250 vols et 5 M€ pour ROVANDIS ; un acheteur d'occasion pourrait vérifier un numéro de série ;
- mais une **base centralisée existe déjà**, alimentée par une soixantaine de loueurs, et pourrait répondre à l'essentiel du besoin si sa gouvernance était encadrée.

*Coûts, limites et conclusion* (item 2).
- **Coûts sur trois ans** : registre de CROZALIS, 100 + 3 × 40 + 150 = **370 k€** environ ; base de MATRÉVIA, 3 × 10 + 50 = **80 k€** environ, soit plus de quatre fois moins. Les deux restent faibles au regard des 5 M€ de vols annuels : le critère décisif n'est pas le coût mais l'**efficacité**, qui dépend du nombre de participants.
- **Adhésion** : un registre ne vaut que par ceux qui l'alimentent ; quatre loueurs et un constructeur engagés, **aucun assureur** : le registre ne couvre aujourd'hui qu'une petite partie du marché, alors que la base de MATRÉVIA est déjà alimentée par une soixantaine de loueurs.
- **Données saisies** : la chaîne garantit l'**intégrité de l'inscription, non sa justesse** ; les numéros de série sont saisis différemment dans les trois logiciels de ROVANDIS et parfois effacés par les voleurs : une erreur inscrite devient inaltérable (F11 § 2.3).
- **Données personnelles** : le nom du chef de chantier, donnée personnelle, n'a rien à faire dans un registre inaltérable partagé (minimisation, durée limitée : annexe 3.6) ; celui du client exposerait en outre la clientèle de ROVANDIS à des concurrents ; seul le numéro de série et la date du vol sont utiles.
- **Énergie** : une validation entre membres identifiés est sobre ; la chaîne publique par **preuve de travail** proposée par un constructeur serait très consommatrice, à rebours du troisième objectif de « ROVANDIS 2031 » (F11 § 1).
- **Intégration** : raccordement des trois logiciels (150 k€ contre 50 k€) et nœud à exploiter ; gouvernance du consortium à préciser (admission, règles, sortie).

**Conclusion** : je recommande de **ne pas adhérer à CROZALIS en l'état** et de **raccorder ROVANDIS à la base de MATRÉVIA**, moins chère et déjà utilisée, en exigeant une trace de toute correction et l'ouverture aux constructeurs et aux assureurs ; dans les deux cas, le préalable est d'**harmoniser le numéro de série** dans les logiciels du groupe. Le registre distribué serait à réexaminer si les assureurs et les principaux constructeurs s'engageaient, avec une validation entre membres identifiés et sans aucune donnée personnelle inscrite.

**Réponses tolérées**
- Participation à un essai de CROZALIS, si le candidat la conditionne à l'engagement des assureurs, au refus de la preuve de travail et à l'absence de données personnelles, et compare avec la base centralisée.
- Coûts comparés sur une autre durée, si le calcul est juste et la durée identique pour les deux solutions.
- Mention, en une phrase, de la gouvernance du consortium ou de la dépendance envers ses fondateurs concurrents.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *Avantages sans limites*, ou énergie oubliée alors que l'annexe oppose deux mécanismes de consensus (`ET-19`).
- *ISO 22739 présentée comme une norme d'exigences* ; *développement technique* ou règle fiscale — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, grille d'opportunité, limites | nœuds, consensus, inaltérabilité ; acteurs qui ne se font pas confiance ; base centralisée ; données saisies, énergie, données personnelles, intégration | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques de la location connectée et de la tarification dynamique (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (identification, évaluation par vraisemblance et gravité, traitement : réduire, éviter, transférer, accepter) ; `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » (cotation sur une échelle fournie et traitement) ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (apport, fausses alertes, contournement, contrôle humain d'un outil de détection des vols). Limites : aucune classification d'un système d'IA dans une catégorie de risque ; aucun développement d'apprentissage automatique ; aucune analyse juridique ; ni impacts de la location connectée sur les métiers, ni gouvernance des données télématiques ; l'architecture des accès relève de la question 3.4.

**Annexes mobilisées** : annexe 3.3 (coupure à distance, outil de tarification dynamique, outil de détection des vols, échelle de cotation), annexe 3.6 (RGPD, AI Act) et annexe 1.1 (plateforme télématique de TRAMELYS en mode SaaS, 55 % des matériels équipés, deuxième et quatrième objectifs de « ROVANDIS 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Risque lié au SI défini (événement redouté, décrit par sa cause et sa conséquence, apprécié par sa vraisemblance et sa gravité) et dimensions précisées (technologique : défaillance, erreur, intrusion ou dépendance d'un système ; réglementaire : manquement à une règle applicable, ici le RGPD et l'AI Act ; éthique : atteinte à l'équité, à l'autonomie ou à la confiance des personnes, au-delà de ce que la règle impose) ; échelle appliquée (niveau = vraisemblance × gravité) ; les trois dimensions couvertes par les quatre risques | 0,5 |
| a-2 | Premier risque : cause, événement, conséquence, dimension, cotation justifiée par l'annexe et traitement (par exemple la coupure d'un client qui ne doit rien : éthique, 4 × 3 = 12, critique) | 0,5 |
| a-3 | Deuxième risque, même exigence (par exemple les données des clients copiées et réutilisées, sans information ni formation : réglementaire, 4 × 3 = 12, critique) | 0,5 |
| a-4 | Troisième risque, même exigence (par exemple une tarification discriminatoire et opportuniste : éthique, 3 × 3 = 9, élevé) | 0,5 |
| a-5 | Quatrième risque, même exigence (par exemple une commande de coupure erronée ou malveillante à grande échelle : technologique, 2 × 4 = 8, élevé) | 0,5 |
| b-1 | Apport de l'outil de détection apprécié avec les chiffres de l'essai (8 vols sur 12 signalés en moins de deux heures, 2 matériels retrouvés ; surveillance continue de 82 500 matériels impossible à la main), en le situant comme apprentissage automatique de détection d'écarts, non comme une IA générative | 0,5 |
| b-2 | Deux limites justifiées (fausses alertes : plus de neuf sur dix, plus de 100 par jour à l'échelle du parc, personne pour les traiter la nuit ; contournement : boîtier arraché pour 4 vols sur 12, 45 % du parc non équipé ; surveillance des conducteurs) et conditions de déploiement (traitement des alertes organisé, réduction des fausses alertes, contrôle humain avant toute action, protection des conducteurs, formation, essai prolongé) | 0,5 |

Les items a-2 à a-5 rémunèrent quatre risques, dans n'importe quel ordre, parmi ceux du tableau ou d'autres tirés de l'annexe. Une cotation différente d'un niveau est acceptée si elle est justifiée ; un risque sans traitement ou sans cotation vaut au plus la moitié de l'item.

**Réponse attendue**

*a) Le risque et ses trois dimensions* (item a-1). Un **risque lié au SI** est un événement redouté, défini par sa **cause** et sa **conséquence**, que l'on apprécie par sa **vraisemblance** et sa **gravité** pour le traiter : le réduire, l'éviter, le transférer ou l'accepter. Il est **technologique** quand il naît d'une défaillance, d'une erreur, d'une intrusion ou d'une dépendance d'un système ; **réglementaire** quand il naît d'un manquement à une règle applicable (le RGPD, l'AI Act : annexe 3.6) ; **éthique** quand il porte atteinte à l'équité, à l'autonomie ou à la confiance des personnes, même sans violer une règle. Un même risque a souvent plusieurs dimensions : on retient la principale. L'échelle de l'annexe 3.3 multiplie la vraisemblance par la gravité.

| Risque (cause → événement → conséquence) | Dimension | Vraisemblance | Gravité | Niveau | Traitement |
|---|---|---|---|---|---|
| **R1 – Coupure d'un client qui ne doit rien** : coupure déclenchée par le recouvrement sans autre validation, alors qu'un retard sur dix tient à une erreur de facturation ou à une contestation → matériel immobilisé chez un client de bonne foi → équipes et chantier du client bloqués, pression jugée disproportionnée, relation et image atteintes | éthique (et juridique en principe, sans analyse) | 4 : environ 1 200 clients concernés, dont environ un sur dix à tort : l'erreur se produira dès la mise en service | 3 : nombreux clients touchés, mise en cause probable dans la presse | **12, critique** | **réduire, voire éviter** : coupure réservée aux impayés certains, après relances et information préalable du client, validée par une seconde personne (directeur financier) et vérifiée contre les contestations en cours ; règle écrite et connue des clients ; possibilité de rétablir aussitôt ; à défaut, renoncer à la coupure et garder les voies de recouvrement habituelles |
| **R2 – Données des clients copiées et réutilisées, sans information ni formation** : noms et coordonnées des contacts des clients copiés chez la jeune pousse, qui se réserve le droit de les réutiliser pour d'autres loueurs ; clients non informés que le prix est fixé par une IA ; agents non formés → manquement aux principes du RGPD (finalité, minimisation, contrat avec le prestataire) et à l'obligation de maîtrise de l'IA de l'AI Act (agents non formés) → mise en cause par les clients ou par l'autorité de contrôle, fuite d'informations commerciales vers des concurrents | réglementaire | 4 : la situation existe déjà et se poursuivra dès la mise en service | 3 : atteinte aux données personnelles | **12, critique** | **réduire** : contrat qui encadre le traitement par la jeune pousse (instructions, réutilisation interdite, sécurité, suppression des copies) ; données limitées au nécessaire, les noms des contacts étant inutiles pour fixer un prix ; avis du délégué à la protection des données ; information des clients sur la tarification par IA, par loyauté et pour leur confiance ; formation des agents de comptoir à l'outil et à ses limites (annexe 3.6 ; F15 § 4 et § 5 ; F13 § 4) |
| **R3 – Tarification discriminatoire et opportuniste** : outil qui ajuste le prix au client et à la demande, appris sur des réductions souvent sans motif → artisans travaillant seuls facturés 20 % de plus que les grands comptes, prix des groupes électrogènes triplé pendant la tempête du 18 janvier 2028 → défiance des petits clients, accusation de profiter d'une situation d'urgence | éthique | 3 : constaté lors de l'essai | 3 : écho dans la presse régionale, nombreux clients concernés à la généralisation | **9, élevé** | **réduire** : règles fixées par la direction et imposées à l'outil (variation plafonnée, prix gelés en cas d'événement climatique, profil du client exclu des critères qui augmentent le prix) ; contrôle humain des prix hors fourchette ; revue mensuelle des écarts par type de client par un comité qui associe le commerce, la DSI et le délégué à la protection des données |
| **R4 – Commande de coupure erronée ou malveillante à grande échelle** : commande envoyée par erreur ou par un tiers à tout un ensemble de boîtiers, depuis une plateforme qui a connu trois interruptions de plus d'une journée en 2027 → plusieurs centaines ou milliers de matériels immobilisés → activité de nombreux clients arrêtée, pertes et pénalités | technologique | 2 : déjà observé chez un loueur d'un autre pays en 2026 | 4 : activité de nombreux clients arrêtée plusieurs jours, perte supérieure à 1 M€ | **8, élevé** | **réduire** : coupure possible matériel par matériel seulement, jamais par lot ; double validation, journal des commandes et alerte immédiate à la responsable de la sécurité ; procédure de rétablissement testée avec TRAMELYS ; sécurisation du canal (renvoi à la question 3.4) |
| **R5 – Surveillance des conducteurs** : trace minute par minute et nom du conducteur affichés à chaque alerte de vol → suivi permanent des préposés des clients, sans information ni limitation → atteinte à la vie privée et à la confiance des clients | réglementaire ou éthique | 3 : constaté lors de l'essai | 3 : atteinte aux données personnelles de nombreux conducteurs | **9, élevé** | **réduire** : nom et trace consultables seulement en cas d'alerte confirmée, par des personnes habilitées ; durée de conservation limitée ; information des clients et de leurs conducteurs ; avis du délégué |
| **R6 – Prix inexplicables et erronés** : modèle opaque, appris sur des réductions accordées sans motif → prix que l'agent ne sait pas justifier, parfois faux → perte de clients ou de marge | technologique | 3 : constaté lors de l'essai | 2 : quelques clients touchés | **6, moyen** | **réduire** : données d'apprentissage nettoyées des réductions non motivées ; raison principale du prix affichée à l'agent ; droit de l'agent de corriger un prix, avec motif ; suivi des corrections |

R1 et R2, critiques, sont à traiter avant toute généralisation : R1 conditionne la décision d'utiliser la coupure à distance, R2 la poursuite de l'outil de tarification. L'outil de tarification relève de l'**apprentissage automatique** (prédiction à partir de données historiques), non de l'IA générative (F13 § 1).

*b) L'outil d'IA de détection des vols.*
- **Apport** (item b-1) : l'outil apprend le comportement habituel des matériels et signale les écarts (déplacement de nuit, sortie de chantier, boîtier muet) ; lors de l'essai, **8 vols sur 12** ont été signalés en moins de deux heures et **2 matériels retrouvés**, alors qu'un vol est aujourd'hui découvert au retour prévu du matériel ; aucune équipe ne pourrait surveiller à la main 82 500 matériels jour et nuit. Rapporté aux 250 vols annuels du groupe, environ 5 M€, même une petite hausse du taux de matériels retrouvés aurait un effet sensible.
- **Limites** (item b-2) :
  - **fausses alertes** : plus de neuf alertes sur dix étaient fausses ; à l'échelle du parc équipé, plus de 100 alertes par jour, que personne n'est désigné pour traiter la nuit : les vraies alertes risquent d'être noyées et ignorées ;
  - **contournement et couverture** : 4 vols sur 12 n'ont pas été détectés, le boîtier ayant été arraché dès les premières minutes ; les 45 % de matériels sans boîtier ne sont pas couverts : l'outil réduit le risque, il ne le supprime pas ;
  - **surveillance des personnes** : la trace minute par minute et le nom du conducteur exposent les préposés des clients (R5) ;
  - l'outil détecte une **corrélation** avec un comportement inhabituel, non un vol : une alerte n'est pas une preuve.
- **Conditions de déploiement** : organiser le traitement des alertes (astreinte, procédure d'appel du client avant toute démarche) ; réduire les fausses alertes en tenant compte des chantiers de nuit et des transferts déclarés par les clients ; contrôle humain avant toute action ; nom du conducteur masqué hors alerte confirmée, information des clients et avis du délégué ; formation des agents d'astreinte (maîtrise de l'IA, annexe 3.6) ; prolonger l'essai et mesurer les vols détectés et les fausses alertes avant de généraliser ; alerte spécifique sur le boîtier devenu muet.

**Réponses tolérées**
- Autres risques tirés de l'annexe et justifiés : dépendance envers la plateforme de TRAMELYS, interrompue trois fois plus d'une journée en 2027 (technologique) ; absence de maîtrise de l'IA par les agents présentée comme un risque distinct (réglementaire).
- Dimension différente, si elle est argumentée (R1 présenté comme réglementaire, R3 comme réglementaire en principe).
- Traitements présentés selon les quatre options (réduire, éviter, transférer, accepter), si chacun est appliqué au risque.
- Mention d'une analyse d'impact relative à la protection des données pour la tarification ou la détection, en principe, sans la conduire.

**Erreurs fréquentes**
- *Typologie récitée sans cotation ni traitement*, ou risques formulés comme des thèmes (« la sécurité ») plutôt que comme des événements (`JUR-T01`, `JUR-T03`).
- *IA présentée comme infaillible* ou opportunités sans risques (`ET-19`) ; *apprentissage automatique confondu avec l'IA générative* (`ET-09`).
- *Obligation de transparence de l'AI Act appliquée à l'outil de tarification* : elle vise les systèmes qui interagissent directement avec des personnes ; informer les clients relève ici de l'éthique et de la confiance (R3, R6).
- *Système d'IA classé dans une catégorie de risque de l'AI Act*, analyse juridique de la coupure ou développement d'un modèle — non attendus (`JUR-T07`).
- *Impacts sur les métiers des agences* ou *gouvernance des données télématiques* traités à la place des risques demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Risques du SI, cotation et traitement | événement redouté, vraisemblance, gravité, options de traitement | F12 § 0 et § 2 ; F10 § 1.2 (étape 3) | notion de cours |
| Intelligence artificielle | apprentissage automatique et IA générative ; biais, dépendance, confidentialité ; contrôle humain ; gouvernance | F13 § 1, § 3 et § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025, transparence depuis le 02/08/2026, en principe | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | finalité, minimisation, durée limitée, information, contrat avec le prestataire, délégué | `rgpd` ; F15 § 1, § 4 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.4 – Une architecture de confiance pour les clients, les comptoirs et les boîtiers (4 points)

**Référence au programme**
- §4.2 – Définir et piloter une politique de sécurité du SI : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre d'architecture, authentification multifacteur, accès conditionnel, segmentation et micro-segmentation, chiffrement, signature électronique au sens du règlement eIDAS) ; `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (mesures de sécurité choisies à partir des incidents et assorties d'un indicateur d'efficacité). Limites : aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de reconnaissance formelle d'une norme ; ni politique de sécurité complète, ni rattachement de la responsable de la sécurité.

**Annexes mobilisées** : annexe 3.4 (architecture actuelle, deux incidents de 2027, demande du DSI), annexe 3.6 (Zero Trust, ISO/IEC 27001:2022, eIDAS, RGPD) et annexe 1.1 (portail et application pour les clients, 290 agences, plateforme télématique de TRAMELYS, quatrième objectif de « ROVANDIS 2031 »).

**Barème indicatif (4 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Modèle Zero Trust défini comme un cadre d'architecture, et non un produit (aucune confiance accordée du seul fait de la place dans le réseau ; chaque accès authentifié, autorisé selon le besoin et en contexte, contrôlé ; moindre privilège ; zones séparées ; surveillance continue ; complète la défense en profondeur) et appliqué à la demande du DSI | 0,5 |
| 2 | Authentification forte et accès conditionnel au portail (comptes nominatifs par salarié du client, deuxième facteur, vérification renforcée d'une adresse de livraison nouvelle ou d'une réservation inhabituelle) ; risque : compte usurpé de septembre 2027 (six mini-pelles, environ 240 k€, fraude découverte dix jours plus tard) | 0,5 |
| 3 | Sécurisation des tablettes (identification nominative de l'agent, verrouillage automatique, gestion de flotte mobile, chiffrement du stockage, effacement à distance, accès réservé aux tablettes conformes) ; risque : tablette perdue en novembre 2027, session ouverte, contrats et coordonnées de quelque 900 clients | 0,5 |
| 4 | Authentification mutuelle et chiffrement des échanges des boîtiers (identité propre à chaque boîtier, plateforme authentifiée par le boîtier, échanges et commandes chiffrés, boîtiers d'avant 2022 traités en priorité) ; risque : faux boîtier ou fausse plateforme, données d'usage falsifiées, positions interceptées, commande de coupure usurpée | 0,5 |
| 5 | Segmentation du réseau (zones pour les postes, les tablettes, les bancs de diagnostic des ateliers, les serveurs du siège et l'administration ; flux limités au nécessaire ; micro-segmentation des applications critiques) ; risque : réseau à plat, propagation d'une agence aux serveurs du siège | 0,5 |
| 6 | Signature électronique des contrats et des états de départ et de retour (signature avancée au sens du règlement eIDAS, signataire identifié, horodatage, document rattaché au contrat) ; risque : environ 300 contestations du signataire, environ 5 % de contrats numérisés manquants ou illisibles | 0,5 |
| 7 | Un indicateur d'efficacité par mesure, défini par sa formule, sa source, sa fréquence, sa cible et son axe, et relié au risque traité | 0,5 |
| 8 | Ordre de mise en œuvre justifié (incidents de 2027 d'abord, boîtiers avant la facturation à l'usage du second semestre 2029, segmentation progressive) et conditions (démarche progressive pilotée par la responsable de la sécurité, acceptation par les clients, engagement de TRAMELYS) | 0,5 |

**Réponse attendue**

*Le modèle Zero Trust* (item 1). Le **modèle Zero Trust** est un **cadre d'architecture**, et non un produit qu'on achète : il n'accorde **aucune confiance par défaut** à un utilisateur, à un équipement ou à un flux du seul fait de sa place dans le réseau ; **chaque accès** est authentifié, autorisé selon le besoin et selon le contexte (identité, état de l'équipement, sensibilité de la ressource) et contrôlé ; il applique le **moindre privilège**, découpe le réseau en **zones** aux échanges limités et surveille en continu ; il complète la défense en profondeur sans la remplacer (annexe 3.6 ; F12 § 3). Il répond exactement à la demande de M. GALVERDIN : aujourd'hui, être « dans le réseau » (une tablette d'agence, un boîtier qui présente un numéro connu, un compte client valide) suffit pour être cru.

| Mesure | Contenu appliqué au cas | Risque traité (annexe 3.4) | Indicateur d'efficacité |
|---|---|---|---|
| **M1 – Authentification forte et accès conditionnel au portail** (item 2) | un **compte nominatif** par salarié du client, avec des droits selon son rôle (consulter, réserver), gérés par un administrateur désigné chez le client ; **deuxième facteur** (code à usage unique ou application) pour toute connexion qui permet de réserver ; **accès conditionnel** : un nouvel appareil, une adresse de livraison jamais utilisée ou une réservation inhabituelle (plusieurs engins, chantier inconnu) déclenchent une nouvelle authentification et une vérification par l'agence auprès d'un contact connu du client ; mots de passe plus longs | usurpation d'un compte par un mot de passe dérobé ailleurs : en septembre 2027, six mini-pelles livrées sur un faux chantier, environ 240 k€, fraude découverte dix jours plus tard ; comptes partagés qui empêchent de savoir qui a réservé | **taux de comptes clients autorisés à réserver protégés par un deuxième facteur** = nombre de comptes actifs autorisés à réserver et protégés par un deuxième facteur / nombre de comptes actifs autorisés à réserver ; source : annuaire des comptes du portail ; mensuelle ; cible 100 % fin 2028 ; axe client |
| **M2 – Sécurisation des tablettes des comptoirs** (item 3) | **identification nominative** de chaque agent sur la tablette partagée (code ou badge), **verrouillage automatique** après quelques minutes ; **gestion de flotte mobile** (*Mobile Device Management*) : inventaire, **chiffrement du stockage**, verrouillage et **effacement à distance**, applications autorisées seulement ; **accès conditionnel** : seules les tablettes inscrites et conformes atteignent le logiciel de gestion de la location ; aucune donnée des clients conservée sur la tablette | tablette perdue en novembre 2027, session ouverte, donnant accès aux contrats et aux coordonnées de quelque 900 clients, sans effacement possible : atteinte aux données personnelles des contacts des clients ; compte unique par agence qui empêche toute traçabilité | **taux de tablettes gérées et conformes** = nombre de tablettes inscrites dans la gestion de flotte, chiffrées et à jour / nombre de tablettes en service ; source : console de gestion de flotte et inventaire de la DSI ; mensuelle ; cible 100 % fin 2028 ; axe processus |
| **M3 – Authentification mutuelle et chiffrement des échanges des boîtiers** (item 4) | **identité propre à chaque boîtier** (certificat) vérifiée par la plateforme, et **plateforme authentifiée par le boîtier** ; **échanges et commandes chiffrés** ; commande de coupure signée et limitée à un matériel à la fois ; remplacement ou mise à jour des boîtiers d'avant 2022, environ 40 %, au fil de la maintenance, en commençant par les matériels qui passeront à la facturation à l'usage ; engagement correspondant demandé à TRAMELYS | aujourd'hui, la plateforme accepte tout boîtier qui présente un numéro connu et le boîtier ne vérifie pas la plateforme : un faux boîtier peut envoyer des heures fausses (demain des factures fausses), une fausse plateforme peut envoyer une commande de coupure ; les positions transmises en clair révèlent l'activité des conducteurs | **part des boîtiers des matériels facturés à l'usage authentifiés et chiffrés** = nombre de boîtiers des matériels facturés à l'usage qui communiquent avec authentification mutuelle et chiffrement / nombre de boîtiers des matériels facturés à l'usage ; source : rapport de la plateforme de TRAMELYS ; trimestrielle ; cible 100 % des matériels facturés à l'usage au second semestre 2029 ; axe processus |
| **M4 – Segmentation du réseau** (item 5) | découpage en **zones** : postes des agences, tablettes, bancs de diagnostic des ateliers, serveurs du siège, administration ; **flux entre zones limités au strict nécessaire** et contrôlés ; **micro-segmentation** autour des applications critiques (logiciel de gestion de la location, PGI) ; accès aux applications fondé sur l'identité de l'utilisateur et l'état de son équipement, non sur sa présence dans le réseau | réseau à plat : depuis n'importe quel équipement d'une agence, on joint les serveurs du siège ; une tablette perdue, un poste infecté ou un banc de diagnostic compromis peut servir de point d'entrée vers le PGI et le logiciel de location (mouvement latéral) | **part des agences raccordées en zones séparées** = nombre d'agences dont les équipements sont répartis en zones aux flux contrôlés / nombre total d'agences (290) ; source : inventaire du réseau tenu par la DSI ; trimestrielle ; cible 100 % fin 2029 ; axe processus |
| **M5 – Signature électronique des contrats** (item 6) | contrats et états de départ et de retour **signés électroniquement** sur la tablette ou sur le portail ; **signature avancée** au sens du règlement eIDAS : signataire identifié (code reçu sur son téléphone ou compte protégé par M1), toute modification ultérieure détectable ; **horodatage** ; document rattaché au contrat et conservé ; la signature qualifiée, équivalente à la signature manuscrite, peut être réservée aux contrats-cadres des grands comptes | environ 300 contestations de l'identité du signataire en 2027 ; environ 5 % de contrats numérisés manquants ou illisibles ; absence de preuve de l'état du matériel (même chaîne que les litiges sur les dommages) | **taux de contrats signés électroniquement** = nombre de contrats signés électroniquement / nombre de contrats conclus ; source : logiciels de gestion de la location ; mensuelle ; cible 90 % fin 2029 ; axe client |

*Ordre de mise en œuvre et conditions* (item 8).
1. **En 2028, M1 et M2**, qui répondent aux deux incidents de 2027 et se déploient vite : deuxième facteur et vérification des adresses de livraison nouvelles d'abord pour les comptes qui réservent ; gestion de flotte des 600 tablettes.
2. **Avant le second semestre 2029, M3**, préalable à la facturation à l'usage et à toute coupure à distance : la facture ne peut pas dépendre d'un boîtier qu'on ne sait pas authentifier.
3. **De 2028 à 2029, M4**, par étapes : serveurs critiques et bancs de diagnostic d'abord, puis agences.
4. **En 2029, M5**, avec l'état de départ et de retour électronique, avant le libre-service.

La démarche est **progressive** : Zero Trust ne s'achète pas, il se construit mesure après mesure, sous le pilotage de la responsable de la sécurité du SI. Elle suppose l'**acceptation par les clients** (deuxième facteur proposé dans l'application, sans alourdir la réservation courante), l'**engagement de TRAMELYS** pour les boîtiers, et s'inscrit dans une démarche de management de la sécurité conforme en principe à ISO/IEC 27001:2022, dont les mesures couvrent le contrôle des accès, l'authentification, la cryptographie et la sécurité des réseaux (annexe 3.6).

**Réponses tolérées**
- Authentification par lien ou application sans mot de passe pour le portail, si l'accès conditionnel est maintenu pour les réservations à risque.
- Indicateurs différents, s'ils sont complets et mesurent l'efficacité de la mesure (par exemple, pour M2, délai entre la déclaration de perte d'une tablette et son effacement, cible moins d'une heure ; pour M1, nombre de réservations frauduleuses, cible 0).
- Signature électronique simple acceptée pour les états de retour courants, si le candidat explique sa force probante plus faible.
- Ordre différent, s'il est justifié par les risques et le calendrier de la location connectée.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* à acheter ou comme une réponse à tous les risques (`JUR-S03`, `ET-04`).
- *Mesures sans risque ni indicateur*, ou indicateurs génériques et incomplets (`JUR-S05`, `ET-18`).
- *Authentification forte confondue avec un mot de passe complexe* (`ET-28`) ; *MDM mobile confondu avec la gestion des données de référence* (`ET-13`) ; *micro-segmentation confondue avec la segmentation applicative* (`ET-14`).
- *Paramétrage d'équipements, test technique de sécurité ou démarche de reconnaissance formelle d'une norme* — non attendus (`JUR-T07`) ; *norme, référentiel et solution confondus* (`JUR-S06`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle Zero Trust | cadre d'architecture, aucune confiance implicite, accès authentifié et autorisé, zones, défense en profondeur | `zero_trust_anssi` ; F12 § 3 | avis de 2021 |
| Architecture de confiance | authentification multifacteur, accès conditionnel, gestion de flotte mobile, micro-segmentation, chiffrement, indicateurs d'efficacité | F12 § 3 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; mesures sur les accès, l'authentification, la cryptographie, les réseaux | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Règlement eIDAS | services de confiance ; signature simple, avancée, qualifiée ; horodatage | `eidas_910_2014`, `eidas2` ; F06 § 5 | en vigueur |
| RGPD | sécurité des données des contacts des clients et des conducteurs | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Des données de durabilité du parc fiables et traçables (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de responsabilité dans le SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données ESG ; rôle du SI et de la DSI ; champ et calendrier fournis par l'énoncé, jamais calculés). Limites : aucun assujettissement à déterminer ; aucun code d'exigence ni point de données des ESRS ; aucun calcul d'émissions ; aucune analyse comptable ; ni indicateurs de gestion des agences, ni gouvernance des données télématiques.

**Annexes mobilisées** : annexe 3.5 (observations du vérificateur, constats de M. MANSERAC, directeur de la durabilité), annexe 3.6 (CSRD, ESRS révisées) et annexe 1.1 (tableurs pour le reporting de durabilité, entrepôt de données, deux filiales, troisième objectif de « ROVANDIS 2031 », état de durabilité publié depuis l'exercice 2024).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | CSRD et ESRS présentées en principe : directive qui impose aux entreprises dans le champ, comme ROVANDIS (fait donné), un état de durabilité dans le rapport de gestion, vérifié par un vérificateur indépendant ; ESRS, normes de publication (transversales et thématiques ; climat pour les émissions liées au carburant, ressources et économie circulaire pour le parc) ; double matérialité ; ESRS révisées pour l'exercice 2027 | 0,5 |
| a-2 | Collecte et traçabilité appliquées au parc : périmètre du groupe, filiales comprises (données de MORLEVANT Modulaire en retard et estimées) ; sources identifiées et collecte reproductible (neuf sources, tableurs recopiés à la main) ; piste d'audit du chiffre publié jusqu'à la facture ou à l'extraction de la plateforme, corrections tracées | 0,5 |
| a-3 | Fiabilité appliquée : exactitude et exhaustivité (double comptage des matériels équipés ravitaillés par une agence, erreur de formule), estimations documentées et expliquées (matériels non équipés), part des matériels électriques vérifiable (motorisation absente de deux logiciels), calendrier compatible avec une publication fin avril 2028 ; informations vérifiables pour le vérificateur | 0,5 |
| b-1 | Première mesure, rattachée à une observation et précisant le rôle du SI et de la DSI (par exemple un référentiel commun des données du parc, dont la motorisation et l'équipement en boîtier, obligatoire dans les logiciels de gestion de la location : observation 5 et, pour l'équipement en boîtier, observation 1) | 0,5 |
| b-2 | Deuxième mesure, même exigence (par exemple une collecte automatisée vers l'entrepôt de données en remplacement des tableurs, avec une règle unique de calcul du carburant : observations 1, 2 et 4) | 0,5 |
| b-3 | Troisième mesure, même exigence (par exemple une piste d'audit et des contrôles automatiques de complétude, de cohérence et de double comptage, avec méthodes d'estimation documentées : observations 1 et 3) | 0,5 |
| b-4 | Quatrième mesure, même exigence (par exemple une gouvernance des données de durabilité et un calendrier de collecte : la direction de la durabilité propriétaire des indicateurs et des méthodes, la DSI architecte de la collecte et garante de la traçabilité, des correspondants dans les filiales, un outil de reporting choisi avec la DSI : observation 4 et toutes les autres) | 0,5 |

**Réponse attendue**

*a) Les exigences de la CSRD et des ESRS appliquées au parc.*

**Le cadre** (item a-1). La **CSRD** est une **directive** européenne (directive (UE) 2022/2464, modifiée en 2025 et par la directive (UE) 2026/470) : les entreprises dans son champ, ce qui est le cas de ROVANDIS (fait donné, aucun assujettissement à déterminer), publient dans leur rapport de gestion un **état de durabilité** établi selon les **ESRS**, et le font vérifier par un **vérificateur indépendant**. Les **ESRS** sont des **normes de publication** : des normes transversales (exigences générales, informations générales) et des normes thématiques ; pour le parc, la norme sur le **climat** (émissions liées au carburant des matériels, premier poste des émissions publiées) et celle sur les **ressources et l'économie circulaire** (durée de vie et fin de vie des matériels) sont les plus concernées. L'état repose sur la **double matérialité** : les impacts du parc sur l'environnement et les effets des enjeux de durabilité sur le groupe (annexe 3.6 ; fiche commune § 1, § 2 et § 5). L'état de 2026 a été établi selon les ESRS de 2023 ; celui de 2027, en préparation, le sera selon les **ESRS révisées**, applicables aux exercices ouverts à compter du 1er janvier 2027.

**Collecte et traçabilité** (item a-2).
- **Périmètre** : l'état porte sur la société mère **et ses filiales** : les données de SELMORAC Élévation et de MORLEVANT Modulaire doivent être collectées comme celles du réseau historique ; arrivées trois semaines en retard et estimées pour décembre, celles de MORLEVANT Modulaire fragilisent tout le périmètre (observation 4).
- **Collecte reproductible** : chaque donnée a une **source identifiée** et une **méthode** stable d'une année à l'autre ; or la collecte repose sur neuf sources, trois personnes et une dizaine de semaines de travail chaque année, et les tableurs des filiales sont recopiés à la main dans un tableur central d'une quarantaine d'onglets, en plusieurs versions (observation 2).
- **Traçabilité** : on doit pouvoir **remonter de chaque chiffre publié à ses données sources** (factures de carburant, extractions de la plateforme télématique) et retrouver **qui a corrigé quoi** ; ce n'est pas le cas pour les deux filiales (observation 3) : c'est la **piste d'audit** des données de durabilité.

**Fiabilité** (item a-3).
- **Exactitude et exhaustivité** : certains matériels équipés ravitaillés par une agence sont **comptés deux fois** (boîtier et facture) ; une **erreur de formule** a été trouvée par le vérificateur (observations 1 et 2).
- **Estimations** : l'estimation des émissions des matériels non équipés à partir des factures est admise si ses **hypothèses et ses limites sont expliquées** ; sa méthode n'est pas documentée (observation 1, annexe 3.6).
- **Vérifiabilité** : la part de **18 %** de matériels électriques, recomptée à la main faute de champ « motorisation » dans deux logiciels sur trois, n'est pas vérifiable ; or le plan « ROVANDIS 2031 » vise **35 %** en 2031 : une trajectoire qu'on ne sait pas mesurer ne se pilote pas (observation 5).
- **Délais** : la publication de fin avril 2028 exige une collecte terminée tôt dans l'année, ce que la collecte manuelle ne permet pas ; le vérificateur examinera les suites données à ses observations.

*b) Quatre mesures qui précisent le rôle du SI et de la DSI.*

| Mesure | Contenu | Observations traitées | Rôle du SI et de la DSI |
|---|---|---|---|
| **M1 – Un référentiel commun des données du parc** (item b-1) | dictionnaire commun des données de chaque matériel (numéro de série, motorisation thermique, hybride ou électrique, carburant, équipé ou non d'un boîtier, réseau), défini avec la direction de la durabilité ; champs **obligatoires** dans les trois logiciels de gestion de la location, puis dans le futur logiciel commun ; reprise des listes d'achats pour compléter l'existant | 5 ; 1 (savoir quels matériels sont équipés évite le double comptage) | la DSI rend les champs obligatoires et contrôle leur qualité ; la direction de la durabilité fixe les définitions |
| **M2 – Une collecte automatisée vers l'entrepôt de données** (item b-2) | flux réguliers depuis la plateforme de TRAMELYS (consommations mesurées), le PGI (factures de carburant et d'énergie), les logiciels de gestion de la location et les systèmes des filiales vers l'**entrepôt de données**, à la place des tableurs ; **règle unique** : un matériel équipé est compté par son boîtier, les factures de carburant ne servent qu'aux matériels non équipés ; outil de reporting choisi **avec** la DSI, alimenté par l'entrepôt | 1, 2, 4 | la DSI conçoit et exploite la chaîne de collecte, de la source à la restitution ; le SI remplace la recopie manuelle |
| **M3 – Une piste d'audit et des contrôles automatiques** (item b-3) | **journal** des chargements et des corrections (qui, quand, quoi, pourquoi) ; versions datées des règles de calcul ; **contrôles** de complétude (toutes les agences et les deux filiales chargées), de cohérence (consommation par heure de fonctionnement dans une fourchette plausible) et de double comptage ; méthodes d'estimation documentées et conservées avec les données | 1, 3 | la DSI garantit l'intégrité, la sécurité et la traçabilité des données ; le vérificateur peut remonter de chaque chiffre à sa source |
| **M4 – Une gouvernance et un calendrier de collecte** (item b-4) | rôles écrits : la direction de la durabilité **propriétaire** des indicateurs et des méthodes, la DSI **architecte de la collecte et garante de la qualité et de la traçabilité**, un correspondant dans chaque filiale qui valide ses données ; **calendrier** de collecte mensuelle et de clôture annuelle partagé avec les filiales, compatible avec la publication de fin avril ; revue des observations avec le vérificateur ; projets de durabilité arbitrés avec la DSI | 4 et toutes | la DSI cesse de considérer que les données de durabilité « ne sont pas son sujet » : elle en est l'architecte et la garante, la direction de la durabilité restant responsable du contenu (F14 § 2) |

Ces mesures font de la durabilité une composante du SI, et non un ajout de fin d'année : elles servent le troisième objectif de « ROVANDIS 2031 » (fiabiliser les données de durabilité) et le pilotage de la trajectoire de 35 % de matériels électriques.

**Réponses tolérées**
- Mention des informations de la taxonomie européenne incluses dans l'état de durabilité, ou de la chaîne de valeur (carburant acheté par les clients), en principe, sans calcul.
- Autres mesures pertinentes rattachées à une observation : formation des correspondants des filiales ; contrôle interne des données de durabilité confié à une fonction indépendante de leur production.
- Vocabulaire des ESRS de 2023 (« double importance », « déclaration relative à la durabilité ») accepté.

**Erreurs fréquentes**
- *CSRD réduite à un rapport annuel*, ou rôle de la DSI confondu avec celui du vérificateur (`ET-17`).
- *Calcul d'émissions, codes d'exigences ou points de données des ESRS, détermination de l'assujettissement* — non attendus (`JUR-T07`) ; statut réglementaire affirmé sans renvoi à l'annexe datée (`ET-41`).
- *Mesures limitées à l'achat d'un outil de reporting*, sans données de référence, contrôles ni gouvernance (`JUR-T01`) ; *indicateurs de gestion des agences* traités à la place des données de durabilité.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | état de durabilité des entreprises dans le champ, dans le rapport de gestion, vérifié ; champ donné par l'énoncé | `csrd`, `csrd_omnibus` ; fiche commune § 3 et § 5 | en vigueur ; directive (UE) 2026/470 non transposée en France |
| ESRS révisées | normes transversales et thématiques ; double matérialité ; exercices ouverts à compter du 01/01/2027, choix pour 2026 | `esrs_2026` ; fiche commune § 2 ; `ue4/fiches/F12` § 7, § 13 et § 17 | applicable aux exercices ouverts à compter du 01/01/2027 |
| Rôle de la DSI dans les données de durabilité | architecte de la collecte, garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |
| Piste d'audit | remonter du chiffre publié à la source, corrections tracées | F10 § 3.2 | notion de cours |
