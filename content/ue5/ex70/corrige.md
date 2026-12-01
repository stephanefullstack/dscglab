# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 70 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement ; § 3, schéma directeur et portefeuille, pour mémoire ; § 4, relations entre la DSI, la direction générale et les métiers), F02 gouvernance et référentiels (§ 2, gouvernance et management ; § 6, comitologie), F03 architecture et urbanisation (§ 1, urbanisation ; § 2, cartographies ; § 3, interopérabilité et intégration), F04 ESN et contrats (§ 1, typologie des contrats ; § 3, niveaux de service ; § 4, réversibilité ; § 5, gouvernance de la relation ; § 6, dépendance et informatique fantôme), F05 projets et changement (§ 1, acteurs ; § 2, cycle en V, Scrum, hybride ; § 3, cahier des charges ; § 5, risques ; § 6, qualité, recette, mise en production), F13 intelligence artificielle (§ 1, typologie ; § 2, usages et conditions ; § 3, risques ; § 4, gouvernance de l'IA ; § 5, AI Act), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Technologies, exigences des clients et orientations du système d'information | `1.1.d` Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 4 |
| 1.2 Le pilote d'IA de Saint-Orbès et la gouvernance des projets d'IA en production | `1.2.c` Enjeux relationnels entre DSI, direction générale et directions métiers ; `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité | 3 |
| 1.3 La cartographie du système d'information des usines et son urbanisation | `1.3.b` Cartographie applicative et fonctionnelle des SI ; `1.3.c` Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle | 3 |
| 1.4 Le contrat avec TREVANIS Numérique | `1.4.b` Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle | 2 |
| 1.5 La méthode et les jalons du projet FRAISURE | `1.5.b` Méthodologies de gestion de projet (cycle en V, agile, hybride) ; `1.5.a` Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable | 2 |
| **Dossier 1 – Aligner le système d'information sur « Cadences 2030 » et préparer le déploiement du MES groupe** |  | **14** |

Répartition indicative : connaissances (veille et modèle économique, alignement, relations entre la DSI et les métiers, gouvernance de l'IA, cartographies, urbanisation et interopérabilité, types de contrats, méthodes de projet, jalons) environ 3 points (items 1.1 a-1 et b-1, et les définitions incluses dans les autres items) ; analyse des annexes et recommandations environ 11 points, soit près de 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 1.1 – Technologies, exigences des clients et orientations du système d'information (4 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.d` « Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limites : « Ne pas confondre alignement stratégique et simple adéquation technique. » « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (technologies, exigences des clients, concurrent), 1.1 (clients, machines, système d'information, plan « Cadences 2030 » dans la présentation), 1.4 (ressaisies dans les portails) et 1.6 (alignement, veille et analyse d'impact, intelligence artificielle).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Veille active et analyse d'impact définies ; modèle économique défini (valeur apportée aux clients, ressources et partenaires, revenus) ; gains annoncés rapportés à leurs conditions | 0,5 |
| a-2 | Technologie analysée selon les trois angles demandés : création de valeur reliée à un objectif du plan ; dépendances et conditions tirées de l'annexe 1.2 ; position face aux concurrents | 0,5 |
| a-3 | Technologie analysée selon les trois angles demandés : création de valeur reliée à un objectif du plan ; dépendances et conditions tirées de l'annexe 1.2 ; position face aux concurrents | 0,5 |
| a-4 | Exigences des clients : les données deviennent une part de l'offre ; dépendance accrue (70 % du chiffre d'affaires, portails, échéances 2028, évaluation de la cybersécurité, réduction du nombre de fournisseurs) ; position face à FORVANDE Précision ; écart avec la pratique actuelle (2 à 5 jours contre 24 heures, ressaisies) | 0,5 |
| b-1 | Alignement stratégique défini (cohérence permanente, dynamique, non réduite à un choix technique) et appliqué au cas | 0,5 |
| b-2 | Trois orientations, chacune reliée à un objectif de « Cadences 2030 » et à un risque à maîtriser (0,5 par orientation complète ; la mesure qui maîtrise le risque est valorisée sans être exigée) | 1,5 |

**Réponse attendue**

*1.1 a) – L'impact des technologies et des exigences des clients sur le modèle économique*

La **veille technologique** active ne se borne pas à repérer des nouveautés : elle apprécie les gains annoncés au regard de leurs conditions, puis leurs **effets sur le modèle économique** (annexe 1.6). Le modèle économique décrit la valeur que l'entreprise apporte à ses clients, les ressources et les partenaires dont elle dépend pour la produire, et la façon dont elle en tire ses revenus. Chez SOLMÉRAC Industries, sous-traitant de rang 1, la valeur tenait jusqu'ici à la pièce livrée conforme et à l'heure ; l'annexe 1.2 montre qu'elle tient désormais aussi aux **données** qui accompagnent la pièce. Les gains de l'annexe 1.2 sont ceux qu'annoncent des fournisseurs et des entreprises visitées : ils ne sont pas vérifiés chez SOLMÉRAC Industries (0,5 pt).

Le candidat analyse deux des trois technologies (0,5 pt chacune) :

| Technologie | Création de valeur | Dépendance et conditions | Position face aux concurrents |
|---|---|---|---|
| **Contrôle visuel des pièces par IA** (apprentissage automatique) | qualité : défauts d'aspect non détectés divisés par deux, ce que confirme le pilote de Saint-Orbès (de 10 à 4 par trimestre sur quatre références, annexe 1.3) ; objectif 2 (rebut de 4 % à 2 %, moins de réclamations) ; temps de contrôle réduit d'environ 40 %, ce qui aide à absorber + 30 % de pièces sans contrôleurs supplémentaires (objectif 1) | le gain n'est acquis qu'après acceptation du changement de méthode de contrôle par **chaque client** ; dépendance aux données (milliers d'images étiquetées par famille, images de pièces des clients), au fournisseur de la solution et aux compétences des ingénieurs qualité, qui doivent comprendre les rejets ; la décision reste au contrôleur | argument de qualité auprès de clients qui réduisent le nombre de leurs fournisseurs ; avantage fragile si la solution est achetée par tous sur le marché : la valeur vient des données et de l'intégration au contrôle, pas de l'outil |
| **Jumeau numérique des lignes d'usinage** | 10 à 15 % de capacité sans machine nouvelle, soit un tiers à la moitié des + 30 % visés (objectif 1) ; capacité de promettre des délais fiables, utile pour confirmer une capacité en 48 heures à TORSAVEN Moteurs | suppose des données de fabrication fiables et en temps réel, donc un MES dans chaque usine : aujourd'hui, trois usines sur quatre travaillent sur papier (annexe 1.4) ; compétences rares, projet de plusieurs années ; la DSI groupe est mobilisée par FRAISURE jusqu'en 2030 | levier des grands sous-traitants ; à préparer (données du MES) plutôt qu'à lancer avant le MES groupe : sans données, le jumeau simule un atelier qui n'existe pas |
| **Surveillance des machines par capteurs** | arrêts imprévus réduits d'environ 30 % : capacité et délais tenus (objectif 1) ; énergie visible par machine et par pièce : seul moyen de mesurer l'objectif 4 (− 25 % d'énergie par pièce) | 120 des 210 machines transmettent déjà des données, 90 doivent être équipées ; réseau d'atelier, compétences d'analyse des données ; raccordement des machines à encadrer avec la DSI groupe (exigence de cybersécurité des clients, objectif 3) | gain de compétitivité par les coûts et la fiabilité des délais ; technologie accessible rapidement, en partie sur l'existant |

**Les exigences numériques des deux premiers clients** (0,5 pt) changent davantage le modèle que les technologies, et plus vite :
- **création de valeur** : la proposition de valeur devient « la pièce et ses données » : certificat et cotes déposés sous 24 heures (AVERNYS, 1er juillet 2028), prévisions partagées chaque semaine et capacité confirmée sous 48 heures (TORSAVEN Moteurs, 1er janvier 2028), visibilité de l'avancement des commandes ; le système d'information entre dans l'offre au lieu de rester une fonction de support ;
- **dépendance** : 70 % du chiffre d'affaires dépend de deux clients qui imposent leurs portails, leurs formats et leurs délais ; l'évaluation annuelle de la cybersécurité devient une condition pour être consulté sur les nouvelles références ; la réduction de 40 à 25 fournisseurs de rang 1 chez AVERNYS retient « ceux qui partagent leurs données en temps réel » : être écarté menacerait une part décisive de l'activité ;
- **position face aux concurrents** : FORVANDE Précision offre déjà la visibilité en temps réel et a gagné trois références de pièces de moteur chez TORSAVEN Moteurs ; SOLMÉRAC Industries ressaisit à la main, avec l'équivalent de six personnes à temps plein, des certificats déposés 2 à 5 jours après l'expédition et des prévisions téléchargées chaque mois (annexes 1.2 et 1.4) : à pratique inchangée, il ne tiendra ni le délai de 24 heures ni celui de 48 heures.

Conclusion : les exigences des clients sont une menace à court terme (2028) ; les technologies sont des leviers dont la valeur dépend d'un préalable commun, des données de fabrication fiables, que seul le MES groupe apportera dans les quatre usines.

*1.1 b) – L'alignement et trois orientations du système d'information*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du système d'information avec celle de l'organisation (annexe 1.6 ; F01 § 1). Il est dynamique : « Cadences 2030 » et les exigences des clients obligent à le refaire ; il est réciproque : les données partagées avec les clients deviennent un argument commercial ; il ne se réduit pas à l'achat d'une technologie, ni au choix d'un progiciel unique. Chez SOLMÉRAC Industries, le système d'information « construit usine par usine » sert chaque usine, pas le groupe ni ses clients : c'est un désalignement (0,5 pt).

Trois orientations (0,5 pt chacune, si l'objectif et le risque sont reliés) :

| Orientation | Objectif de « Cadences 2030 » servi | Risque à maîtriser et mesure |
|---|---|---|
| **1. Échanger les données avec les donneurs d'ordre sans ressaisie** : dépôt automatique des certificats et des cotes, réception des prévisions chaque semaine, puis accès des clients à l'avancement de leurs commandes ; d'abord pour AVERNYS et TORSAVEN Moteurs, avant juillet 2028 | objectif 1 (cadences sans dégrader les délais : capacité confirmée sous 48 heures) ; objectif 2 (traçabilité de chaque pièce restituée au client) | **dépendance** aux portails et aux formats imposés par les clients, et **propagation d'erreurs** transmises automatiquement : contrôle des données avant envoi, propriétaire de chaque flux, référentiel commun des références (question 1.3) |
| **2. Faire du MES groupe le socle commun des données de fabrication et de qualité** dans les quatre usines, avec des référentiels communs ; il enregistre aussi l'énergie consommée par ordre de fabrication | objectif 2 (rebut, traçabilité) ; objectif 1 (pilotage de la charge) ; objectif 4 (mesure de l'énergie par pièce, demandée par le directeur industriel, annexe 1.5) | **dérive du projet FRAISURE** (besoins flous, quatre usines, Valcor en avril 2030) et **dépendance à l'ESN** : pilote, jalons, compétences internes (questions 1.4 et 1.5) |
| **3. Adopter les technologies d'atelier selon leur contribution et leurs préalables** : capteurs d'abord (énergie, disponibilité, en partie sur 120 machines déjà connectées), contrôle visuel par IA étendu sous gouvernance et après accord des clients, jumeau numérique préparé pour l'après-MES | objectif 4 (énergie) ; objectif 2 (défauts non détectés) ; objectif 1 (capacité) | **dispersion et informatique fantôme** (pilote de Saint-Orbès, huit autres idées d'IA) et **gains surestimés** : instance de décision et critères (question 1.2), mesure des gains réels avant extension |

Priorité : l'orientation 1 a l'échéance la plus proche (TORSAVEN Moteurs en janvier 2028, AVERNYS en juillet 2028) ; elle s'appuie d'abord sur les PGI et le MES de Valcor, puis sur le MES groupe.

**Réponses tolérées**
- Analyse de toute paire de technologies, si chacune est reliée à un objectif du plan et à ses conditions ; analyse des trois technologies acceptée, sans bonification.
- Avis sur le calendrier d'une technologie au regard du MES groupe, valorisé dans la limite de l'item.
- Orientation tournée vers la **sécurité intégrée aux projets et prouvable aux clients** (objectif 3 ; risque : ne plus être consulté pour les nouvelles références ; mesure : exigences de sécurité dans chaque projet, preuves réunies pour l'évaluation annuelle), à la place de l'une des trois, sans analyse détaillée des risques.
- Référence au modèle d'alignement stratégique (Henderson et Venkatraman, 1993) ou à la chaîne de valeur, si elle sert l'analyse et ne remplace pas l'application au cas.
- Lecture du jumeau numérique comme orientation de long terme (après 2030), si elle est justifiée par l'absence de données.

**Erreurs fréquentes**
- *Alignement réduit à un choix technique* (« acheter un jumeau numérique », « un seul PGI ») (`JUR-G02` ; ET-06) — il s'agit d'orienter le système d'information vers les objectifs du plan et les exigences des clients.
- *Gains annoncés repris comme acquis, sans leurs conditions* (`JUR-T03` analyser, ne pas décrire ; ET-19 opportunités sans risques) — l'annexe précise que les gains ne sont pas vérifiés et dépendent des données, des compétences et de l'accord des clients.
- *Contrôle visuel par IA présenté comme une IA générative* (ET-09) — c'est un modèle d'apprentissage automatique qui classe des images.
- *Exigences des clients traitées comme une contrainte administrative, sans effet sur le modèle économique* (`JUR-T08` exploiter toutes les annexes) — elles conditionnent la consultation et la part du chiffre d'affaires.
- *Orientations sans objectif ni risque, ou chiffrées* (`JUR-T07` répondre à la seule question posée) — aucun chiffrage n'est demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Alignement stratégique | cohérence permanente, dynamique et réciproque ; erreur de la standardisation technique | F01 § 1 et § 8 ; ET-06 | notion de cours |
| Veille technologique et effets sur le modèle économique | veille active et prospective | F01 § 0 (1.1.d) | notion de cours |
| Apprentissage automatique et IA générative | distinction des deux familles | F13 § 1 ; ET-09 | notion de cours |

---

### 1.2 – Le pilote d'IA de Saint-Orbès et la gouvernance des projets d'IA en production (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.c` « Enjeux relationnels entre DSI, direction générale et directions métiers » ; `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »
- Lien avec §1.3 (`1.3.d`, usages de l'IA) : l'IA est analysée dans ses effets métiers (F13 § 4).

**Annexes mobilisées** : annexes 1.3 (courriels, positions du comité exécutif), 1.1 (organigramme : DSI groupe sous la direction de la transformation, directeurs d'usine sous la direction industrielle), 1.2 (conditions du contrôle visuel par IA) et 1.6 (gouvernance, informatique fantôme, AI Act, ISO/IEC 42001:2023).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Notions posées : gouvernance (évaluer, orienter, surveiller), DSI « fournisseur » ou « partenaire », informatique fantôme ; le pilote qualifié comme un projet mené hors de toute gouvernance, et non comme une faute individuelle | 0,5 |
| a-2 | Enjeux analysés entre les quatre acteurs (DSI groupe, directeur d'usine, direction industrielle, direction générale), avec la direction de la qualité : temporalités, objectifs, arbitrage absent, contagion ; 0,5 par couple d'acteurs bien analysé, dans la limite de 1 | 1 |
| b-1 | Instance (composition, présidence, fréquence, lien avec le comité exécutif) et parties prenantes associées, dont les clients et les utilisateurs | 0,5 |
| b-2 | Trois critères de décision dont un de durabilité, appliqués au cas | 0,5 |
| b-3 | Deux indicateurs complets (formule, source, fréquence, cible, axe), reliés aux enjeux relevés | 0,5 |

**Réponse attendue**

*1.2 a) – Les enjeux relationnels révélés par le pilote*

La **gouvernance du système d'information** est la façon dont la direction évalue, oriente et surveille l'usage du système d'information (annexe 1.6 ; F02 § 2). Les relations entre la DSI et les métiers vont d'une DSI « fournisseur », qui répond aux demandes, à une DSI « partenaire », qui construit les projets avec eux (F01 § 4). Le pilote de Saint-Orbès est un cas d'**informatique fantôme** : une solution souscrite en ligne par une usine, sans la DSI groupe ni les achats (F04 § 6). Il ne révèle pas une faute d'un directeur, mais l'absence de règles et d'instance pour décider des projets d'IA (0,5 pt).

| Acteurs | Enjeu relationnel | Faits de l'annexe 1.3 |
|---|---|---|
| **Directeur d'usine ↔ DSI groupe** | deux temporalités et deux responsabilités : l'usine rend compte chaque mois de son rebut ; la DSI groupe applique un cycle budgétaire et renvoie au MES ; perçue comme un frein, elle est contournée ; à l'inverse, elle découvre les projets « quand ils tombent en panne » et refuse de soutenir ce qu'elle ne connaît pas : méfiance réciproque, mais ouverture (« je ne veux pas être la DSI qui dit non » ; « qu'elle sécurise l'outil au lieu de l'arrêter ») | demande de janvier sans réponse ; « la DSI met six mois à répondre » ; abonnement payé par le budget de l'usine ; découverte lors de la coupure du 2 novembre |
| **Direction industrielle ↔ DSI groupe et directeurs d'usine** | la ligne hiérarchique des usines (directeur industriel) fixe des objectifs de rebut sans canal vers la DSI groupe, rattachée depuis septembre 2027 à la direction de la transformation ; le directeur industriel savait et a laissé faire, sans arbitrer (« je ne peux pas arbitrer seul ») : sponsor implicite, sans décision formelle ; risque de rivalité entre la direction industrielle et la direction de la transformation | M. SAUVETERNE « savait que nous testions un outil » ; « les usines doivent pouvoir innover » |
| **Direction générale ↔ ensemble** | le directeur général veut concilier initiative des usines et maîtrise du groupe ; il attend un cadre, pas une interdiction ; la contagion (Brassignac, Portugal, huit autres idées) rend la décision urgente : sans règle, chaque usine aura sa solution | « ni freiner les usines ni découvrir des projets par hasard » ; règles communes attendues en décembre |
| **Direction de la qualité ↔ usine et DSI** | partie prenante oubliée : le contrôle des pièces engage la relation avec les clients ; changer de méthode sans accord expose le groupe auprès d'AVERNYS ; les ingénieurs qualité ne peuvent pas expliquer les rejets | « AVERNYS n'a pas été informé » |

Le candidat obtient 0,5 pt par couple d'acteurs analysé (enjeu et faits), dans la limite de 1 pt. Conclusion : le conflit porte moins sur l'outil, dont les résultats sont bons, que sur la **place de chacun** dans la décision ; la gouvernance doit rendre la DSI groupe partenaire des usines et associer la qualité dès l'idée.

*1.2 b) – Une gouvernance des projets d'IA en production*

**L'instance et les parties prenantes** (0,5 pt) :

| Élément | Proposition |
|---|---|
| Instance | **comité des projets d'IA industrielle**, mensuel ; présidé par vous (direction de la transformation industrielle et numérique), avec le directeur industriel comme vice-président, pour engager la ligne des usines ; bilan trimestriel au comité exécutif, qui fixe les priorités et tranche les désaccords |
| Membres | directeur industriel ; directrice de la qualité ; responsable de la DSI groupe, avec la personne chargée de la sécurité des systèmes d'information ; directeur des achats ; un directeur d'usine par roulement, et le directeur de l'usine porteuse de chaque projet |
| Parties prenantes associées | pour chaque projet : un sponsor (directeur d'usine), un référent de la DSI groupe, un ingénieur qualité ; les contrôleurs et opérateurs qui utiliseront l'outil (formation, retour d'usage) ; les **clients**, informés et consultés par la direction de la qualité avant tout changement de méthode de contrôle ; le fournisseur de la solution (contrat, hébergement connu) |
| Processus | toute idée d'IA est déclarée au comité (inventaire, y compris le pilote existant) ; décision en un mois au plus, en réponse au « six mois » ; trois étapes : pilote encadré, déploiement, revue après six mois ; contrat validé par les achats et la DSI groupe ; décision finale humaine au contrôle ; formation des utilisateurs (maîtrise de l'IA attendue depuis le 2 février 2025, annexe 1.6) ; ISO/IEC 42001:2023 peut servir de cadre volontaire |
| Sort du pilote de Saint-Orbès | il n'est pas arrêté mais régularisé : déclaré au comité, présenté à AVERNYS et à TORSAVEN Moteurs par la direction de la qualité, contrat et hébergement connus ; son extension à Brassignac et au Portugal devient un **projet du groupe**, et non trois abonnements |

**Trois critères de décision** (0,5 pt) :
1. **Contribution à « Cadences 2030 », mesurée** : gain attendu sur un objectif (rebut, cadences), vérifié pendant le pilote (Saint-Orbès : de 10 à 4 défauts par trimestre) ;
2. **Maîtrise et intégration** : accord des clients sur la méthode, données des clients hébergées en un lieu connu et sous contrat, explicabilité des résultats pour les ingénieurs qualité, intégration au MES groupe et réutilisation possible dans les quatre usines ;
3. **Durabilité** : proportion entre le gain et l'empreinte (8 000 images par jour envoyées vers un hébergement distant : par exemple, conserver et transmettre seulement les images utiles) ; contribution à l'objectif d'énergie ; dimension sociale : le contrôleur garde la décision et il est formé.

**Deux indicateurs de suivi** (0,5 pt) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des projets d'IA en production décidés par le comité avant leur mise en service | projets d'IA en production mis en service après décision du comité / projets d'IA en production recensés × 100 | registre des projets d'IA tenu par la DSI groupe, rapproché des abonnements payés par les usines (achats) | trimestrielle | 100 % dès la fin de 2028 | gouvernance |
| Délai moyen de décision sur une demande de projet d'IA | somme des délais entre le dépôt d'une demande et la décision du comité / nombre de demandes décidées | registre des projets d'IA | mensuelle | 30 jours au plus | processus |

Le premier mesure la fin de l'informatique fantôme ; le second répond au reproche de lenteur adressé à la DSI groupe : ensemble, ils mesurent les deux attentes du directeur général.

**Réponses tolérées**
- Processus de décision (déclaration, délai, étapes) et sort du pilote de Saint-Orbès : valorisés dans la limite de l'item b-1, sans être exigés.
- Instance confiée au comité exécutif lui-même ou à un comité présidé par le directeur général, si le rythme de décision et l'association des usines et de la qualité sont prévus.
- Rattachement du sujet à un comité d'architecture ou de portefeuille existant, s'il est justifié et s'il associe la qualité et les usines.
- Autres critères pertinents : risque pour la relation avec les clients, réversibilité du choix du fournisseur, capacité de la DSI groupe à soutenir la solution.
- Indicateurs admis s'ils sont complets et reliés aux enjeux : taux de défauts d'aspect non détectés sur les références contrôlées par IA (axe client) ; part des utilisateurs formés à l'IA (axe apprentissage) ; volume d'images transmises par pièce contrôlée (axe environnement).
- Mention de l'AI Act (approche par les risques, maîtrise de l'IA par le personnel) et de l'ISO/IEC 42001:2023 en principe, sans classement du système.

**Erreurs fréquentes**
- *Conflit personnalisé* (« le directeur d'usine a désobéi », « la DSI est incompétente ») ou *définitions sans les faits de l'annexe* (`JUR-T01` contextualiser) — l'enjeu est l'absence d'instance et de règles.
- *Gouvernance de l'IA purement technique* (filtrage, outils) ou *interdiction pure et simple* (ET-19 ; `JUR-T03`) — la gouvernance est d'abord organisationnelle et doit conserver l'initiative des usines.
- *Classement du pilote au regard de l'AI Act ou analyse détaillée des risques de sécurité de la solution* (`JUR-T07` répondre à la seule question posée) — non demandés.
- *Informatique fantôme confondue avec l'usage d'équipements personnels* (ET-16).
- *Indicateurs génériques ou incomplets* (ET-18 ; `JUR-A02` justifier chaque indicateur).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gouvernance du SI ; comitologie | évaluer, orienter, surveiller ; instances | F02 § 2 et § 6 | notion de cours |
| Relations entre la DSI, la direction générale et les métiers ; informatique fantôme | DSI fournisseur ou partenaire ; solutions souscrites hors DSI | F01 § 4 ; F04 § 6 | notion de cours |
| Gouvernance de l'IA | rôles, inventaire, validation, contrôle humain, indicateurs, formation | F13 § 4 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act), modifié par le règlement (UE) 2026/1744 | approche par les risques ; maîtrise de l'IA depuis le 2 février 2025 ; application générale depuis le 2 août 2026 ; haut risque reporté | `ai_act`, `omnibus_numerique_ia` / F13 § 5 | en vigueur, application échelonnée [V] |
| ISO/IEC 42001:2023 | système de management de l'IA, cadre volontaire | `iso_42001_2023` / F13 § 4 | en vigueur [S] |

---

### 1.3 – La cartographie du système d'information des usines et son urbanisation (3 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.b` « Cartographie applicative et fonctionnelle des SI » ; `1.3.c` « Urbanisation des SI, interopérabilité et cohérence inter-organisationnelle ». Limites : « Ne pas réduire l'urbanisation à une vision strictement technique : elle s'inscrit dans une stratégie globale. » « En UE 8 du DCG : interopérabilité fonctionnelle et en UE 5 du DSCG : urbanisation stratégique et architecturale. »

**Annexes mobilisées** : annexes 1.4 (applications, flux et remarques), 1.1 (système d'information, usines), 1.2 (exigences des clients) et 1.6 (cartographies, urbanisation, interopérabilité).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cartographies fonctionnelle et applicative distinguées ; domaines regroupés en grands ensembles, supports par usine (application, tableur ou papier) et ruptures de flux | 0,5 |
| a-2 | Trois faiblesses tirées de la cartographie, chacune avec son effet sur un objectif de « Cadences 2030 » ou sur les exigences des clients (0,5 par faiblesse bien reliée, dans la limite de 1) | 1 |
| b-1 | Urbanisation définie (démarche stratégique, blocs faiblement couplés) ; interopérabilité technique, sémantique et organisationnelle | 0,5 |
| b-2 | Quatre principes d'urbanisation cible appliqués au cas, dont les référentiels communs, la zone d'échange et la liaison avec les portails des clients (0,5 par paire de principes justifiés) | 1 |

**Réponse attendue**

*1.3 a) – La cartographie applicative et fonctionnelle et ses faiblesses*

La **cartographie fonctionnelle** décrit les fonctions du système d'information et les informations qu'elles traitent, indépendamment des logiciels ; la **cartographie applicative** décrit les applications qui les portent et les flux qui les relient (annexe 1.6 ; F03 § 2). Le tableau croise les deux : les domaines fonctionnels, regroupés par grands ensembles, en lignes ; les usines en colonnes ; l'application, le tableur ou le papier dans chaque case (0,5 pt). Le tableau ci-dessous est détaillé à titre de référence ; une version par ensemble (quatre lignes) suffit pour l'item a-1 si les supports et les ruptures y figurent.

| Ensemble | Domaine fonctionnel | Valcor | Saint-Orbès | Brassignac | Portugal | Flux et ruptures |
|---|---|---|---|---|---|---|
| Relations avec les clients | commandes et prévisions | PGI commun | PGI commun | PGI de Brassignac | PGI portugais | ressaisie depuis les portails (6 personnes à temps plein en tout) ; un code de référence par PGI |
| | expéditions et certificats | PGI commun + MES | PGI commun + traitement de texte | PGI de Brassignac + tableur | PGI portugais + tableur | certificats ressaisis sur les portails, 2 à 5 jours après l'expédition |
| Production | planification | tableur (alimenté par le MES) | tableur | tableur | tableur | aucune vue de la charge du groupe |
| | fabrication et suivi des ordres | MES | papier | papier | papier et tableur | fichier de nuit PGI → MES à Valcor ; ailleurs, avancement ressaisi en fin de poste |
| | programmes de commande numérique | serveur de fichiers | serveur de fichiers | serveur de fichiers | serveur de fichiers | isolés du MES et des ordres |
| | contrôle qualité et non-conformités | mesure tridimensionnelle + MES | mesure + tableurs + pilote d'IA | mesure + tableurs | mesure + tableurs | mesures recopiées ; quatre descriptions d'une non-conformité |
| | maintenance des machines | GMAO | tableur | papier | module du PGI portugais | historiques non comparables |
| Gestion | achats de matière | PGI commun | PGI commun | PGI de Brassignac | PGI portugais | trois fichiers de fournisseurs et trois codifications des nuances |
| | comptabilité et consolidation | PGI commun + consolidation au siège | PGI commun | PGI de Brassignac | PGI portugais | balances envoyées par fichier et ressaisies |
| | paie | paie du siège | paie du siège | paie du siège | prestataire local | — |
| Échanges entre usines | flux Portugal → Valcor | — | — | — | — | ordres et lots par courriel et tableur |

Légende : application de gestion (PGI), application de production (MES, GMAO), tableur ou traitement de texte, papier ; une flèche ou une mention « ressaisie » marque chaque rupture.

**Trois faiblesses** (0,5 pt chacune, dans la limite de 1 pt) :

| Faiblesse | Effet sur « Cadences 2030 » et sur les clients |
|---|---|
| **1. Hétérogénéité et redondance** : trois PGI pour les mêmes fonctions, une même référence codée différemment dans chaque PGI, trois fichiers de fournisseurs et trois codifications des nuances | aucune vue du groupe des commandes, de la charge ni des achats : impossible de répartir la hausse de 30 % entre les usines (objectif 1) ou de répondre sous 48 heures à TORSAVEN Moteurs ; achats de matière (40 % du chiffre d'affaires) non consolidés |
| **2. Ruptures et ressaisies** : portails ↔ PGI à la main, fichier de nuit vers le MES, avancement ressaisi en fin de poste, mesures recopiées, balances ressaisies, échanges entre usines par courriel | délais (certificats déposés en 2 à 5 jours contre 24 heures exigées par AVERNYS), erreurs de saisie, aucune information en temps réel : la visibilité qu'offre FORVANDE Précision est hors de portée |
| **3. Absence d'outil de fabrication et de qualité hors de Valcor** : papier et tableurs pour les ordres, la qualité et la maintenance ; non-conformités décrites de quatre façons ; programmes isolés | pas de traçabilité complète de chaque pièce ni d'analyse des rebuts du groupe (objectif 2) ; pas d'énergie par ordre de fabrication (objectif 4) ; aucune donnée pour un jumeau numérique ou pour l'IA ; terrain favorable aux outils isolés comme le pilote de Saint-Orbès |

*1.3 b) – Les principes d'une urbanisation cible*

**Urbaniser** le système d'information consiste à le découper, comme une ville, en zones, quartiers et îlots faiblement couplés, reliés par des échanges maîtrisés, pour qu'il évolue avec la stratégie sans tout reconstruire ; c'est une démarche stratégique, pas un inventaire technique (F03 § 1). L'**interopérabilité** est la capacité des applications et des organisations à échanger et à utiliser des informations : elle est technique (échanges automatisés), sémantique (mêmes codes et mêmes définitions) et organisationnelle (responsabilités et processus partagés) (annexe 1.6 ; ET-36). Chez SOLMÉRAC Industries, l'enjeu est double : entre les quatre usines et avec les portails des donneurs d'ordre (0,5 pt).

Quatre principes (0,5 pt par paire de principes justifiés) :

| Principe | Application à SOLMÉRAC Industries |
|---|---|
| **1. Une cible découpée de la même façon pour les quatre usines, une fonction à un seul endroit** | zones communes : relations avec les clients et les fournisseurs, production (planification, fabrication, qualité, maintenance), gestion (achats, comptabilité, paie), pilotage, référentiels, échanges ; le MES groupe porte la fabrication, le suivi des ordres et la qualité dans les quatre usines (fin du papier et des tableurs) ; les trois PGI restent provisoirement dans la zone de gestion, leur convergence étant une décision ultérieure, à arbitrer selon la valeur et le coût |
| **2. Des référentiels uniques du groupe, chacun avec un propriétaire** | référentiel des références (code du groupe et correspondance avec les codes de chaque PGI et de chaque client), des clients, des fournisseurs et des nuances de matière, des machines ; propriétaire désigné (par exemple la direction des programmes pour les références, les achats pour les fournisseurs) : c'est l'interopérabilité sémantique, préalable à toute vue du groupe |
| **3. Une zone d'échange unique plutôt que des liaisons de point à point** | une plateforme d'intégration relie PGI, MES, planification, consolidation, et demain les capteurs et les outils d'IA ; plus de fichiers de nuit ni de ressaisies ; chaque îlot peut être remplacé (un PGI, le MES de Valcor) sans toucher aux autres ; toute nouvelle application, y compris un outil d'IA, se branche sur cette zone |
| **4. Des échanges avec les portails des clients passant par la zone d'échange, avec des responsabilités définies** | dépôt automatique des certificats et des cotes depuis le MES ou le PGI dans les 24 heures, réception des prévisions chaque semaine, puis accès des clients à l'avancement de leurs commandes ; les formats imposés par chaque client sont traduits dans la zone d'échange, pas dans chaque usine ; chaque flux a un propriétaire et un contrôle avant envoi (interopérabilité organisationnelle) |

Trajectoire : les échanges avec les portails sont prioritaires (TORSAVEN Moteurs en janvier 2028, AVERNYS en juillet 2028), d'abord depuis les PGI et le MES de Valcor ; les référentiels communs sont posés pendant le cadrage de FRAISURE ; un comité d'architecture vérifie que chaque projet respecte la cible.

**Réponses tolérées**
- Cartographie sous forme de schéma en blocs (zones et applications reliées par des flèches légendées) plutôt que de tableau, si les quatre usines, les domaines et les ruptures y figurent.
- Faiblesse portant sur la planification en tableurs ou sur l'isolement des programmes de commande numérique, si elle est reliée à un objectif du plan (sans analyse du cycle de vie des programmes).
- Principe de convergence vers un PGI unique à terme, s'il est présenté comme une étape ultérieure, arbitrée, et non comme la condition de l'interopérabilité.
- Mention des échanges structurés interentreprises ou des interfaces de programmation en principe, sans détail technique.

**Erreurs fréquentes**
- *Urbanisation réduite à une liste de serveurs ou de logiciels* (ET-20) ou *à l'achat d'un PGI unique* (`JUR-G02`) — c'est une démarche stratégique de structuration.
- *Interopérabilité seulement technique* (ET-36) — sans codes communs ni responsabilités, une liaison automatique transmet des erreurs plus vite.
- *Tableau illisible, sans légende ni ruptures* (`JUR-T10`) ; *pourquoi urbaniser oublié avant le comment* (`JUR-G07`).
- *Description des modules des progiciels ou détail technique des échanges* (`JUR-T07`) — hors attente.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cartographies fonctionnelle et applicative | couches, flux, ruptures | F03 § 2 | notion de cours |
| Urbanisation : zones, quartiers, îlots ; règles d'urbanisme | référentiel unique, zone d'échange, îlots remplaçables | F03 § 1 | notion de cours |
| Interopérabilité et intégration | technique, sémantique, organisationnelle ; plateforme d'intégration en principe | F03 § 3 ; ET-36 | notion de cours |

---

### 1.4 – Le contrat avec TREVANIS Numérique (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.b` « Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle ». Limite : « L'analyse juridique approfondie relève du droit des contrats informatiques et est exclue du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (calendrier, validation par les clients, besoins, trois options, note du directeur industriel), 1.1 (équipes, DSI groupe) et 1.6 (contrats de prestation).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Types de contrats présentés : forfait, régie, centre de services par unités d'œuvre (et lien avec l'infogérance) ; qui dirige, qui porte le risque, sur quoi porte l'engagement | 0,5 |
| 2 | Appréciation des options 1 et 2 au regard des besoins flous, de la validation par les clients, des deux personnes de la DSI groupe et du support en équipes et le week-end | 0,5 |
| 3 | Recommandation de l'option 3, avec ses conditions : forfait du pilote sur un périmètre précisé au cadrage, unités d'œuvre fixées après le pilote, support aux horaires des équipes, transfert de compétences et réversibilité | 0,5 |
| 4 | Intégration à la gouvernance contractuelle du groupe : responsable du contrat, comités à trois niveaux, décision de chaque déploiement aux jalons du projet, niveaux de service mesurés par le groupe, règle d'achat des prestations numériques | 0,5 |

**Réponse attendue**

**Les types de contrats** (0,5 pt ; annexe 1.6, F04 § 1) :
- le **forfait** (option 1) engage l'ESN sur un livrable défini, à prix et délai fixés : elle porte le risque de dépassement, à condition que le besoin soit stable et décrit dans un cahier des charges complet ; toute demande nouvelle passe par un avenant ;
- la **régie** (option 2) met des compétences à disposition, facturées au temps passé, sous la direction du client, qui porte le risque du résultat et doit savoir piloter ;
- le **centre de services** (option 3, après le pilote) facture des prestations récurrentes par unités d'œuvre à prix unitaire (déploiement d'une usine, lot d'évolutions, demande de support), avec des niveaux de service ; il se rapproche d'une infogérance partielle du MES (support et évolutions confiés durablement à l'ESN).

**L'appréciation des options 1 et 2** (0,5 pt) :

| Option | Au regard du projet FRAISURE | Au regard du support des usines |
|---|---|---|
| 1. Forfait global | inadaptée : les besoins sont « encore flous » dans trois usines sur quatre, qui travaillent sur papier « chacune à sa façon » ; un cahier des charges complet avant mars 2028 est irréaliste ; chaque précision, et chaque remarque d'un client lors de la validation des dossiers électroniques, deviendrait un avenant ; le forfait protège le prix en apparence, mais l'effet tunnel déplace le risque sur les délais et la qualité | support non compris : un second contrat serait nécessaire, avec un risque de rupture à chaque mise en service |
| 2. Régie | adaptée à l'incertitude, mais SOLMÉRAC Industries devrait diriger six consultants dans quatre usines avec deux personnes qui connaissent un MES : il porterait tout le risque sans pouvoir piloter ; coût ouvert sur plus de deux ans | jours ouvrés de 8 h à 18 h : incompatible avec des usines en deux ou trois équipes, de 5 h à 21 h ou en continu, et avec le week-end de Valcor (« un chef d'équipe bloqué la nuit ne peut pas attendre le lendemain 8 h ») |

**La recommandation** (0,5 pt) : l'**option 3**, qui suit la logique du déploiement usine par usine. Le forfait porte sur un périmètre réduit, le cadrage et le pilote de Saint-Orbès, que le cadrage permet de spécifier ; le pilote révèle les besoins réels des usines sur papier ; le centre de services déploie ensuite chaque usine comme une unité d'œuvre et assure le support de toutes les usines dans un même contrat. Conditions à obtenir :
- des **niveaux de service** du support calés sur les horaires des équipes, avec une astreinte la nuit et le week-end à Valcor, et des délais de prise en charge et de rétablissement plus courts quand un atelier est arrêté ;
- des **unités d'œuvre** et leur contenu précisés à la fin du pilote, pour un prix unitaire ferme sur trois ans qui repose sur une base connue ;
- le **transfert de compétences** vers la DSI groupe (les deux personnes de Valcor, renforcées, participent à chaque déploiement) et une **réversibilité** prévue dès la signature (documentation du paramétrage, restitution des données dans un format exploitable), pour ne pas dépendre d'une seule ESN après 2030.

**L'intégration à la gouvernance contractuelle du groupe** (0,5 pt ; F04 § 5) :
- un **responsable du contrat** à la DSI groupe, qui garde la compétence de contrôler, avec la direction des achats pour les engagements contractuels ;
- trois niveaux de **comités** : stratégique, annuel (vous-même, le directeur industriel, la direction de TREVANIS Numérique : orientations, évolution du contrat) ; de pilotage, mensuel (avancement, unités d'œuvre consommées, niveaux de service, risques) ; opérationnel, hebdomadaire par usine pendant chaque déploiement ;
- le lancement de chaque déploiement est une **décision du comité de pilotage du projet**, prise à un jalon (question 1.5), et non une commande automatique ;
- les **niveaux de service** sont mesurés par les outils du groupe, pas seulement par les rapports de l'ESN ;
- le contrat entre dans la règle commune proposée en 1.2 : aucune prestation numérique n'est souscrite par une usine sans la DSI groupe et les achats.

**Réponses tolérées**
- Régie encadrée pendant le cadrage, puis forfait par usine, si le candidat prévoit un pilotage interne renforcé et un support adapté aux équipes.
- Infogérance du support du MES nommée comme telle, si les niveaux de service et la réversibilité sont traités.
- Mention de clauses à prévoir (niveaux de service, pénalités, réversibilité, audit) en principe, sans rédaction juridique.

**Erreurs fréquentes**
- *Régie et forfait inversés, ou « la régie transfère le risque à l'ESN »* (ET-31 ; F04 § 7) — en régie, le client dirige et porte le risque du résultat.
- *Choix du forfait pour sa seule sécurité de prix, sans voir les besoins flous ni la validation par les clients* (`JUR-T03`).
- *Support oublié, ou aux horaires de bureau* (`JUR-T08` exploiter la note du directeur industriel).
- *Analyse juridique du contrat ou procédure de choix d'un prestataire* (`JUR-T07`) — exclues.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des contrats de prestation | régie, forfait, centre de services, infogérance ; critères de choix | F04 § 1 ; ET-31 | notion de cours |
| Niveaux de service, réversibilité, gouvernance de la relation | comités à trois niveaux, responsable du contrat, mesure par le client | F04 § 3, § 4 et § 5 | notion de cours |

---

### 1.5 – La méthode et les jalons du projet FRAISURE (2 points)

**Référence au programme**
- §1.5 – Planifier, organiser et conduire des projets de systèmes d'information : `1.5.b` « Méthodologies de gestion de projet (cycle en V, agile, hybride) » ; `1.5.a` « Piloter un projet de système d'information, depuis la rédaction du cahier des charges jusqu'à l'analyse des risques et du plan qualité, dans une logique de performance durable ». Limite : « L'aspect budgétaire détaillé ne relève pas du programme de l'UE. »

**Annexes mobilisées** : annexes 1.5 (calendrier, dossiers électroniques validés par les clients, besoins, positions de l'ESN et de la qualité, énergie par ordre de fabrication, suppression du papier), 1.1 (usines, postes partagés en atelier) et 1.6 (méthodes de projet).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cycle en V, agile (Scrum) et hybride définis et confrontés au cas : besoins flous, dossiers validés et figés par les clients, déploiement usine par usine | 0,5 |
| a-2 | Méthode hybride recommandée et organisée : socle et validation en V, ajustements en itérations courtes pendant le pilote avant le gel du dossier, vagues par usine ; réponse aux positions de l'ESN et de la qualité | 0,5 |
| b-1 | Jalons du cahier des charges et de l'analyse des risques et du plan qualité, avec livrable et condition de passage | 0,5 |
| b-2 | Jalon de fin du pilote (décision de généraliser) et jalon de performance durable (énergie par ordre de fabrication, papier supprimé), avec livrable et condition de passage | 0,5 |

**Réponse attendue**

*1.5 a) – La méthode du projet*

| Méthode | Principe | Au regard du projet FRAISURE |
|---|---|---|
| **Cycle en V** | expression du besoin, spécifications, conception, réalisation, puis tests et recette en miroir de chaque niveau (F05 § 2.1) | répond à l'exigence des clients, qui valident un dossier figé et dont chaque modification doit être de nouveau soumise, et à la traçabilité de la recette ; mais il suppose des besoins stables, alors qu'ils sont « encore flous » dans trois usines : effet tunnel et écarts découverts à la mise en service |
| **Agile (Scrum)** | itérations courtes d'un mois au plus, carnet de produit priorisé, un responsable du produit, un garant de la méthode et des développeurs ; démonstrations régulières (*The Scrum Guide*, novembre 2020 ; F05 § 2.2) | associe les ateliers et fait émerger les besoins des usines sur papier ; mais un dossier qui « change toutes les trois semaines » ne peut pas être validé par AVERNYS (trois mois) ni par TORSAVEN Moteurs (série de pièces) ; « tout en agile » sur quatre usines et deux ans risque la dérive sans socle commun |
| **Hybride** | socle et validations en V, parties évolutives en itérations (F05 § 2.3) | concilie la stabilité exigée par les clients et l'exploration des besoins |

(0,5 pt pour la comparaison.)

**Recommandation : une méthode hybride** (0,5 pt), qui répond à la fois à TREVANIS Numérique et à la directrice de la qualité :
- **cadrage et socle commun en V** : cahier des charges du socle commun aux quatre usines (référentiels, interfaces avec les PGI et les portails, modèle de dossier de fabrication électronique, enregistrement de l'énergie), validé formellement ;
- **pendant le pilote de Saint-Orbès, itérations courtes** avec les opérateurs et les chefs d'équipe pour ajuster les écrans et les enchaînements de l'atelier, avec un responsable du produit issu de la direction industrielle ; puis **gel du dossier** avant sa soumission aux clients ;
- **chaque usine est une vague** conduite en V : paramétrage des variantes, recette, validation des dossiers par les clients, mise en service progressive ; les demandes nouvelles alimentent un carnet traité entre deux vagues, sans modifier un dossier validé hors de la procédure des clients.
La maîtrise d'ouvrage est la direction industrielle avec la qualité ; la maîtrise d'œuvre, la DSI groupe avec TREVANIS Numérique.

*1.5 b) – Quatre jalons de pilotage*

| Jalon | Livrable attendu | Condition de passage |
|---|---|---|
| **J1 – Cahier des charges validé** (fin du cadrage, mars 2028) | cahier des charges fonctionnel et technique : socle commun et variantes des usines, exigences mesurables priorisées, dont l'enregistrement de l'énergie par ordre de fabrication, les échanges avec les portails et les horaires du support | besoins des trois usines sur papier décrits avec elles ; validation par le directeur industriel, la directrice de la qualité et la DSI groupe |
| **J2 – Analyse des risques et plan qualité validés** (avant le paramétrage du pilote) | registre des risques (besoins flous, durée de validation par les clients, dépendance à l'ESN, support de nuit, résistance des ateliers ; risques de maintenance, d'évolutivité et de sécurité) avec leurs mesures ; plan qualité : rôles, plan de tests, critères d'acceptation, procédure de validation des dossiers par chaque client | chaque risque majeur a une mesure et un responsable ; calendrier de validation convenu avec AVERNYS et TORSAVEN Moteurs ; plan qualité accepté par la qualité et par l'ESN |
| **J3 – Fin du pilote de Saint-Orbès** (décision de généraliser, après quelques mois d'exploitation) | procès-verbal de recette ; dossiers électroniques validés par les clients ; bilan du support la nuit ; unités d'œuvre du centre de services précisées | recette prononcée sans réserve bloquante ; dossiers validés ; décision du comité de pilotage de lancer Brassignac |
| **J4 – Revue de performance durable** (à la fin du pilote, puis avant chaque nouvelle usine) | bilan : énergie enregistrée pour chaque ordre de fabrication, dossiers papier supprimés, utilisateurs formés et usage réel de l'outil | l'énergie par pièce est mesurable dans l'usine (base de l'objectif de − 25 %) ; le papier est effectivement supprimé ; à défaut, le déploiement suivant attend les corrections |

(0,5 pt pour J1 et J2 ; 0,5 pt pour J3 et J4.) La performance durable n'est pas un ajout en fin de projet : elle entre dans le cahier des charges (J1) et conditionne la généralisation (J4).

**Réponses tolérées**
- Cycle en V recommandé avec un pilote servant de prototype, ou agile encadré par des jalons de validation figés, si la validation par les clients et le déploiement par usine sont traités.
- Autres jalons pertinents : validation de la reprise des données, bascule de Valcor et arrêt de l'ancien MES, revue des niveaux de service après chaque mise en service.
- Réutilisation des postes d'atelier existants plutôt que leur remplacement, valorisée dans le jalon durable sans être exigée.
- Jalon durable fondé sur la sobriété des données ou sur l'appropriation par les équipes (dimension sociale), s'il porte un livrable et une condition de passage.

**Erreurs fréquentes**
- *Récitation des phases des méthodes sans le cas* (`JUR-T01`) ; *deux méthodes non comparées dans le contexte* (`JUR-P02`).
- *Agile présenté comme l'absence de cahier des charges ou de validation* (ET-32).
- *Jalons réduits à des dates, sans livrable ni condition de passage*, ou *planning détaillé, diagramme de Gantt ou chiffrage* (`JUR-T07`) — non demandés.
- *Performance durable réduite à l'économie d'énergie du centre de données* (ET-12) — elle porte ici sur l'énergie des ateliers, le papier, les équipements et les personnes.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle en V, agile, hybride ; critères de choix | phases, tests en miroir, itérations, socle en V et modules en itérations | F05 § 2 | notion de cours |
| *The Scrum Guide*, novembre 2020 | responsabilités, itérations d'un mois au plus, carnet de produit | `scrum_guide_2020` / F05 § 2.2 | en vigueur [V] |
| Cahier des charges, risques, plan qualité, recette, mise en production | jalons de pilotage | F05 § 3, § 5 et § 6 | notion de cours |
