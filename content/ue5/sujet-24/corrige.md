# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 24

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner le système d'information sur « Cadences 2030 » et préparer le déploiement du MES groupe | 14 | 1.1 à 1.5 | `exercices/ex70_cadences_ia_cartographie_mes` |
| 2 – Organiser et exploiter les données de fabrication, de qualité et des clients | 13 | 2.1 à 2.5 | `exercices/ex71_tracabilite_rebuts_programmes_certificats` |
| 3 – Piloter, auditer, sécuriser et rendre plus sobre le système d'information du groupe | 13 | 3.1 à 3.5 | `exercices/ex72_couts_usines_licences_ateliers_salles` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION SUR « CADENCES 2030 » ET PRÉPARER LE DÉPLOIEMENT DU MES GROUPE (14 points)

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

---

## DOSSIER 2 – ORGANISER ET EXPLOITER LES DONNÉES DE FABRICATION, DE QUALITÉ ET DES CLIENTS (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 La traçabilité des pièces | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) | 2,5 |
| 2.2 La qualité des données techniques | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 1,5 |
| 2.3 L'analyse des rebuts de 2026 | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés | 4 |
| 2.4 Programmes, données des clients et hébergement | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques ; `2.3.d` Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique ; `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques | 3 |
| 2.5 Le registre des certificats d'AVERNYS | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 2 |
| **Dossier 2 – Organiser et exploiter les données de fabrication, de qualité et des clients** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, dimensions de la qualité et rôles de la gouvernance, analyses descriptive et exploratoire, outils décisionnels en libre-service, choix d'une représentation, valeur d'usage et valeur d'échange des données, souveraineté numérique et SecNumCloud, registre distribué à permission, vocabulaire de l'ISO 22739, champ de MiCA) environ 2,75 points (les items 2.1-1 et 2.1-4, et la moitié des items 2.2-1, 2.3 a, 2.3 c-1, 2.4 a-1, 2.4 b-1, 2.5 b-1 et 2.5 b-2, qui mêlent définition et application) ; analyse des annexes et recommandations environ 10,25 points, soit près de 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 2.1 – La traçabilité des pièces (2,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (huit entités, six associations hiérarchiques, une association plusieurs à plusieurs porteuse d'un attribut, des cardinalités minimales nulles à lire dans le texte), puis usage du modèle pour répondre à une demande de traçabilité. Aucune requête ; modèle physique seulement nommé ; ni fournisseur, ni usine, ni client, ni gamme théorique dans le modèle.

**Annexes mobilisées** : annexe 2.1 (lot de titane suspect, neuf jours de recherche, demande d'AVERNYS, sources actuelles ; règles de gestion RG1 à RG8) ; annexe 1.1 (quatre usines, MES à Valcor seulement, trois progiciels de gestion, projet FRAISURE) ; annexe 2.3 D (lot enregistré sur la fiche de rebut à Valcor seulement).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Huit entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG8, sans attribut répété ; indice de plan en vigueur dans la référence et indice appliqué dans l'ordre, usine en attribut de l'ordre, fournisseur en attribut du lot, version du programme dans l'opération | 0,5 |
| 2 | Six associations hiérarchiques (porter sur, appartenir, subir, réaliser sur la machine, contrôler, ouvrir), avec leurs cardinalités lues dans les deux sens, dont les cardinalités minimales nulles | 0,5 |
| 3 | Association plusieurs à plusieurs consommer, porteuse de la quantité consommée, avec ses cardinalités | 0,5 |
| 4 | Règles de passage énoncées ; modèle logique de neuf tables : clés primaires, clés étrangères (#), table Consommation à clé composée | 0,5 |
| b | Chemin de la demande d'AVERNYS dans le modèle (lot, consommation, ordre, pièces expédiées) et chemin inverse ; une limite (pièces d'un ordre qui a consommé plusieurs lots) ; une condition (saisie à la source dans les quatre usines, numérotation commune des lots, base unique) | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour l'association plusieurs à plusieurs) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Référence** (<u>code_reference</u>, designation, famille, indice_plan_vigueur) (RG1) ;
- **Ordre de fabrication** (<u>num_of</u>, date_lancement, quantite_a_fabriquer, usine, indice_plan_applique) (RG2) ;
- **Pièce** (<u>num_serie</u>, date_fin_fabrication, date_expedition) (RG3) ;
- **Lot de matière** (<u>num_lot</u>, num_coulee, nuance, fournisseur, ref_certificat_matiere) (RG4) ;
- **Machine** (<u>num_machine</u>, designation_machine, nb_axes) (RG5) ;
- **Opération** (<u>num_operation</u>, libelle_operation, date_heure_operation, version_programme) (RG6) ;
- **Contrôle** (<u>num_controle</u>, caracteristique, valeur_mesuree, resultat, date_controle) (RG7) ;
- **Non-conformité** (<u>num_nc</u>, date_ouverture, cause, decision) (RG8).

Quatre choix font la qualité du modèle :
- l'**indice de plan** apparaît deux fois, sous deux noms et avec deux sens : l'indice en vigueur appartient à la référence, l'indice appliqué au lancement appartient à l'ordre ; c'est ce second attribut qui dira, pour une pièce livrée, selon quel plan elle a été faite ;
- la **version du programme** appartient à l'opération, et non à la machine ni à la référence : elle permet de retrouver les pièces usinées avec un programme périmé (annexe 2.2) ;
- l'**usine** et le **fournisseur** restent des attributs, de l'ordre et du lot, puisque l'annexe exclut de les modéliser ;
- la **quantité consommée** n'appartient ni à l'ordre ni au lot : elle dépend du couple ordre-lot, c'est un attribut d'association.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| porter_sur | Ordre **1,1** — Référence **0,n** | un ordre porte sur une seule référence ; une nouvelle référence peut n'avoir encore aucun ordre (RG2) |
| appartenir | Pièce **1,1** — Ordre **0,n** | une pièce appartient à un seul ordre ; un ordre qui vient d'être lancé peut n'avoir encore aucune pièce (RG3) |
| consommer (quantite_consommee) | Ordre **1,n** — Lot **0,n** | un ordre consomme au moins un lot ; un lot peut servir à plusieurs ordres, ou à aucun s'il est en stock ; la quantité dépend du couple ordre-lot (RG4) |
| subir | Opération **1,1** — Pièce **1,n** | une opération est réalisée sur une seule pièce ; toute pièce a subi au moins une opération (RG6) |
| realiser_sur | Opération **1,1** — Machine **0,n** | une opération est réalisée sur une seule machine ; une machine nouvellement installée peut n'en avoir réalisé aucune (RG6) |
| controler | Contrôle **1,1** — Pièce **0,n** | un contrôle porte sur une seule pièce ; une pièce en cours peut n'avoir encore subi aucun contrôle (RG7) |
| ouvrir_sur | Non-conformité **1,1** — Pièce **0,n** | une non-conformité est ouverte sur une seule pièce ; la plupart des pièces n'en ont aucune (RG8) |

**Le modèle logique** (0,5 pt pour les règles et les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 (porter_sur, appartenir, subir, realiser_sur, controler, ouvrir_sur), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, la cardinalité étant 1,1 ;
3. une association dont toutes les pattes ont une cardinalité maximale n (consommer) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère ; son attribut devient une colonne de cette table.

- Reference (<u>code_reference</u>, designation, famille, indice_plan_vigueur)
- OrdreFabrication (<u>num_of</u>, date_lancement, quantite_a_fabriquer, usine, indice_plan_applique, #code_reference)
- Piece (<u>num_serie</u>, date_fin_fabrication, date_expedition, #num_of)
- LotMatiere (<u>num_lot</u>, num_coulee, nuance, fournisseur, ref_certificat_matiere)
- Consommation (<u>#num_of, #num_lot</u>, quantite_consommee)
- Machine (<u>num_machine</u>, designation_machine, nb_axes)
- Operation (<u>num_operation</u>, libelle_operation, date_heure_operation, version_programme, #num_serie, #num_machine)
- Controle (<u>num_controle</u>, caracteristique, valeur_mesuree, resultat, date_controle, #num_serie)
- NonConformite (<u>num_nc</u>, date_ouverture, cause, decision, #num_serie)

Les cardinalités minimales 1 (un ordre consomme au moins un lot, une pièce a subi au moins une opération) ne se traduisent pas par une clé : elles se contrôlent à la saisie. La date d'expédition reste vide tant que la pièce n'est pas livrée. Le modèle physique (types, index sur les clés étrangères, dont #num_lot dans Consommation pour accélérer la recherche) se déduirait du modèle logique ; il n'est pas demandé.

*2.1 b) – La réponse à la demande d'AVERNYS*

**Le chemin** (0,5 pt avec la limite et la condition) : à partir du lot suspect, la table Consommation donne les ordres de fabrication qui l'ont consommé ; la table Piece donne les pièces de ces ordres (#num_of) ; celles dont la date d'expédition est renseignée sont les pièces livrées. Le chemin inverse part du numéro de série d'une pièce livrée, remonte à son ordre, puis aux lots consommés par cet ordre, avec leur numéro de coulée, leur fournisseur et leur certificat matière. Le même modèle répond à d'autres questions de traçabilité : pièces usinées avec une version périmée d'un programme (Operation), pièces d'un lot qui ont déjà eu une non-conformité.

**La limite** : le lien entre pièce et lot passe par l'ordre. Si un ordre a consommé deux lots, toutes ses pièces sont suspectes, même celles qui ont été usinées dans le lot sain : la réponse est sûre, mais plus large que nécessaire, et AVERNYS devra peut-être immobiliser plus de pièces. Deux remèdes possibles : une règle d'atelier (un seul lot par ordre) ou une association directe entre la pièce et le lot, à ajouter si le coût d'un rappel trop large le justifie.

**Une condition** parmi :
- les données doivent être **saisies à la source dans les quatre usines**, au moment de la fabrication, et non recopiées des dossiers papier : aujourd'hui, seul le MES de Valcor enregistre le lot (annexes 2.1 A et 2.3 D) ; le MES groupe en sera la source au fil de son déploiement ;
- une **numérotation commune des lots** de matière et des références dans les quatre usines et les trois progiciels de gestion, sans quoi la recherche s'arrête aux frontières de chaque usine ;
- une **base unique**, ou au moins consolidée chaque jour, plutôt que quatre jeux de tableurs : c'est elle qui fait passer de neuf jours à moins d'une heure ;
- la **reprise des historiques** des pièces encore en service chez les clients, au moins pour les lots récents.

**Réponses tolérées**
- Usine traitée en entité (Usine, reliée à l'ordre, et éventuellement à la machine), si l'attribut usine n'est plus répété ; neuf entités et dix tables.
- Fournisseur traité en entité reliée au lot, avec une justification (suivi des producteurs de métal mis en cause).
- Association directe entre la pièce et le lot proposée dès le modèle conceptuel, si elle est justifiée par la limite décrite en b).
- Indice de plan appliqué porté par la pièce plutôt que par l'ordre, avec une justification.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou table d'association oubliée pour consommer.
- *Quantité consommée placée dans l'ordre ou dans le lot* — elle ne peut alors prendre qu'une valeur, alors qu'elle dépend du couple ordre-lot.
- *Lot relié à l'ordre par une association un à plusieurs* — un lot ne pourrait servir qu'à un seul ordre, ce qui contredit RG4.
- *Version du programme placée dans la machine ou dans la référence* — on ne saurait plus avec quel programme chaque pièce a été usinée.
- *Requête écrite, fournisseurs, clients ou gammes modélisés* (`JUR-T07`) — aucune requête n'est demandée et l'annexe exclut ces objets.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |

---

### 2.2 – La qualité des données techniques (1,5 point)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », dimensions de la qualité, propriétaire et intendant, version de référence d'une donnée de référence, cycle de vie appliqué à des données techniques. Limites : aucun paramétrage de progiciel ni d'outil de gestion des programmes ; l'échange des indices avec les portails des clients n'est traité que comme une règle de gouvernance, sans analyse de l'interopérabilité.

**Annexes mobilisées** : annexe 2.2 (indices de plan, 60 000 fichiers de programmes dont environ 15 000 utiles, versions multiples, aucun responsable, aucune suppression, deux non-conformités de 2027) ; annexe 2.6 (dimensions de la qualité, propriétaire et intendant, donnée de référence, cycle de vie) ; annexe 1.1 (4 500 références actives, programmes sur les serveurs de chaque usine).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Premier défaut qualifié (indices de plan incohérents entre trois sources : cohérence et actualité), et règle désignant un propriétaire et une source de référence | 0,5 |
| 2 | Deuxième défaut qualifié (versions multiples sans version validée : unicité et exactitude, conséquences en non-conformités), et règle fixant une version de référence unique, validée et liée à l'indice | 0,5 |
| 3 | Troisième défaut qualifié (aucune suppression ni archivage : actualité, obsolescence), et règle organisant le cycle de vie avec durées et sort final | 0,5 |

**Réponse attendue**

La qualité d'une donnée s'apprécie selon plusieurs dimensions : exactitude, complétude, unicité, cohérence entre sources, actualité (annexe 2.6 ; F07 § 8.3). Elle ne se règle pas par un outil, mais par une gouvernance : un **propriétaire** métier qui fixe définitions, règles et qualité attendue, des **intendants** qui la tiennent au quotidien, une **source de référence** qui fait foi, un **cycle de vie** (F07 § 8.1 et 8.4). Pour SOLMÉRAC Industries, les données techniques sont des données de référence : chaque pièce est usinée selon un indice de plan et avec un programme ; une erreur se transforme directement en rebut ou en réclamation.

**1. Des indices de plan incohérents** (0,5 pt) — dimensions de **cohérence** entre sources et d'**actualité** : 15 % des références de l'échantillon (30 sur 200) n'ont pas le même indice sur le portail du client, dans le progiciel et à l'atelier ; le report dépend de la vigilance du service commercial de chaque usine. Extrapolé aux 4 500 références actives, c'est de l'ordre de 700 références exposées à une fabrication selon un plan périmé.
Règle de gouvernance — **un propriétaire et une source de référence** : la direction de la qualité est propriétaire de l'indice de plan (ou la direction commerciale et des programmes, si le candidat le justifie) ; la source qui fait foi est l'indice publié par le client ; un intendant par usine le reporte dans un délai fixé (par exemple 48 heures), et aucun ordre de fabrication n'est lancé tant que l'indice du dossier d'atelier n'est pas celui de la référence. Un contrôle mensuel des écarts mesure la règle.

**2. Plusieurs versions d'un même programme, sans version validée** (0,5 pt) — dimensions d'**unicité** et d'**exactitude** : jusqu'à cinq versions d'un programme dans des dossiers différents (« final », « final_v2 », « OK_nuit »), sans lien avec l'indice de plan, et des programmes modifiés séparément au Portugal et à Valcor pour la même pièce. Conséquence avérée : deux non-conformités en 2027, 60 pièces rebutées et une réclamation de TORSAVEN Moteurs. C'est aussi une piste pour les rebuts déclarés en « erreur de programme » (annexe 2.3 B).
Règle de gouvernance — **une version de référence unique** : pour chaque référence et chaque opération, une seule version a le statut « validée », liée à un indice de plan, validée par un responsable désigné (le service des méthodes, propriétaire des programmes, Mme MARGUESTE), et seule mise à disposition des machines ; toute modification crée une nouvelle version, tracée (auteur, date, motif), qui remplace la précédente dans toutes les usines qui fabriquent la pièce ; l'ordre de fabrication indique la version à utiliser.

**3. Aucun programme supprimé ni archivé depuis vingt ans** (0,5 pt) — dimension d'**actualité** et obsolescence : environ 60 000 fichiers, dont environ 15 000 servent aux références actives, soit trois fichiers sur quatre sans usage courant ; ces fichiers périmés restent à portée de main de l'atelier et alimentent l'erreur décrite au point 2 ; ils encombrent les serveurs et compliqueront toute migration.
Règle de gouvernance — **un cycle de vie** : création, validation, mise en service, retrait du service et **archivage** dès qu'un nouvel indice ou une nouvelle version les remplace ou que la référence est arrêtée (hors de portée des machines, mais consultables pour la traçabilité des pièces livrées), puis **suppression** au terme d'une durée de conservation fixée par la direction de la qualité selon les exigences des clients ; un inventaire initial trie les 60 000 fichiers.

Un indicateur peut suivre ces règles (valorisé, non exigé) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des programmes des références actives dotés d'une version de référence validée et d'un propriétaire | programmes des références actives ayant une seule version au statut « validée », liée à l'indice en vigueur et à un propriétaire désigné / programmes des références actives × 100 | inventaire des programmes, indices de plan des références | mensuelle | 100 % fin 2028, avant le déploiement du MES groupe dans la dernière usine | processus |

**Réponses tolérées**
- Autres dimensions citées (complétude des métadonnées des programmes, traçabilité), si elles sont reliées aux constats.
- Défaut « absence de propriétaire » présenté comme le premier défaut, avec la règle du propriétaire, puis l'incohérence des indices traitée par la règle de la version de référence : l'ordre des trois règles importe peu si chacune répond à un constat de l'annexe.
- Dictionnaire des données techniques ou catalogue des programmes proposé en complément.

**Erreurs fréquentes**
- *Réponse par l'outil* (`ET-05`) — « il suffit d'un logiciel de gestion des programmes » : sans propriétaire ni règle de validation, l'outil reproduirait les cinq versions.
- *Défaut sans dimension ou sans conséquence* (`JUR-T03`) — « les données sont de mauvaise qualité » sans dire en quoi, ni ce que cela coûte (non-conformités, réclamation).
- *Stockage et archivage confondus* — garder vingt ans de fichiers sur les serveurs de l'atelier n'est pas archiver : rien ne fixe leur statut, leur durée ni leur sort final.
- *Paramétrage de progiciel ou échanges techniques avec les portails détaillés* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Dimensions de la qualité, propriétaire et intendant, données de référence | définitions | F07 § 8.1 et 8.3 ; annexe 2.6 | notion de cours |
| Cycle de vie et archivage | définitions | F07 § 8.4 | notion de cours |
| Indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.3 – L'analyse des rebuts de 2026 (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model » ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », rôle et limites du tableur et d'un outil en libre-service, l'informatique décisionnelle comme démarche ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés ». Limites : aucun calcul statistique, aucun algorithme, aucune approche prédictive à construire, aucun outil du marché à citer ; lecture critique des biais, reliée à l'objectif de « Cadences 2030 ».

**Annexes mobilisées** : annexe 2.3 (taux de rebut par usine et par famille, causes déclarées, lot de titane de mars 2026, rebuts par équipe, production des chiffres, affirmation de M. SAUVETERNE, positions sur les outils) ; annexe 2.2 (programmes périmés) ; annexe 2.6 (analyses, corrélation et causalité, outils en libre-service) ; annexe 1.1 (taux de rebut de 4 %, objectif de 2 %, MES à Valcor seulement, projet FRAISURE).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a | Analyses descriptive et exploratoire distinguées ; apport de l'exploratoire appliqué aux rebuts (croisements, concentrations, anomalies de mesure, pistes à vérifier) | 0,5 |
| b-1 | Premier constat argumenté par croisement (titane et Brassignac, effet de la famille et effet propre de l'usine) | 0,5 |
| b-2 | Deuxième constat argumenté par croisement (causes par famille, poids des causes internes, lot de mars 2026) | 0,5 |
| b-3 | Troisième constat argumenté par croisement (nuit, absence de régleur, causes non renseignées, prudence sur l'effet de l'usine) ou fragilité de la mesure | 0,5 |
| b-4 | Affirmation appréciée : vraie pour un épisode, fausse pour l'ensemble ; même matière, taux doublé ; biais de déclaration | 0,5 |
| c-1 | Tableurs et outil en libre-service comparés sur des critères tirés de l'annexe | 0,5 |
| c-2 | Recommandation motivée et trois conditions de réussite | 0,5 |
| d | Représentation choisie et justifiée ; diagnostic en cinq lignes au plus | 0,5 |

**Réponse attendue**

La question est dense pour 4 points : une réponse brève, qui contient les éléments du barème, obtient tous les points.

*2.3 a) – Analyse descriptive et analyse exploratoire*

**L'analyse descriptive** (0,5 pt avec l'application) dit ce qui s'est passé : 50 000 pièces rebutées en 2026, soit 4 % des pièces fabriquées, deux fois la cible de « Cadences 2030 ». C'est ce que reçoit aujourd'hui le comité exécutif, sans détail. **L'analyse exploratoire** croise les données pour repérer des concentrations, des anomalies et des pistes d'explication, qu'il faudra ensuite vérifier ; elle ne prouve pas une cause (annexe 2.6 ; F08 § 2). Appliquée aux rebuts, elle :
- **croise** l'usine, la famille, la cause et l'équipe, pour savoir où agir : la cible de 2 % ne s'atteindra pas en demandant « moins de rebuts » partout, mais en traitant les quelques combinaisons qui concentrent les rebuts ;
- **repère les anomalies de la mesure** avant de conclure : trois définitions du rebut, un quart des causes non renseignées ;
- **met à l'épreuve les affirmations** (« nos rebuts viennent de la matière ») et fait naître des hypothèses (le travail de nuit sans régleur) que l'on vérifiera sur le terrain ou par un essai.

*2.3 b) – Trois constats et l'affirmation de M. SAUVETERNE*

**Trois constats** parmi les suivants (0,5 pt chacun : les informations croisées, leur interprétation et leur portée) :

1. **Les rebuts se concentrent sur le titane et sur Brassignac, mais pas seulement pour une raison de famille.** Le titane fait 20 % des pièces fabriquées (250 000 sur 1 250 000) et 40 % des rebuts ; Brassignac, environ un sixième des pièces, fait 32 % des rebuts. Le croisement du tableau A montre que Brassignac usine surtout du titane (150 000 pièces sur 200 000) : une partie de son taux de 8 % vient de sa spécialité. Mais sur le titane lui-même, Brassignac rebute 10 % des pièces, Valcor 5 %, avec le même métal acheté aux deux mêmes producteurs : à métal égal, Brassignac rebute deux fois plus que Valcor : une part importante de l'écart tient donc à l'usine, à ses méthodes ou à sa façon de compter (D : Brassignac compte les pièces retouchées). Le titane de Brassignac est le premier gisement pour atteindre 2 %.

2. **Les causes internes l'emportent largement, et elles diffèrent selon la famille.** En croisant les causes et les familles (B) : sur le titane, l'usure d'outil explique 35 % des rebuts, deux fois plus que le défaut matière (15 %) ; sur l'aluminium et le moteur, le réglage et l'erreur de programme pèsent ensemble 45 % des rebuts, contre 5 à 10 % pour la matière. L'usure d'outil, le réglage et les programmes relèvent de l'organisation de l'atelier : changement d'outil, présence de régleurs, versions de programmes validées (annexe 2.2). Quant au défaut matière, la moitié des rebuts de titane qui lui sont attribués vient d'un seul lot, en mars 2026, à Brassignac : un problème ponctuel, traçable, que la traçabilité des lots (question 2.1) permet d'isoler.

3. **La nuit rebute deux fois plus que le matin, sans qu'on sache encore pourquoi.** La nuit fait 15 % des pièces et environ 26 % des rebuts, avec un taux de 7 %, contre 3 % le matin ; 40 % des rebuts de nuit n'ont pas de cause renseignée, deux fois plus que de jour. Le croisement avec C (aucun régleur, changements de série faits par les opérateurs) donne une piste plausible. Mais seules Valcor et Brassignac travaillent de nuit : la nuit pèse plus lourd à Brassignac et dans le titane, qui rebutent déjà davantage. Avant de conclure à un effet de l'équipe, il faut comparer le jour et la nuit dans une même usine et pour une même famille : c'est une corrélation, non une causalité.

4. **La mesure elle-même est fragile.** Les usines ne comptent pas toutes la même chose (D) : trois définitions pour quatre usines : Brassignac surestime ses rebuts en comptant des pièces retouchées et livrées, le Portugal les sous-estime en ignorant les pièces écartées en cours d'usinage. Le classement des usines est donc incertain : le Portugal (4 %) est peut-être au-dessus, Brassignac en dessous de ce qu'affiche le tableau. Un quart des rebuts n'a pas de cause, et le lot n'est connu qu'à Valcor.

**L'affirmation de M. SAUVETERNE** (0,5 pt) n'est vraie qu'en partie :
- elle est **fondée pour un épisode** : un lot de titane défectueux a causé environ 1 500 rebuts en mars 2026, et la matière est une cause réelle, surtout pour le titane (15 % de ses rebuts) ;
- elle est **fausse pour l'ensemble** : le défaut matière n'est déclaré que pour environ 10 % des rebuts (de l'ordre de 5 000 pièces sur 50 000) ; même si tous les rebuts sans cause venaient de la matière, elle n'en expliquerait qu'environ un tiers ; et à matière identique, Brassignac rebute deux fois plus de titane que Valcor ;
- la mesure porte un **biais** : la cause est choisie par le chef d'équipe, qui peut être tenté d'attribuer le rebut à l'extérieur, et le défaut matière n'est confirmé par une analyse que pour un rebut sur trois ; le chiffre de 10 % est donc plutôt un maximum. Retenir l'explication qui arrange, sans examiner les données, est un biais de confirmation (`ET-26`).

Conclusion : les rebuts viennent surtout de l'atelier (usure d'outil, réglage, programmes), dans le titane, à Brassignac et peut-être la nuit ; la matière est une cause ponctuelle, à traiter par la traçabilité des lots et le suivi des producteurs.

*2.3 c) – Tableurs ou outil de visualisation en libre-service*

**Comparaison** (0,5 pt) :

| Critère | Tableurs des ingénieurs qualité | Outil de visualisation en libre-service proposé par la DSI groupe |
|---|---|---|
| Autonomie et réactivité | totale : l'ingénieur de Brassignac modifie son graphique « en cinq minutes » | conservée si les ingénieurs composent eux-mêmes leurs tableaux de bord ; perdue si chaque demande passe par la DSI |
| Définitions | trois définitions du rebut ; « justes pour mon usine », mais non comparables | une définition commune, appliquée aux mêmes données, si elle est fixée avant l'outil |
| Croisements entre usines | impossibles sans consolidation manuelle | usines, familles, causes, équipes et lots croisés à la demande |
| Fraîcheur et effort | consolidation trimestrielle en trois jours | données mises à jour chaque jour, sans recopie |
| Fiabilité et traçabilité | ressaisies, formules fragiles, versions multiples, savoir concentré sur une personne | données reliées aux sources (MES, progiciels), règles documentées, historique |
| Limites | — | dépend des données du MES groupe, disponibles usine par usine au fil du déploiement ; risque de multiplier des tableaux de bord contradictoires si les données ne sont pas gouvernées ; compétences à acquérir |

L'informatique décisionnelle est une démarche : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Le choix d'un outil ne règle ni la définition du rebut ni la saisie des causes (`ET-05`).

**Recommandation** (0,5 pt avec les conditions) : adopter l'**outil en libre-service, mais encadré** : la direction de la qualité et la DSI groupe préparent un jeu de données commun et certifié des rebuts (définition, causes, lots, usines, équipes) et les quelques indicateurs de référence présentés au comité exécutif ; les ingénieurs qualité composent librement leurs analyses à partir de ces données. Le tableur reste permis pour une exploration ponctuelle, à partir d'un extrait des données certifiées, jamais comme source des chiffres du groupe. Trois conditions parmi :
1. **une définition commune du rebut et une liste des causes**, fixées par la direction de la qualité, propriétaire de la donnée, avant tout tableau de bord (par exemple : pièce dont la non-conformité s'est conclue par la décision « rebut », retouches exclues, quel que soit le moment de la détection) ;
2. **la saisie à la source**, cause et lot obligatoires sur la fiche de rebut, dans le MES groupe dès sa mise en service dans chaque usine et, d'ici là, dans un formulaire commun ;
3. **l'association des ingénieurs qualité** à la conception des tableaux de bord et leur **formation** à l'outil et à la lecture des données (corrélation et causalité), pour que l'outil soit le leur et non celui de la DSI ;
4. une **gouvernance des tableaux de bord** : les indicateurs de référence sont publiés par la qualité, les analyses personnelles restent signalées comme telles ;
5. un **déploiement progressif**, usine par usine, au rythme du MES groupe, avec une reprise des tableurs de 2026 recalculés selon la définition commune pour garder une base de comparaison.

Deux indicateurs peuvent accompagner la recommandation (valorisés, non exigés) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de rebut selon la définition commune, par usine et par famille | pièces dont la non-conformité s'est conclue par la décision « rebut » / pièces fabriquées × 100 | non-conformités et pièces fabriquées enregistrées dans le MES groupe (formulaire commun d'ici là) | hebdomadaire pour les usines, mensuelle pour le comité exécutif | 2 % en 2030, contre 4 % en 2026 (plan « Cadences 2030 ») | processus |
| Part des rebuts dont la cause et le lot de matière sont renseignés | rebuts avec une cause de la liste et un numéro de lot / rebuts × 100 | fiches de rebut (MES groupe ou formulaire commun) | mensuelle | au moins 95 % fin 2028, contre environ 75 % de causes renseignées en 2026 | processus |

*2.3 d) – La représentation et le diagnostic*

**La représentation** (0,5 pt avec le diagnostic) : des **barres groupées** du taux de rebut, un groupe par usine et une barre par famille, avec une **ligne horizontale à 2 %** (la cible) et le taux du groupe (4 %) ; chaque barre porte son taux et, en étiquette, le nombre de pièces fabriquées, pour ne pas confondre un taux élevé sur un petit volume et un gros gisement. Elles montrent d'un coup d'œil le titane de Brassignac (10 %) et l'écart avec celui de Valcor (5 %). Une note signale que les usines ne comptent pas le rebut de la même façon. Une **matrice colorée** usine × famille ou un **diagramme de Pareto** des causes (barres triées) sont acceptables en complément. À éviter : un secteur des causes seul, de la 3D, des volumes sans taux.

**Le diagnostic** (cinq lignes au plus) :

<!-- note -->
En 2026, 4 % des pièces ont été rebutées, deux fois la cible de 2030. Le titane fait 20 % des pièces et 40 % des rebuts ; Brassignac en rebute 10 %, Valcor 5 %, avec le même métal. La matière n'est déclarée que pour environ 10 % des rebuts : usure d'outil, réglage et programmes pèsent plus de la moitié. La nuit, sans régleur, le taux atteint 7 %, cause à vérifier. Unifier la mesure, puis agir sur le titane et sur la nuit.
<!-- /note -->

**Réponses tolérées**
- Analyse diagnostique nommée à la place d'exploratoire, si elle est distinguée de la description et appliquée aux croisements.
- Constats différents (part des causes non renseignées, aluminium du Portugal à 4 %, poids du moteur faible), s'ils croisent au moins deux informations et sont interprétés.
- Appréciation plus sévère ou plus indulgente de l'affirmation, si elle s'appuie sur les parts de l'annexe et sur le lot de mars 2026.
- Recommandation de garder les tableurs pendant une période de transition, si une définition commune et une source unique sont imposées et si le passage à l'outil est daté.
- Autre représentation (matrice colorée, Pareto, barres empilées), si son choix est justifié par le message et qu'elle montre la cible.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) — « la nuit cause les rebuts » sans voir que Brassignac et le titane y pèsent plus lourd.
- *Chiffres lus sans leurs limites* (`JUR-D06`) — classement des usines pris tel quel malgré trois définitions du rebut.
- *Affirmation acceptée ou rejetée sans examen* — « la matière, c'est 10 %, donc c'est faux » sans voir l'épisode de mars 2026 ni le biais de déclaration.
- *Informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) — recommander un logiciel sans définition commune, sans saisie à la source ni appropriation par les ingénieurs.
- *Calcul statistique, algorithme ou approche prédictive* (`JUR-T07`) — hors attente ; outil du marché cité comme solution.
- *Parts de familles additionnées comme des parts du groupe* — les 35 % d'usure d'outil du titane ne valent pas pour tous les rebuts.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyses descriptive, exploratoire, prédictive | définitions | F08 § 2 ; annexe 2.6 | notion de cours |
| Chaîne décisionnelle, outils décisionnels et libre-service | définitions et méthode | F08 § 1 et 6 | notion de cours |
| Choix d'une représentation, corrélation et causalité, biais de confirmation | méthode | F08 § 5 | notion de cours |
| Indicateur à cinq champs | méthode | F08 § 3 | notion de cours |

---

### 2.4 – Programmes, données des clients et hébergement (3 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques » ; `2.3.d` « Enjeux du Big Data, cloud computing, datacenters et souveraineté numérique », SecNumCloud cité en principe ; `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ». Limites : aucun calcul de valeur ni traitement dans les comptes ; aucune analyse juridique ni droit de la propriété intellectuelle ; SecNumCloud en principe, sans démarche de qualification ; aucune expertise des infrastructures ; ni droits d'accès ni empreinte environnementale de l'hébergement (dossier 3).

**Annexes mobilisées** : annexe 2.4 (programmes, départ du régleur-programmeur, données des clients, projet d'hébergement, courrier de TORSAVEN Moteurs, offre de KESTRAVIA, positions du comité exécutif) ; annexe 2.2 (environ 15 000 programmes utiles sur 60 000, versions) ; annexe 2.6 (valeur d'usage et d'échange, risques, souveraineté, SecNumCloud) ; annexe 1.1 (70 % du chiffre d'affaires avec les deux premiers clients, hausse des cadences, programmes sur les serveurs des usines).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Patrimoine immatériel défini ; valeur d'usage et valeur d'échange des programmes et des données des clients appliquées au cas | 0,5 |
| a-2 | Risques identifiés (perte, fuite, altération, obsolescence, dépendance aux personnes) ; offre de KESTRAVIA appréciée et avis motivé | 0,5 |
| b-1 | Souveraineté numérique définie ; enjeux du projet (apports, droit applicable, dépendance, réversibilité) confrontés à l'exigence de TORSAVEN Moteurs | 0,5 |
| b-2 | Orientation recommandée et motivée (classement des données, offre qualifiée pour les données sensibles, réversibilité, tri préalable, échéance de 2029) | 0,5 |
| c-1 | Deux premiers principes de gouvernance, appliqués au cas | 0,5 |
| c-2 | Deux autres principes, l'ensemble couvrant qualité, conformité, sécurité, valorisation et cycle de vie | 0,5 |

**Réponse attendue**

*2.4 a) – Valeur et risques des programmes et des données des clients ; l'offre de KESTRAVIA*

**Le patrimoine immatériel** (0,5 pt avec la valeur) d'une organisation regroupe ses actifs non physiques — savoir-faire, données, marques, relations — qui contribuent durablement à sa création de valeur ; une donnée a une **valeur d'usage** (ce qu'elle permet de produire ou de décider) et une **valeur d'échange** (ce qu'un tiers donnerait pour l'obtenir) (annexe 2.6 ; F07 § 8.6).

- **Les programmes** sont le savoir-faire d'usinage du groupe, mis en fichiers. Leur **valeur d'usage** est directe : un programme optimisé usine une pièce de titane en deux fois moins de temps que sa première version, ce qui libère de la capacité pour suivre la hausse des cadences de 30 % en limitant les achats de machines ; leur mise au point coûte deux à trois semaines de programmeur et de machine par pièce de titane, et vingt ans de travail ne se reconstituent pas. Leur **valeur d'échange** est révélée par deux faits : un régleur-programmeur les copie avant de rejoindre un concurrent, un client offre un volume garanti pour les obtenir.
- **Les données techniques des clients** (plans, maquettes, spécifications) n'appartiennent pas au groupe : elles lui sont confiées. Leur valeur pour SOLMÉRAC Industries tient à la confiance des clients : sans elles, pas de pièces ; si TORSAVEN Moteurs cesse de les confier, le groupe perd l'accès à ses nouvelles références, alors que les deux premiers clients font 70 % du chiffre d'affaires.

**Les risques** (0,5 pt avec l'offre de KESTRAVIA), parmi :
- **perte** : aucun inventaire, sauvegardes selon des règles propres à chaque usine ;
- **fuite** : copie de plusieurs centaines de programmes de titane sur une clé personnelle ; données des clients mélangées aux programmes, donc exposées aux mêmes copies ;
- **altération et obsolescence** : versions multiples et programmes périmés, cause de non-conformités (annexe 2.2) ;
- **dépendance aux personnes** : le savoir qui permet de comprendre et de faire évoluer un programme reste dans la tête de quelques programmeurs ;
- **perte de confiance d'un client** en cas de fuite de ses données, avec des effets commerciaux bien plus lourds que le coût de la fuite elle-même.

**L'offre de KESTRAVIA** est une tentative de capter la valeur d'échange des programmes contre de la visibilité commerciale : 12 M€ par an pendant trois ans, pour un client qui représente environ 5 % du chiffre d'affaires. Mais :
- le volume « garanti » est inférieur à ce que KESTRAVIA achète déjà : environ 5 % de 290 M€, soit près de 15 M€ par an ; la garantie protège surtout KESTRAVIA ;
- KESTRAVIA pourrait confier les pièces à d'autres fournisseurs avec les programmes du groupe : il obtiendrait un second fournisseur au niveau de SOLMÉRAC Industries, sans en payer la mise au point, et le groupe perdrait sa position à la fin des trois ans ;
- les 40 programmes de titane sont les plus coûteux à mettre au point et les plus différenciants (« nos meilleurs programmes de titane ») ;
- une fois transmis, les programmes échappent au contrôle du groupe, et la garantie de volume ne dure que trois ans.
Avis : **refuser l'offre en l'état**. Proposer une autre réponse au besoin de KESTRAVIA (sécuriser ses approvisionnements en cas de pic) : capacité de secours dans une autre usine du groupe, engagement de délai, ou, au plus, mise à disposition limitée de programmes non stratégiques, sous conditions écrites (usage borné au cas de pic, rémunération, restitution), décidée par le comité exécutif.

*2.4 b) – Le projet d'hébergement et la souveraineté numérique*

**La souveraineté numérique** (0,5 pt avec les enjeux) est la maîtrise, par une organisation, de la localisation de ses données, du droit applicable à ceux qui les hébergent, y compris des lois extra-européennes qui peuvent contraindre un prestataire à communiquer des données, de sa dépendance envers un fournisseur et de sa capacité à reprendre ses données (réversibilité) (annexe 2.6 ; F07 § 8.5 ; F03 § 5.3). Le référentiel **SecNumCloud** (version 3.2, ANSSI) permet de qualifier des offres d'informatique en nuage, notamment au regard de leur protection contre ces lois (annexe 2.6).

Les enjeux du projet :
- **ses apports sont réels** : un stockage unique au lieu de quatre serveurs, des sauvegardes homogènes, un partage facilité entre les usines (pièces usinées au Portugal et finies à Valcor), un coût inférieur d'environ un tiers à celui des offres qualifiées ;
- **localisation n'est pas souveraineté** : des centres de données en Europe ne suffisent pas ; un fournisseur dont le siège est hors de l'Union peut être contraint par une législation extérieure de communiquer les données (`ET-37`) ;
- **l'exigence de TORSAVEN Moteurs** tombe précisément sur ce point : à partir du 1er janvier 2029, ses données devront être hébergées par une offre qualifiée SecNumCloud ou équivalente, à l'abri de telles législations ; l'offre envisagée n'est pas qualifiée ; la respecter conditionne l'accès aux nouvelles références d'un des deux premiers clients ;
- **les programmes**, savoir-faire stratégique du groupe, seraient exposés au même risque, sans exigence d'un client pour le rappeler ;
- **la dépendance et la réversibilité** : les fonctions de partage propres au fournisseur créent une adhérence ; il faut pouvoir reprendre les données et changer de prestataire ;
- **le mélange des données** : programmes, données des clients et fichiers courants sont aujourd'hui sur les mêmes serveurs ; on ne peut pas choisir un hébergement sans les avoir triés et classés.

**Orientation recommandée** (0,5 pt), parmi les formulations motivées :
- **classer d'abord les données** selon leur sensibilité : données techniques confiées par les clients, programmes stratégiques, données courantes ;
- héberger les **données des clients et les programmes** dans une **offre qualifiée SecNumCloud** (ou équivalent européen) d'un prestataire européen, avec des clauses de réversibilité ; le surcoût d'environ 50 % ne porte que sur ces données, et il est faible au regard du risque de perdre les nouvelles références de TORSAVEN Moteurs ;
- laisser, si l'on veut, les **données courantes** dans l'offre la moins chère ;
- **trier avant de migrer** : environ 45 000 fichiers de programmes sans usage courant sont à archiver ou à supprimer (annexe 2.2), ce qui réduit le volume et le coût ;
- tenir l'**échéance du 1er janvier 2029** et préparer la liste des hébergeurs que TORSAVEN Moteurs demande ; vérifier aussi les exigences des autres clients.

*2.4 c) – Quatre principes d'une gouvernance stratégique de ces données*

Une **gouvernance stratégique des données** fixe, au niveau de la direction, qui décide de quoi pour les données qui comptent : qualité, conformité, sécurité, valorisation et cycle de vie (F07 § 8). Quatre principes parmi (0,5 pt pour deux principes appliqués, 0,5 pt pour deux autres, l'ensemble couvrant les cinq enjeux) :

| Principe | Enjeu couvert | Application à SOLMÉRAC Industries |
|---|---|---|
| 1. Tout actif de données est inventorié, classé et confié à un propriétaire | qualité, sécurité | catalogue des programmes et des données confiées par chaque client ; trois niveaux de sensibilité ; propriétaires : le service des méthodes pour les programmes, la direction commerciale et des programmes pour les données des clients ; un intendant par usine |
| 2. Une seule version fait foi | qualité | version de référence validée et liée à l'indice de plan, seule utilisable par les machines (question 2.2) ; contrôle régulier des écarts |
| 3. Les exigences des clients et les textes applicables sont recensés et respectés par conception | conformité | exigences de chaque client recensées (hébergement qualifié de TORSAVEN Moteurs au 1er janvier 2029, confidentialité et usage limité de leurs données) ; hébergement choisi selon le classement ; preuves tenues à jour (liste des hébergeurs) |
| 4. La protection est proportionnée à la valeur | sécurité | les données les plus sensibles (données des clients, programmes de titane) reçoivent la protection la plus forte, définie avec le responsable de la sécurité des systèmes d'information ; aucune copie hors des espaces prévus ; séparation des données de chaque client |
| 5. La valeur est développée en interne et ne se cède que par décision du comité exécutif | valorisation | meilleurs programmes partagés entre les usines (titane de Valcor et de Brassignac) ; toute transmission à un tiers, comme l'offre de KESTRAVIA, décidée au comité exécutif avec ses conditions |
| 6. Chaque donnée a un cycle de vie | cycle de vie | création, validation, service, archivage, suppression, avec des durées fixées par la direction de la qualité ; données des clients restituées ou détruites à la fin de leur programme, selon les conditions à convenir avec chaque client |

Une instance porte ces principes : un comité des données, présidé par la direction de la transformation industrielle et numérique, avec les directions de la qualité, industrielle et commerciale et des programmes, qui arbitre et suit quelques indicateurs (illustratif).

**Réponses tolérées**
- Valeur des programmes illustrée par le coût de leur remplacement, en ordre de grandeur et sans calcul.
- Acceptation de l'offre de KESTRAVIA limitée aux programmes d'aluminium non stratégiques, avec des conditions précises et une décision du comité exécutif.
- Tout l'hébergement dans une offre qualifiée, si le candidat justifie la simplicité et le mélange actuel des données ; maintien temporaire des serveurs des usines jusqu'au choix, si l'échéance de 2029 est tenue.
- Principes formulés autrement (dictionnaire des données techniques, rôle d'un responsable des données), si les cinq enjeux sont couverts et appliqués au cas.

**Erreurs fréquentes**
- *Hébergement « souverain » réduit à la localisation* (`ET-37`) — « les données sont en Europe, donc tout va bien ».
- *Valeur des données chiffrée ou inscrite dans les comptes* — aucun calcul de valeur n'est demandé.
- *Données des clients présentées comme la propriété du groupe* — elles lui sont confiées, pour un usage limité.
- *Analyse juridique ou de la propriété intellectuelle* (`JUR-T07`) — droit d'auteur sur les programmes, secret des affaires, clauses à rédiger : non attendus.
- *Exigence du client présentée comme une obligation légale* — c'est une condition commerciale posée par TORSAVEN Moteurs.
- *Droits d'accès, authentification ou empreinte de l'hébergement détaillés* (`JUR-T07`) — relèvent du dossier 3.
- *SecNumCloud confondu avec une norme internationale* (`ET-01`) — c'est un référentiel de l'ANSSI qui sert à qualifier des offres d'informatique en nuage.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Valeur d'usage et d'échange, patrimoine immatériel, risques sur les actifs de données | définitions | F07 § 8.6 ; annexe 2.6 | notion de cours |
| Souveraineté numérique, réversibilité, dépendance | définitions | F07 § 8.5 ; F03 § 5.3 | notion de cours |
| SecNumCloud, version 3.2 (ANSSI), en principe | référentiel de qualification des offres d'informatique en nuage | `secnumcloud_3_2` / F03 § 5.3 | en vigueur depuis le 08/03/2022 |
| Gouvernance des données : rôles, qualité, cycle de vie | méthode | F07 § 8.1 à 8.4 | notion de cours |

---

### 2.5 – Le registre des certificats d'AVERNYS (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations », du point de vue d'un fournisseur invité à rejoindre un registre de consortium ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO », ISO 22739 comme vocabulaire et champ de MiCA en principe. Limites : ni développement ni contrat intelligent ; aucune analyse du fonctionnement technique du registre au-delà de son vocabulaire ; aucune analyse juridique ; aucune écriture, aucune fiscalité, aucun audit légal.

**Annexes mobilisées** : annexe 2.5 (courrier d'AVERNYS, coûts, gouvernance du consortium, seconde phase en jetons, réactions) ; annexe 2.6 (ISO 22739, MiCA) ; annexe 2.3 (lot de titane défectueux) ; annexe 1.1 (trois progiciels de gestion, projet FRAISURE, AVERNYS, l'un des deux premiers clients avec TORSAVEN Moteurs).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Première phase : opportunités (preuve d'authenticité, certificats matière des producteurs, position chez AVERNYS) et risques (coût et raccordement de trois progiciels, charge de la DSI, gouvernance fixée par AVERNYS, sortie, oracle) | 0,5 |
| a-2 | Seconde phase : opportunité (paiement à cinq jours) et risques (émetteur unique, conservation et remboursement par la même banque, frais de tenue, dépendance) ; recommandation motivée pour les deux phases | 0,5 |
| b-1 | ISO 22739 présentée comme norme de vocabulaire ; projet décrit avec ses termes (registre distribué à permission, nœud, consensus, empreinte, jeton) | 0,5 |
| b-2 | MiCA : la première phase n'en relève pas ; jeton de monnaie électronique ; la banque en relève comme émettrice et pour la conservation, le remboursement incombant à l'émetteur ; AVERNYS et SOLMÉRAC Industries, simples utilisateurs, n'en relèvent pas, sous réserve | 0,5 |

**Réponse attendue**

*2.5 a) – Opportunités, risques et recommandation*

**Première phase : le registre des empreintes de certificats** (0,5 pt).

Opportunités :
- **prouver l'authenticité** de ses certificats de conformité : une empreinte horodatée et signée par SOLMÉRAC Industries rend toute falsification visible à la réception, dans une filière où des certificats falsifiés ont imposé des rappels de pièces ;
- **sécuriser ses propres approvisionnements** : les certificats matière de ses producteurs de métal seraient eux aussi vérifiables, ce qui protège le groupe contre un lot douteux, comme celui de mars 2026 (annexe 2.3) ;
- **rester bien placé chez l'un de ses deux premiers clients** : les fournisseurs inscrits avant la fin de 2028 seront privilégiés pour les nouvelles références ;
- la **confidentialité** est préservée : seules les empreintes sont inscrites, les documents restent chez le groupe.

Risques :
- **le coût et la charge** : 20 k€ d'adhésion, 10 k€ par an, surtout trois raccordements d'environ 40 k€ chacun, soit environ 120 k€, à mener par une DSI déjà mobilisée par le projet FRAISURE ; chaque progiciel raccordé à part multiplie les liaisons ;
- **une gouvernance fixée par AVERNYS seul** : règles d'admission, évolutions, tarifs ; AVERNYS et deux laboratoires tiennent les nœuds : le registre est moins partagé qu'il n'y paraît, et le fournisseur subit les décisions de son client ;
- **la sortie** (Mme LESCOUBET) : que deviennent les preuves si le groupe quitte le consortium ? Les documents restent chez lui, mais la preuve d'antériorité est dans le registre ;
- **l'oracle** : le registre prouve qu'un certificat n'a pas été modifié depuis son inscription, non qu'il est exact ; un certificat faux inscrit par son émetteur reste faux ;
- la **multiplication des registres**, si chaque client crée le sien.

**Seconde phase : le règlement en jetons de monnaie électronique** (0,5 pt avec la recommandation).
- Opportunité : être payé cinq jours après la livraison au lieu de soixante, ce qui renforce la trésorerie sans en faire ici l'analyse financière.
- Risques : dépendance envers un **émetteur unique**, la Banque ORVELIS, partenaire d'AVERNYS ; jetons **conservés** par cette même banque et **remboursés** en euros par elle seule, avec des frais de tenue qu'elle fixe ; enfermement dans l'écosystème d'AVERNYS ; raccordement supplémentaire aux outils de trésorerie ; inquiétude du directeur administratif et financier, qui ne « connaît » pas ce jeton.

**Recommandation** : **rejoindre la première phase, sous conditions** : maintien d'un accès en lecture et d'un export des empreintes du groupe en cas de sortie ; voix des fournisseurs dans la gouvernance du consortium, ou au moins visibilité sur les tarifs ; raccordement par un seul point d'entrée, le futur MES groupe ou un service commun aux trois progiciels, plutôt que trois liaisons ; calendrier compatible avec le projet FRAISURE et l'échéance de la fin de 2028. **Différer la décision sur la seconde phase** : l'étudier lorsqu'elle sera précisée, en exigeant le statut de l'émetteur et du service de conservation au regard de MiCA, les frais de tenue et les conditions de remboursement, et le maintien du paiement en euros pour qui le préfère.

*2.5 b) – ISO 22739 et MiCA*

**ISO 22739:2024** (0,5 pt) est une **norme de vocabulaire** : elle définit les termes des chaînes de blocs et des registres distribués ; ce n'est ni une norme d'exigences, ni une certification, ni une solution (annexe 2.6 ; F11 § 3.4). Avec ses termes, le projet d'AVERNYS est :
- un **registre distribué à permission** : un registre partagé et synchronisé entre des participants identifiés, admis par le consortium ;
- dont les **nœuds** de validation sont tenus par AVERNYS et les deux laboratoires, qui s'accordent par un **consensus** sur les inscriptions ;
- qui enregistre des **empreintes** : un résumé numérique unique d'un document, qui permet de vérifier qu'il n'a pas changé sans permettre de le reconstituer ;
- et, dans la seconde phase, des **jetons** : la représentation numérique d'une valeur, ici un euro, inscrite dans le registre.
Ce n'est pas une base de données partagée administrée par un seul acteur (`ET-08`) ; mais, AVERNYS tenant des nœuds de validation avec deux laboratoires seulement et fixant seul les règles, l'écart avec une base qu'il administrerait se réduit.

**Le règlement MiCA** (0,5 pt), applicable depuis le 30/12/2024, et depuis le 30/06/2024 pour les jetons de monnaie électronique (annexe 2.6 ; F11 § 3.1) :
- la **première phase n'en relève pas** : une empreinte de certificat n'est pas un crypto-actif, elle ne représente aucune valeur transférable ;
- la **seconde phase en relève** : un jeton adossé à l'euro, qui vise une valeur stable en se référant à une seule monnaie officielle, est un **jeton de monnaie électronique** ;
- la **Banque ORVELIS**, en tant qu'**émettrice**, en relève : l'émetteur doit être agréé comme établissement de crédit, ce qu'elle est, ou comme établissement de monnaie électronique, et publier un livre blanc ;
- la **conservation des jetons pour le compte des fournisseurs** est un service sur crypto-actifs : un établissement de crédit comme la Banque ORVELIS peut le fournir après notification à son autorité, les autres prestataires doivent être agréés (seuls les prestataires autorisés peuvent exercer depuis le 02/07/2026) ; le remboursement des jetons en euros incombe à l'émetteur ;
- **AVERNYS**, s'il se contente de payer ses factures en jetons, n'est ni émetteur ni prestataire de services ; il en relèverait s'il émettait lui-même les jetons ou s'il les conservait ou les échangeait pour le compte de ses fournisseurs ;
- **SOLMÉRAC Industries**, qui recevrait des jetons en paiement et les ferait conserver et rembourser par la banque, n'est ni émetteur ni prestataire : elle n'a pas d'agrément à demander, mais elle doit vérifier le statut de l'émetteur et du prestataire, et l'existence du livre blanc, avant d'accepter.

Le règlement ne traite ni du registre des certificats, ni de la valeur probante des empreintes.

**Réponses tolérées**
- Recommandation de refuser la première phase pour l'instant, si le candidat la fonde sur la charge de la DSI et le coût des trois raccordements, et propose d'y revenir avec le MES groupe avant la fin de 2028.
- Recommandation d'un essai limité de la seconde phase sur une partie des factures, avec des conditions de sortie.
- Consensus nommé (preuve d'autorité, tolérance aux pannes byzantines) ou non, s'il est présenté comme l'accord des nœuds identifiés.
- Évocation de la grille d'opportunité (plusieurs acteurs, absence de tiers de confiance, besoin d'horodatage), si elle sert l'appréciation et non une analyse du choix technique d'AVERNYS.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) — ou présentée comme garante de la vérité des certificats.
- *Opportunités sans risques* (`ET-19`) — « transparence et confiance » sans coût, gouvernance ni sortie.
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* (`ET-01`) — c'est un vocabulaire.
- *MiCA appliqué à la première phase*, ou SOLMÉRAC Industries présentée comme devant être agréée.
- *MiCA présenté comme fixant le traitement fiscal ou la présentation des jetons dans les comptes* (`ET-35`) — il n'en traite pas.
- *Contrat intelligent, développement ou analyse financière du paiement à cinq jours* (`JUR-T07`) — hors attente.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués : fonctionnement, usages, grille d'opportunité, limites (oracle, gouvernance du consortium) | définitions et méthode | F11 § 1 et 2 | notion de cours |
| ISO 22739:2024, vocabulaire des chaînes de blocs et des registres distribués | termes du domaine | `iso_22739_2024` / F11 § 3.4 | en vigueur (2e édition, 2024) |
| Règlement (UE) 2023/1114 (MiCA) : jetons de monnaie électronique, émetteur agréé, prestataires de services sur crypto-actifs, en principe | champ donné en annexe 2.6 | `mica` / F11 § 3.1 ; fiche commune § 3 | applicable depuis le 30/12/2024 ; jetons de monnaie électronique depuis le 30/06/2024 |

---

---

## DOSSIER 3 – PILOTER, AUDITER, SÉCURISER ET RENDRE PLUS SOBRE LE SYSTÈME D'INFORMATION DU GROUPE (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les coûts et la performance du système d'information des usines | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord ; `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| 3.2 L'audit des licences des logiciels | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ; `3.2.e` Facteurs de succès et points de vigilance spécifiques à l'audit SI | 2 |
| 3.3 Les risques du système d'information industriel et la détection par l'IA | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3 |
| 3.4 La sécurité des ateliers, les identités et la continuité du MES de Valcor | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3 |
| 3.5 Les salles informatiques et la stratégie SI responsable | `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ; `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) ; `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3 |
| **Dossier 3 – Piloter, auditer, sécuriser et rendre plus sobre le système d'information du groupe** |  | **13** |

Répartition indicative : connaissances (équilibre d'un tableau de bord du SI, démarche d'audit, apports de l'IA à la détection, politique de sécurité, PCA et PRA, Green IT, IT for green et sobriété : items 3.1 b-1, 3.2 a-1, 3.3 b-1, 3.4 a-1, 3.4 b-2 et 3.5 a-1, chacun en partie appliqué au cas) environ 2,5 points ; analyse des annexes et recommandations environ 10,5 points, soit environ 80 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 3.1 – Les coûts et la performance du système d'information des usines (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord » ; `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) ». Limites : les ratios sont donnés et se lisent ; aucune analyse d'écarts, aucun calcul actualisé ; ni coût total de possession, ni retour sur investissement, ni refacturation interne, ni ratio du budget du SI au chiffre d'affaires à commenter.

**Annexes mobilisées** : annexe 3.1 (tableau par usine, budget par nature, commentaires) et annexe 1.1 (effectif par site, dépenses du SI de 6,4 M€, organisation du groupe).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois constats appuyés sur les chiffres de l'annexe 3.1 : le coût par salarié ne dit pas la performance (Brassignac, Portugal, Valcor), une dépense éclatée et en partie hors de la DSI groupe, un pilotage par nature qui ne voit ni les usines, ni le service, ni les risques | 0,5 |
| a-2 | Trois leviers d'optimisation concrets, chacun relié à un constat (support mutualisé aux heures de production, portefeuille d'applications et achats de logiciels, pilotage par usine et par service) | 0,5 |
| b-1 | Ce qu'un tableau de bord du SI équilibre (coûts, performance et qualité du service, risques, lien avec « Cadences 2030 ») ; indicateurs de coût et de disponibilité complets, suivis par usine | 0,5 |
| b-2 | Indicateurs de délai de résolution et de risque complets ; cibles cohérentes avec l'annexe ; la totalité des points est accordée si la formule et la cible sont justes, même si la source ou la fréquence est moins précise | 0,5 |

**Réponse attendue**

*3.1 a) – Trois constats et trois leviers d'optimisation*

Piloter la performance du système d'information, c'est rapprocher ce qu'il coûte, ce qu'il rend aux métiers et ce qui peut l'arrêter, par entité et par service, et non par nature de dépense seulement (F09 § 2 et § 4).

**Trois constats** (a-1) :
1. **Le coût ne dit pas la performance.** Brassignac a la dépense par salarié la plus élevée (2,8 k€) et les plus mauvais résultats : 97 % de disponibilité des applications de production, 10 incidents par poste et par an, 30 h de délai moyen de résolution. L'usine portugaise dépense le moins (1,9 k€ par salarié), mais avec 98 % de disponibilité et 20 h de résolution : la dépense faible y traduit plutôt un sous-investissement. Valcor dépense 2,5 k€ par salarié et obtient les meilleurs résultats (99,5 %, 6 h), avec le seul MES du groupe. Comparer les usines au seul coût par salarié conduirait à prendre le Portugal pour modèle.
2. **Une dépense éclatée, en partie hors de la DSI groupe.** Sur 6 400 k€, 1 350 k€, environ un cinquième, sont engagés par les usines elles-mêmes (500 k€ sur 700 k€ à Brassignac, 400 k€ sur 500 k€ au Portugal). Le support y est assuré à 80 % et à 70 % par des prestataires locaux, aux heures de bureau, alors que les usines travaillent en équipes. Le groupe utilise 215 applications, dont une cinquantaine en double ; Brassignac en compte 55 pour 250 salariés, presque autant que Valcor (60 pour 560).
3. **Un pilotage aveugle.** Le comité exécutif ne reçoit qu'un budget par nature, une fois par an : il ne voit ni les usines, ni la qualité du service, ni les risques, et aucun indicateur de risque n'est suivi alors que « Cadences 2030 » fait de la cybersécurité un objectif. Le tableau par usine a été reconstitué à la main pour la première fois ; le directeur administratif et financier ne peut pas justifier les 6,4 M€ devant le conseil d'administration.

**Trois leviers d'optimisation** (a-2) :

| Levier | Constat | Contenu | Effet attendu |
|---|---|---|---|
| Mutualiser le support dans un centre de services du groupe | 1 et 2 | guichet unique et outil de gestion des incidents commun aux quatre usines ; astreinte calée sur les heures de production (nuit, week-end) ; contrats des prestataires locaux regroupés et assortis de niveaux de service | délais de résolution de Brassignac et du Portugal rapprochés de ceux de Valcor ; moins de contrats locaux à payer et à suivre |
| Rationaliser le portefeuille d'applications et les achats de logiciels | 2 | inventaire des 215 applications, suppression d'une partie de la cinquantaine de doublons ; achats de logiciels et d'abonnements validés par la DSI groupe et la direction des achats (lien avec l'audit de la question 3.2) | moins de licences et de maintenances ; dépense visible |
| Piloter par usine et par service | 3 | budget et suivi présentés par usine et par service (support, applications, infrastructures), dépenses engagées par les usines comprises, sans refacturation ; revue trimestrielle au comité exécutif avec les indicateurs de la question b | le comité exécutif arbitre sur la valeur rendue et les risques, et non sur des natures de dépense |

Conclusion : l'enjeu n'est pas de dépenser moins partout, mais de dépenser mieux là où le service est mauvais (Brassignac, Portugal), et de rendre la dépense visible.

*3.1 b) – Quatre indicateurs suivis par usine*

Un tableau de bord du SI destiné à une direction générale **équilibre** trois regards : ce que coûte le SI, ce qu'il rend aux métiers (performance et qualité du service) et les risques qu'il fait courir ; ses indicateurs, peu nombreux, sont reliés aux objectifs de la stratégie (ici « Cadences 2030 » : cadences et délais, cybersécurité) et répartis sur les axes d'un Balanced Scorecard adapté à la DSI (b-1). Chacun porte une formule, une source, une fréquence, une cible et un axe ; ici, ils sont suivis **par usine**, pour comparer.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Dépense du SI par salarié de l'usine** (b-1) | dépenses du SI de l'usine, y compris celles qu'elle engage elle-même / effectif de l'usine | contrôle de gestion : comptabilité suivie par usine, factures des usines et relevés des cartes d'achat | trimestrielle | au plus 2,5 k€ par salarié dans chaque usine en 2029, à service égal ou meilleur (2,8 k€ à Brassignac en 2026) | financier |
| **Disponibilité des applications de production pendant les heures de production** (b-1) | (heures de production − heures d'indisponibilité du PGI, du MES et des serveurs de programmes) / heures de production × 100 | supervision et registre des incidents | mensuelle | au moins 99,5 % dans chaque usine d'ici fin 2028, le niveau de Valcor (97 % à Brassignac en 2026) | processus |
| **Délai moyen de résolution des incidents qui bloquent une ligne** (b-2) | somme des durées de résolution des incidents bloquants / nombre d'incidents bloquants, de jour comme de nuit | outil de gestion des incidents commun aux quatre usines | mensuelle | au plus 4 h dans chaque usine en 2028 (30 h à Brassignac et 20 h au Portugal pour l'ensemble des incidents en 2026) | client |
| **Taux de comptes nominatifs et à jour** (b-2) | comptes actifs rattachés à une personne présente et revus dans le trimestre / comptes actifs × 100 | annuaire des comptes rapproché du registre du personnel et de la liste des intérimaires | trimestrielle | 100 % fin 2028 | gouvernance |

Le dernier indicateur répond au constat qu'aucun risque n'est suivi : il mesure une cause directe des risques de la question 3.3 et prépare l'évaluation de la cybersécurité demandée par les clients.

**Réponses tolérées**
- Autres constats justes : Brassignac qui garde depuis 2021 ses applications et son prestataire ; Valcor dont le coût s'explique par le MES ; incidents par poste deux fois plus nombreux à Brassignac qu'au siège.
- Autres leviers justes : achats groupés et standardisation des postes et des matériels ; regroupement des infrastructures (développé à la question 3.5) ; convergence des progiciels de gestion, si elle est seulement citée comme levier à long terme.
- Autres indicateurs complets : incidents par poste et par an ; part des dépenses engagées hors de la DSI groupe (cible : au plus 5 %) ; part des applications de production dont la restauration a été essayée avec succès dans l'année ; part des postes d'atelier qui reçoivent encore des mises à jour de sécurité ; satisfaction des usines ; énergie consommée par le SI (axe environnement).
- Axes nommés autrement (utilisateurs pour client ; processus pour l'indicateur de comptes), si le choix est cohérent.

**Erreurs fréquentes**
- *Le Portugal présenté comme l'usine la plus performante* parce que la moins chère par salarié, sans lire la disponibilité et les délais (`JUR-T08`).
- *Indicateurs sans cible ni source*, ou *tableau de bord limité aux indicateurs techniques ou aux coûts* (`ET-18`, `JUR-A02`).
- *Analyse d'écarts budgétaires, refacturation interne ou calcul de ratios supplémentaires* — non demandés (`JUR-T07`).
- *Leviers génériques* (« réduire les coûts », « externaliser ») sans lien avec un constat de l'annexe (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion du SI | coûts par entité et par service, dépense engagée hors de la DSI, pilotage au-delà du budget par nature | F09 § 2 | notion de cours |
| Tableau de bord du SI | équilibre coûts, performance et risques ; Balanced Scorecard (Kaplan et Norton) adapté à la DSI ; indicateurs à cinq champs | F09 § 4 | notion de cours |

---

### 3.2 – L'audit des licences des logiciels (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » ; `3.2.e` « Facteurs de succès et points de vigilance spécifiques à l'audit SI ». Limites : aucune analyse juridique des contrats de licence ; aucune écriture, aucune règle comptable, aucun audit légal ; aucune note de synthèse ni fiche de constat à rédiger.

**Annexes mobilisées** : annexe 3.2 (courrier de CALVERIX Logiciels, faits connus, mission, réactions), annexe 3.1 (1 350 k€ engagés par les usines, une cinquantaine d'applications en double) et annexe 1.1 (comité d'audit, usines, filiale portugaise, 1 300 postes dont 400 partagés).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Périmètre et objectifs de la mission, étapes (cadrage, prise de connaissance, analyse des risques, tests, restitution, suivi), livrables et échéancier tenus dans le premier trimestre 2028, avant mai | 0,5 |
| a-2 | Cartographie du processus de l'achat à la désinstallation (cinq ou six étapes, acteurs actuels) et risque principal de chaque étape, appuyé sur l'annexe | 0,5 |
| a-3 | Trois contrôles à tester, chacun rattaché à une étape, avec sa nature (préventif ou détectif) et la façon de le tester (sondage, rapprochement refait, observation) | 0,5 |
| b | Trois facteurs de succès et trois points de vigilance propres à la mission (équipe sans spécialiste du SI, usine portugaise, délai, indépendance vis-à-vis de la DSI groupe, adhésion des usines) | 0,5 |

**Réponse attendue**

*3.2 a) – La méthodologie de la mission*

Un audit du SI est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel ou de critères définis, la maîtrise d'un processus et formule des recommandations ; sa méthodologie précise le périmètre, les objectifs, les étapes, les livrables et l'échéancier (F10 § 1.2).

**Périmètre et objectifs** (a-1) :
- *Périmètre* : les quatre usines, dont l'usine de la filiale portugaise, et le siège ; tous les logiciels et abonnements, achetés par les usines ou par la DSI groupe, en priorité le logiciel de CALVERIX Logiciels (60 licences, 85 installations) et les 35 abonnements payés par carte ; postes de bureau et postes d'atelier ; le processus de l'expression du besoin à la désinstallation.
- *Objectifs* : apprécier si le groupe sait ce qu'il a acquis, ce qu'il a installé et qui l'utilise ; repérer les installations sans droit et les droits payés sans usage ; préparer le groupe à la vérification de mai 2028 ; recommander les contrôles qui manquent. Les critères sont ceux d'une gestion maîtrisée des actifs logiciels, à faire valider par le comité d'audit dans la lettre de mission, puisqu'aucune règle interne n'existe.

**Étapes, livrables et échéancier** (premier trimestre 2028, environ douze semaines) :

| Étape | Période | Contenu | Livrable |
|---|---|---|---|
| Cadrage | début janvier | mandat, périmètre, critères, équipe, calendrier | lettre de mission validée par le comité d'audit |
| Prise de connaissance | janvier | entretiens (DSI groupe, achats, directeurs d'usine, programmeurs), factures, contrats, relevés des cartes d'achat, extractions de l'inventaire, recensement d'octobre 2027 | cartographie du processus et des risques |
| Programme et tests | février | tests des trois contrôles dans les quatre usines, dont une visite au Portugal | programme de travail, feuilles de constats |
| Restitution | mars | constats validés avec les audités, recommandations hiérarchisées | rapport, note de synthèse au comité d'audit fin mars |
| Suivi | avril | plan d'action (responsable, échéance) avant la vérification de mai | plan d'action, point de suivi |

**Cartographie du processus et risques** (a-2) :

| Étape du processus | Qui agit aujourd'hui (annexe 3.2) | Risque principal |
|---|---|---|
| 1. Expression du besoin et choix du logiciel | l'usine, seule | doublons (une cinquantaine d'applications en double) ; logiciels inconnus de la DSI groupe, non maintenus ou non sécurisés |
| 2. Achat et paiement | l'usine, le revendeur portugais, les cartes d'achat | achats sans contrat ni validation (35 abonnements, environ 90 k€ par carte) ; factures qui ne détaillent pas les licences |
| 3. Enregistrement des droits acquis | personne | le groupe ne peut pas prouver ce qu'il a acheté ni à quelles conditions (par poste, par utilisateur nommé) |
| 4. Installation et attribution | les usines, les régleurs | installations au-delà des droits (85 pour 60 licences) ; logiciels installés sur des postes partagés utilisés par plusieurs personnes |
| 5. Suivi de l'utilisation et renouvellement | un outil d'inventaire qui couvre 660 postes sur 1 300 | écarts non détectés ; licences et abonnements payés sans usage ou renouvelés sans revue |
| 6. Désinstallation et récupération | personne | licences perdues (30 personnes parties encore titulaires) ; logiciels laissés sur des postes réinstallés ; abonnements qui continuent |

Les risques qui en découlent : régularisation coûteuse lors de la vérification de l'éditeur, dépenses inutiles, logiciels non maîtrisés qui fragilisent la sécurité, et arrêt de la programmation si des installations doivent être retirées dans l'urgence.

**Trois contrôles à tester** (a-3) :

| Contrôle | Étape | Nature | Comment le tester |
|---|---|---|---|
| Toute demande de logiciel ou d'abonnement est validée par la DSI groupe et la direction des achats avant la commande ; les cartes d'achat ne servent pas aux logiciels | 1 et 2 | préventif | sondage sur les commandes de logiciels de 2027 et sur les relevés des cartes d'achat des quatre usines : présence et date de la validation ; factures du revendeur portugais rapprochées des licences livrées |
| Rapprochement, chaque trimestre, des installations relevées et des droits acquis, par logiciel et par usine, et traitement des écarts | 5 | détectif | rapprochement refait par les auditeurs pour le logiciel de CALVERIX Logiciels dans deux usines, dont une hors de l'inventaire (Brassignac ou Portugal) ; observation d'un échantillon de postes d'atelier |
| Désinstallation et récupération des licences à chaque départ et à chaque remplacement de poste, attestées avant la réinstallation ou la destruction | 6 | préventif | sondage sur les départs de 2027 (liste de la direction des ressources humaines) et sur les postes remplacés : licence libérée, poste vidé, compte fermé |

Aujourd'hui, ces contrôles n'existent pas ou ne sont pas formalisés : la mission en constatera d'abord l'absence (conception), puis mesurera l'étendue des écarts par les sondages ; elle ne recense pas elle-même les licences à la place de la DSI groupe.

*3.2 b) – Facteurs de succès et points de vigilance* (b)

**Trois facteurs de succès** :
1. **Un mandat fort** : lettre de mission validée par le comité d'audit et soutenue par le directeur général, qui oblige les quatre usines et la filiale portugaise à donner accès aux factures, aux relevés des cartes d'achat et aux postes.
2. **Les compétences qui manquent** : l'équipe n'a pas de spécialiste du SI ; il faut l'adjoindre pour la durée de la mission (auditeur du SI externe, ou personne compétente extérieure à la DSI groupe), et prévoir un appui en portugais.
3. **L'adhésion des audités** : présenter la mission comme une protection du groupe avant la vérification de l'éditeur, non comme le procès de la DSI groupe ou des usines ; valider les constats avec eux et confier chaque recommandation à un responsable.

**Trois points de vigilance** :
1. **Le délai** : la mission doit être restituée fin mars pour laisser un mois d'action avant mai ; le périmètre doit être hiérarchisé (logiciel de CALVERIX Logiciels et abonnements d'abord).
2. **L'indépendance et la fiabilité des données** : la DSI groupe fournit les extractions et fait partie du processus audité ; les auditeurs vérifient l'exhaustivité de ce qu'on leur remet, sans dépendre du seul inventaire, qui ne couvre que la moitié du parc.
3. **La continuité des ateliers et la diffusion des constats** : aucune installation ne doit être retirée sans solution, sous peine d'arrêter la programmation (crainte de Mme PEYRAMONDE) ; le rapport d'audit interne reste interne et n'est pas transmis à l'éditeur ; les suites à donner à un dépassement relèvent de la direction.

**Réponses tolérées**
- Démarche en six ou sept étapes autrement nommées, si le périmètre, les livrables et l'échéancier y figurent.
- Cartographie en cinq étapes (besoin et achat regroupés), ou sous forme de schéma.
- Autres contrôles justes : registre des licences tenu par la DSI groupe et mis à jour à chaque achat ; revue annuelle des abonnements par leurs utilisateurs ; interdiction technique d'installer un logiciel sur un poste partagé sans validation.
- Autres facteurs ou points de vigilance justes : sponsor nommé au comité exécutif ; suites données aux recommandations ; risque de découvrir d'autres éditeurs dans la même situation ; charge de travail des usines pendant la mission.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, livrables ou échéancier oubliés (`JUR-A01`).
- *Analyse juridique des conditions de licence ou calcul d'une régularisation* — non demandés.
- *Audit du SI confondu avec l'audit légal des comptes*, ou recours aux normes d'exercice professionnel (`ET-34`).
- *Contrôles cités sans dire comment les tester*, ou *mesures techniques sans lien avec le processus* (`JUR-T08`).
- *Facteurs de succès génériques* (« bonne communication ») sans lien avec l'équipe, le délai et l'usine portugaise (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche d'audit du SI | cadrage, prise de connaissance, analyse des risques, programme, tests, restitution, suivi ; livrables | F10 § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles préventifs et détectifs, conception puis effectivité | F10 § 2 | notion de cours |
| Facteurs de succès de l'audit | indépendance, compétences, accès aux données, adhésion, suites | F10 § 0 | notion de cours |

---

### 3.3 – Les risques du système d'information industriel et la détection par l'IA (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques ». Limites : aucun essai technique de sécurité, aucun paramétrage, aucun développement d'apprentissage automatique ; le RGPD et le règlement sur l'intelligence artificielle en principe, sans analyse juridique ni classement d'un système ; aucun droit du travail ; aucune analyse d'impact chiffrée.

**Annexes mobilisées** : annexe 3.3 (constats du RSSI, offre de SENTORAL Cyberdéfense, échelle), annexe 3.6 (RGPD, AI Act, ISO/IEC 27001:2022 en principe), annexe 3.4 (comptes génériques des postes partagés) et annexe 1.1 (210 machines, usines en équipes, deux premiers clients).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Trois risques de la nature demandée (technologique, réglementaire, éthique), formulés comme des événements redoutés et appuyés sur des faits de l'annexe | 0,5 |
| a-2 | Évaluation cohérente avec l'échelle de l'annexe 3.3 C (probabilité, gravité, criticité, niveau) et hiérarchie qui en découle | 0,5 |
| a-3 | Un traitement justifié pour chaque risque (réduire, éviter, transférer, accepter) et les mesures qui le mettent en œuvre | 0,5 |
| b-1 | Apports de l'IA à la détection (apprentissage du comportement normal, détection des écarts, surveillance continue), distinguée de l'IA générative, et apport de l'offre pour le groupe | 0,5 |
| b-2 | Limites de l'offre appuyées sur l'annexe : angles morts (machines sans journaux, comptes génériques), faux positifs, blocage automatique et disponibilité des lignes, promesse invérifiable, données du personnel | 0,5 |
| b-3 | Trois conditions de réussite et recommandation argumentée | 0,5 |

**Réponse attendue**

*3.3 a) – Trois risques du système d'information industriel*

Un risque se formule comme un **événement redouté**, avec sa cause et sa conséquence ; il s'évalue par sa probabilité et sa gravité, puis reçoit un traitement : le **réduire**, l'**éviter** en renonçant à l'activité qui le crée, le **transférer** en partie à un tiers, ou l'**accepter** en connaissance de cause (F12 § 2 ; démarche d'appréciation et de traitement des risques d'ISO/IEC 27001:2022, annexe 3.6).

| Nature | Risque (événement redouté) | Faits de l'annexe 3.3 | Probabilité | Gravité | Criticité et niveau |
|---|---|---|---|---|---|
| **Technologique** (a-1) | un rançongiciel, entré par un poste de bureau ou par un poste d'atelier qui ne reçoit plus de mises à jour, se propage par le réseau commun jusqu'aux machines et aux serveurs, et arrête une usine plusieurs jours | 120 machines sur le réseau des bureaux ; 70 commandes numériques et 150 postes d'atelier sans mises à jour ; un sous-traitant comparable arrêté trois semaines en 2027 par le même enchaînement | 3 : menace active dans le secteur, dont les causes sont présentes dans le groupe | 3 : usine à l'arrêt plus d'une journée, et nouvelles références menacées par l'évaluation des clients | **9, prioritaire** |
| **Réglementaire** (a-1) | les données de production rattachées à chaque opérateur sont collectées et conservées sans finalité définie, sans limite de durée et sans que les opérateurs le sachent : le groupe ne peut pas montrer que ce traitement respecte les principes du RGPD, ce que révélerait une réclamation d'un opérateur ou une demande de l'autorité de contrôle | temps de cycle, arrêts, pauses et rebuts enregistrés avec l'identifiant de l'opérateur depuis 2026 ; conservation sans limite ; opérateurs non informés | 2 : la collecte et la conservation non conformes sont en place, mais aucune réclamation ni demande n'est connue : une partie des causes seulement est réunie | 2 : données personnelles traitées de façon non conforme | **4, à traiter** |
| **Éthique** (a-1) | le classement hebdomadaire des opérateurs, affiché dans l'atelier, les juge sur des chiffres qui dépendent surtout de leur machine et de leur équipe : il est injuste, entame leur confiance et les pousse à ne plus déclarer arrêts et rebuts, ce qui dégrade les données dont dépend l'objectif de rebut de « Cadences 2030 » | projet de M. CARBONNEL ; machines de deux à trente ans ; opérateurs non informés | 3 : la décision est annoncée par le directeur de l'usine et toutes ses causes sont présentes (données individuelles, machines d'âges différents) | 2 : confiance du personnel entamée | **6, prioritaire** |

Hiérarchie (a-2) : le risque technologique d'abord (9), parce qu'il peut arrêter une usine et faire perdre de nouvelles références ; puis le risque éthique (6), qui peut être évité tout de suite ; enfin le risque réglementaire (4), qui se traite avec le même dispositif.

**Traitements** (a-3) :

| Risque | Traitement retenu et justification | Mesures |
|---|---|---|
| Rançongiciel propagé aux machines (9) | **réduire** : la production ne peut pas se passer du réseau, mais on peut couper le chemin de l'attaque ; le **transfert** d'une partie des conséquences financières par une cyberassurance n'est qu'un complément | cloisonner les bureaux, les ateliers et les machines, avec des échanges limités au nécessaire ; isoler les 70 machines et les 150 postes sans mises à jour jusqu'à leur remplacement ; sauvegardes hors ligne, restaurations essayées ; procédure de réponse à incident (questions 3.4 et 3.3 b) |
| Données des opérateurs (4) | **réduire** : les données de production sont utiles au pilotage, mais leur traitement doit être encadré | finalité définie (pilotage de la production, et non évaluation individuelle) ; données limitées au nécessaire (les pauses entre deux pièces le sont-elles ?) ; durée de conservation fixée ; opérateurs informés ; accès restreints ; analyse d'impact si le traitement présente un risque élevé pour les personnes, avec la personne chargée des données personnelles |
| Classement des opérateurs (6) | **éviter** : renoncer au classement individuel affiché, qui ne mesure pas ce qu'il prétend mesurer | indicateurs agrégés par ligne ou par équipe, tournés vers l'amélioration des machines et des méthodes ; règles d'usage des données de production fixées par le comité exécutif, discutées avec l'encadrement et les opérateurs |

*3.3 b) – L'offre de détection par l'IA de SENTORAL Cyberdéfense*

**Ce que l'IA apporte à la détection** (b-1) : un modèle d'**apprentissage automatique** apprend, à partir des journaux d'activité, le comportement habituel des comptes, des postes et des équipements, puis signale les écarts (analyse comportementale des utilisateurs et des équipements, outils de collecte et de corrélation des événements de sécurité augmentés par l'IA). Il repère des attaques qui ne ressemblent à rien de connu, traite des volumes qu'aucune équipe ne lit, et surveille en continu. Ce n'est pas de l'IA générative : le modèle classe et détecte, il ne produit pas de contenu (F13 § 1 et § 2). Les attaquants utilisent aussi l'IA, ce qui rend la détection plus nécessaire.

**L'apport pour le groupe** (b-1) : un RSSI seul ne peut pas surveiller quatre usines qui travaillent la nuit et le week-end ; le service donnerait une surveillance permanente et repérerait les deux scénarios des attaques de 2027 : un poste qui interroge des machines qu'il ne contacte jamais (propagation vers l'atelier), une copie massive de fichiers (vol de plans d'un client). Il fournirait aussi une capacité de détection à présenter aux clients lors de leur évaluation de 2028.

**Les limites** (b-2) :
- **Des angles morts là où le risque est le plus fort** : les machines anciennes ne produisent pas de journaux et ne sont pas couvertes ; les 400 postes d'atelier s'ouvrent avec des comptes génériques, si bien qu'une alerte ne dira pas qui a agi.
- **Les faux positifs** : les équipes de nuit et la maintenance du week-end ont des horaires « inhabituels » par nature ; pendant les trois mois d'apprentissage, une part importante des alertes sera fausse ; trop d'alertes finissent par ne plus être lues.
- **Le blocage automatique**, activé par défaut, peut isoler un poste d'atelier ou bloquer un compte en pleine production : il oppose la sécurité à la disponibilité des lignes.
- **Une promesse invérifiable** : « 99 % des attaques » ne repose sur aucune mesure présentée ; « aucune compétence interne » est contredit par les conditions (un interlocuteur joignable 24 heures sur 24 décide des actions).
- **Les données du personnel** : les journaux décrivent l'activité de tous les salariés, transmise au prestataire et conservée douze mois ; selon le RGPD, en principe, ils ne servent qu'à la sécurité, sont limités et conservés une durée définie ; ils ne doivent pas devenir un outil d'évaluation des personnes. L'AI Act impose, en principe, que le personnel qui exploite le système en ait une maîtrise suffisante.
- **Une réponse aux symptômes** : l'outil détecte, il ne supprime ni le réseau commun ni les systèmes sans mises à jour.

**Trois conditions de réussite et recommandation** (b-3) :
1. **D'abord les fondamentaux** : comptes nominatifs dans les ateliers (question 3.4), cloisonnement des réseaux, inventaire de ce que le service couvre et ne couvre pas, avec une surveillance du réseau industriel là où les machines ne produisent pas de journaux.
2. **Une organisation de la réponse** : une astreinte de la DSI groupe et un correspondant par usine ; des procédures écrites ; aucun blocage automatique sur les équipements de production, où la décision reste humaine ; un RSSI renforcé.
3. **Un cadre et une mesure** : finalité limitée à la sécurité, durée de conservation, information du personnel, restitution des données en fin de contrat ; indicateurs suivis chaque trimestre (part des fausses alertes, délai de détection, incidents détectés) ; pilote de trois mois dans une usine avant toute extension.

**Recommandation** : accepter le principe d'une détection par l'IA, mais pas l'offre en l'état : la lancer en 2028 dans une usine, sans blocage automatique dans les ateliers, une fois les comptes génériques supprimés et les réseaux cloisonnés ; l'étendre si les indicateurs du pilote sont bons. Elle complète la politique de sécurité, elle ne la remplace pas.

**Réponses tolérées**
- Probabilité 2 pour le risque technologique (criticité 6, toujours prioritaire), si le candidat s'en tient au fait que rien n'est encore survenu dans le groupe ; probabilité 3 pour le risque réglementaire (criticité 6), si le candidat considère que la situation non conforme existe déjà ; toute évaluation cohérente avec l'échelle et justifiée par un fait.
- Autres risques de la bonne nature : postes d'atelier sans mises à jour exploités par un logiciel malveillant (technologique) ; données des clients divulguées (technologique, de gravité 3) ; journaux du personnel conservés par le prestataire sans durée définie (réglementaire) ; détection par l'IA détournée vers l'évaluation des salariés (éthique).
- Traitement du classement par **réduction** (classement non affiché, par équipe), si le candidat justifie qu'il corrige le biais des machines.
- Recommandation de refus, ou d'acceptation immédiate encadrée, si elle est argumentée par les limites et les conditions.

**Erreurs fréquentes**
- *Trois risques de même nature*, ou *risque formulé comme un manque* (« pas de RSSI ») et non comme un événement redouté (`JUR-T08`).
- *Évaluation qui ne suit pas l'échelle fournie*, ou criticité sans conséquence sur la hiérarchie.
- *Analyse juridique du RGPD, classement du service au regard de l'AI Act, ou droit du travail* — hors sujet.
- *IA présentée comme une solution qui dispense des mesures de base* ; *IA générative confondue avec l'apprentissage automatique* (`ET-09`, `ET-19`).
- *Mesures techniques détaillées (paramétrage, essais techniques)* — non attendues (`JUR-T12`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie et traitement des risques | événement redouté, probabilité, gravité, options de traitement | F12 § 2 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques | `iso_27001_2022` ; F12 § 2 | en vigueur |
| IA défensive | apprentissage automatique, analyse comportementale, faux positifs, explicabilité | F13 § 1 à § 3 | notion de cours |
| RGPD | finalité, minimisation, durée de conservation, sécurité, analyse d'impact, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| AI Act | approche par les risques, maîtrise de l'IA par le personnel, en principe, sans classement | `ai_act`, `omnibus_numerique_ia` ; F13 § 5 | application générale depuis le 02/08/2026 |

---

### 3.4 – La sécurité des ateliers, les identités et la continuité du MES de Valcor (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucun paramétrage d'équipement, aucune expertise des réseaux, aucune démarche de conformité formelle à une norme ; aucun droit du travail ; aucune architecture détaillée.

**Annexes mobilisées** : annexe 3.4 (identités, règles, arrêt du MES, données pour la continuité), annexe 3.3 (réseau commun, systèmes sans mises à jour, exigences des clients), annexe 3.6 (ISO/IEC 27001:2022 en principe) et annexe 1.1 (usines en équipes, Valcor en continu, organigramme).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité du SI définie (objectifs CID et traçabilité, principes, organisation, règles, contrôle), appliquée aux ateliers ; deux principes justifiés par les annexes | 0,5 |
| a-2 | Deux autres principes justifiés ; l'ensemble est adapté aux ateliers (disponibilité des lignes, machines anciennes, tiers) | 0,5 |
| a-3 | Pilotage entre le siège et les usines : approbation par la direction, rôle du RSSI et autorité, instance, correspondants dans les usines, dérogations, indicateurs, contrôle | 0,5 |
| b-1 | Gestion des identités et des accès pour les quatre populations (permanents, intérimaires, postes partagés, départs), appuyée sur les constats | 0,5 |
| b-2 | PCA et PRA distingués ; mesures de continuité en mode dégradé et de reprise du MES de Valcor | 0,5 |
| b-3 | RTO et RPO chiffrés et justifiés par l'annexe 3.4 ; essais prévus | 0,5 |

**Réponse attendue**

*3.4 a) – Une politique de sécurité adaptée aux ateliers et son pilotage*

**La politique de sécurité du système d'information** (PSSI) est le document de référence, approuvé par la direction, qui fixe les objectifs de sécurité (confidentialité, intégrité, disponibilité, traçabilité), son périmètre, ses principes, l'organisation et les rôles, les règles et le dispositif de contrôle ; elle se décline en charte d'usage et en procédures (F12 § 1). Dans les ateliers, la **disponibilité** des lignes et l'**intégrité** des programmes et des enregistrements de contrôle passent au premier plan, sans oublier la confidentialité des plans des clients (a-1).

**Quatre principes** (a-1 et a-2) :
1. **Une seule politique pour le groupe, fondée sur l'analyse des risques** : un socle commun obligatoire dans les quatre usines, filiale portugaise comprise, décliné localement ; il remplace les règles de 2019 de Valcor, celles du prestataire de Brassignac et l'absence de règles au Portugal.
2. **Cloisonner et protéger l'atelier** : les bureaux, les ateliers et les machines forment des zones séparées, entre lesquelles seuls les échanges nécessaires passent ; les équipements qui ne reçoivent plus de mises à jour sont recensés et isolés ; tout nouveau raccordement de machine est validé par la DSI groupe. Les mesures sont conçues pour ne pas arrêter les lignes (interventions programmées avec la production), ce qui répond à l'inquiétude des directeurs d'usine.
3. **Des accès nominatifs, au moindre privilège et limités dans le temps** pour tous, salariés, intérimaires et prestataires : ni compte générique pour accéder aux données, ni compte partagé d'administration (question b).
4. **Prévoir la défaillance** : sauvegardes hors ligne et restaurations essayées, plans de continuité et de reprise pour les applications critiques, à commencer par le MES de Valcor, et gestion des incidents.

**Le pilotage entre le siège et les usines** (a-3) :
- **La direction** : la politique est approuvée par le directeur général en comité exécutif et portée par le directeur (la directrice) de la transformation industrielle et numérique ; elle s'appuie sur ISO/IEC 27001:2022 comme cadre de référence (appréciation des risques, mesures, amélioration continue), sans démarche de conformité formelle à ce stade.
- **Le RSSI** : il définit la politique, coordonne et contrôle son application ; il reçoit une autorité fonctionnelle sur les usines, par mandat du directeur général, et un rattachement qui lui laisse son indépendance vis-à-vis de la DSI groupe qu'il contrôle ; il travaille aujourd'hui seul et doit être renforcé.
- **Les usines** : chaque directeur d'usine répond de l'application dans son usine, avec un correspondant sécurité (souvent le responsable maintenance ou un technicien de la DSI groupe sur place).
- **L'instance** : un comité de sécurité trimestriel (directeur de la transformation, RSSI, responsable de la DSI groupe, directeur industriel, directrice de la qualité, quatre directeurs d'usine) arbitre les priorités et les **dérogations**, écrites et limitées dans le temps.
- **La mesure et le contrôle** : indicateurs suivis par usine (taux de comptes nominatifs, restaurations réussies, équipements isolés) dans le tableau de bord du comité exécutif (question 3.1) ; contrôle par l'audit interne ; préparation des preuves demandées par AVERNYS et TORSAVEN Moteurs au premier semestre 2028.

*3.4 b) – Les identités et les accès, et la continuité du MES de Valcor*

**La gestion des identités et des accès** (IAM) organise le cycle de vie des identités (arrivée, mobilité, départ) et des droits, attribués par rôle, au moindre privilège, et revus périodiquement (F12 § 3). Aujourd'hui, 320 des 1 900 comptes actifs n'ont plus de titulaire présent (b-1).

| Population | Constat (annexe 3.4) | Dispositif |
|---|---|---|
| Salariés permanents | comptes créés usine par usine ; aucune revue | identité tirée du registre du personnel, source unique ; compte créé à l'arrivée avec un profil par métier et par usine ; authentification à plusieurs facteurs pour l'accès à distance et l'administration ; revue semestrielle des droits par les responsables |
| Intérimaires (environ 250) | comptes créés par les usines sans date de fin ; 180 comptes de missions terminées | compte demandé par le chef d'équipe, qui en répond, et créé selon le processus du groupe avec une **date de fin obligatoire**, celle de la mission, qui le désactive automatiquement ; profil limité à l'atelier |
| Postes partagés en atelier (400) | session générique ouverte en permanence, mot de passe collé sur l'écran ; matricule sans mot de passe dans le MES | le poste peut rester ouvert, mais chaque opérateur s'identifie dans les applications (MES, logiciel de programmation) par son **badge**, le même que celui qui ouvre l'atelier : badges et comptes rapprochés dans une identité unique ; plus aucun compte générique n'accède aux données |
| Départs | la DSI groupe n'est pas prévenue ; 140 comptes de salariés partis, dont 12 avec des droits d'administration ou un accès à distance ; comptes partagés des prestataires | un seul processus : le départ enregistré par la direction des ressources humaines déclenche le même jour la désactivation du compte, du badge et la récupération des licences ; nettoyage immédiat des 320 comptes, en commençant par les 12 comptes à privilèges ; accès des prestataires nominatifs, ouverts à la demande et tracés |

**PCA et PRA** (b-2) : le **plan de continuité d'activité** maintient les activités critiques pendant la crise, au besoin en mode dégradé ; le **plan de reprise d'activité** organise le rétablissement du système et le retour à la normale après le sinistre (F12 § 4). Ils découlent tous deux d'une analyse de l'impact d'un arrêt sur l'activité : à Valcor, le MES porte les ordres de fabrication, les dossiers de fabrication, les enregistrements des contrôles et l'édition des certificats, dans une usine qui travaille en continu, jusqu'à son remplacement en avril 2030.

| Plan | Mesures pour le MES de Valcor |
|---|---|
| **PCA (continuer en mode dégradé)** | à chaque équipe, impression ou copie sur un poste de secours des dossiers de fabrication des huit heures à venir ; fiches papier d'enregistrement des contrôles, ressaisies au retour du MES ; édition de secours des certificats ; procédure connue des chefs d'équipe et exercée ; astreinte de la DSI groupe la nuit et le week-end, et engagement d'intervention de l'éditeur le week-end |
| **PRA (revenir à la normale)** | serveur de secours hors de la salle de Valcor, alimenté en continu par la copie des données ; sauvegardes hors ligne et hors du site ; procédure de restauration écrite ; au moins quatre personnes formées, au lieu de deux |

**RTO et RPO justifiés** (b-3) :
- **RTO** (durée maximale d'interruption admissible) : **4 heures**. Au-delà, les expéditions du jour ne partent plus et les retards de livraison reprennent, comme en mars 2027 (trois livraisons à AVERNYS, une à TORSAVEN Moteurs) ; le mode dégradé tient une durée de poste, 8 heures, si les dossiers ont été imprimés à l'avance : il couvre largement le RTO. Le RTO est fixé à 4 heures, et non à 8, parce que le mode dégradé n'existe pas encore (dossiers non imprimés), qu'il impose des ressaisies et que les certificats sont édités par le MES : on ne parie pas la tenue des expéditions sur le papier.
- **RPO** (perte de données maximale admissible) : **15 minutes au plus**. Un enregistrement de contrôle perdu ne se reconstitue pas : les trois heures perdues en mars 2027 ont obligé à contrôler de nouveau 300 pièces. Avec une sauvegarde par nuit, la perte peut aujourd'hui atteindre une journée de production ; seule une copie continue des données vers le serveur de secours tient cet objectif.
- **Essais** : restauration complète essayée deux fois par an, et exercice annuel de mode dégradé avec une équipe ; un plan non essayé n'existe pas.

**Réponses tolérées**
- Autres principes justes : maîtrise des tiers (prestataires locaux, revendeur, constructeurs de machines) ; sensibilisation adaptée aux opérateurs et aux régleurs ; traçabilité des actions sur les programmes ; classement des données selon leur sensibilité (plans des clients).
- RSSI rattaché au directeur de la transformation ou au directeur général, si l'indépendance vis-à-vis de la DSI groupe est justifiée.
- Postes partagés : session nominative rapide par badge sur chaque poste, ou comptes nominatifs avec changement rapide d'utilisateur.
- RTO de 2 à 4 heures, ou jusqu'à 8 heures (une durée de poste) si le candidat le subordonne à un mode dégradé effectivement préparé (dossiers imprimés à chaque équipe, édition de secours des certificats) ; RPO de quelques minutes à une heure, si le candidat s'appuie sur la perte des contrôles et sur la limite des expéditions ; RPO « proche de zéro ».

**Erreurs fréquentes**
- *PCA et PRA confondus*, ou *RTO et RPO inversés ou non justifiés* (`ET-02`, `ET-03`, `JUR-S02`).
- *Politique de sécurité réduite à une charte ou à une liste de mesures techniques*, sans organisation ni pilotage (`ET-27`, `JUR-T12`).
- *RSSI présenté comme un technicien*, ou laissé sans autorité sur les usines (`ET-15`).
- *Postes partagés traités par un simple changement de mot de passe*, sans identification individuelle.
- *Paramétrage d'équipements, expertise des réseaux, démarche de conformité formelle à une norme, ou droit du travail* — hors sujet.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| PSSI et acteurs | objectifs CID et traçabilité, principes, organisation, RSSI, correspondants | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité fondé sur l'appréciation des risques, annexe A de 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |
| IAM | cycle de vie des identités, moindre privilège, revues, authentification à plusieurs facteurs | F12 § 3 ; F10 § 3.1 | notion de cours |
| PCA, PRA, RTO, RPO | continuité en mode dégradé, reprise, objectifs de durée et de perte, essais | F12 § 4 | notion de cours |

---

### 3.5 – Les salles informatiques et la stratégie SI responsable (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale » ; `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » ; `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ». Limites : aucun calcul d'empreinte, aucun chiffre de l'étude de l'ADEME et de l'Arcep, aucun cadre de durabilité appliqué au groupe ; la souveraineté de l'hébergement n'est pas à traiter ; aucun chiffrage des options.

**Annexes mobilisées** : annexe 3.5 (salles, équipements, options, positions), annexe 3.6 (loi REEN et RGESN), annexe 3.3 (postes d'atelier sans mises à jour) et annexe 1.1 (objectif de − 25 % d'énergie par pièce, une salle par usine, 1 300 postes).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Green IT, IT for green et sobriété numérique distingués et appliqués au cas ; trois axes d'une stratégie SI responsable, dont la gouvernance | 0,5 |
| a-2 | Réponse argumentée à l'objection de M. SAUVETERNE (et à la position de Mme VAUTRINEL) : part des salles dans l'électricité, empreinte qui ne se réduit pas à l'énergie, contribution du SI aux − 25 % | 0,5 |
| b-1 | Les trois options appréciées au regard de l'empreinte (énergie, nombre de serveurs, refroidissement, transparence, effet rebond, contraintes des ateliers) | 0,5 |
| b-2 | Trajectoire de transition en trois étapes, réaliste et compatible avec la continuité de la production | 0,5 |
| c-1 | Une bonne pratique de mutualisation et une sur le cycle de vie des équipements, appuyées sur les constats | 0,5 |
| c-2 | Troisième bonne pratique appuyée sur un constat ; attention à la tension entre durée de vie et sécurité des postes d'atelier | 0,5 |

**Réponse attendue**

*3.5 a) – Les axes d'une stratégie SI responsable*

Le **Green IT** réduit l'empreinte du système d'information lui-même : équipements, salles et centres de données, logiciels, usages. L'**IT for green** met le numérique au service de la réduction de l'empreinte de toute l'entreprise, ici la mesure de l'énergie consommée par machine et par pièce. La **sobriété numérique** interroge d'abord le besoin, avant l'efficacité : éteindre les serveurs qui ne servent plus, ne pas renouveler un poste qui fonctionne ; elle ne se réduit pas à une économie d'énergie (F14 § 3) (a-1).

**Trois axes** (a-1) :
1. **Intégrer le numérique responsable à la gouvernance du SI** : objectifs et indicateurs (énergie du SI, nombre de serveurs, durée de vie des postes) dans le tableau de bord du comité exécutif (question 3.1) ; critères environnementaux dans chaque projet et chaque achat du SI ; une instance qui en répond, puisqu'aucune n'en traite aujourd'hui. La durabilité n'est pas un ajout « pour plus tard ».
2. **Sobriété et Green IT des infrastructures et des équipements** : hébergement regroupé (question b), durée de vie allongée, réemploi, achats responsables (question c), dans l'esprit de la loi REEN (limitation du renouvellement des terminaux, centres de données moins énergivores) et, pour les services numériques que le groupe fait développer, du RGESN (annexe 3.6).
3. **IT for green** : mettre les données du système d'information au service de l'objectif de − 25 % d'énergie par pièce, en mesurant l'énergie consommée par machine et par pièce et en la rendant visible aux usines.

S'y ajoutent la sensibilisation et les compétences de la DSI groupe et des usines.

**La réponse à l'objection** (a-2) : M. SAUVETERNE a raison sur un point : les salles ne représentent qu'environ 1,5 % de l'électricité des usines (900 MWh sur environ 60 000 MWh) ; les moderniser ne fera pas gagner 25 % d'énergie par pièce. Mais :
- l'empreinte du système d'information ne se réduit pas à l'électricité des salles : la fabrication de 130 serveurs et des environ 325 postes achetés chaque année pèse lourd, et ne se voit pas sur la facture d'électricité ;
- la principale contribution du SI à l'objectif de − 25 % passe par l'IT for green : sans mesure de l'énergie par machine et par pièce, l'objectif ne peut être ni piloté ni prouvé ;
- regrouper les salles réduit aussi des risques (climatisations de 2008 et 2009, 30 serveurs inutiles) et le nombre de salles à sécuriser.
À Mme VAUTRINEL, on répond que la durabilité doit être intégrée maintenant aux choix qui engagent le groupe pour des années (hébergement, renouvellement des postes), sans quoi elle coûtera plus cher ensuite.

*3.5 b) – Les trois options d'hébergement et la trajectoire de transition*

| Option | Effet sur l'empreinte | Limites | Appréciation |
|---|---|---|---|
| 1. Moderniser les quatre salles (b-1) | énergie des salles divisée environ par deux ; de 130 à environ 50 serveurs | quatre climatisations neuves à fabriquer et à entretenir ; petites salles toujours peu efficaces à refroidir ; quatre salles à sécuriser et à renouveler | progrès réel mais limité, qui fige l'éparpillement |
| 2. Centre de données régional à faible empreinte (b-1) | de 130 à environ 35 serveurs, donc beaucoup moins de matériel à fabriquer et à renouveler ; refroidissement d'environ un quart de l'électricité au lieu de la moitié ; électricité bas carbone ; chaleur récupérée | petits locaux techniques à garder dans chaque usine pour ce qui doit fonctionner sans liaison (MES, et copie locale des programmes des ordres de fabrication en cours) ; liaisons doublées | meilleure réduction de l'empreinte, compatible avec la production |
| 3. Informatique en nuage d'un grand fournisseur (b-1) | plus de salles ni de serveurs à acheter, mais l'empreinte est déplacée chez le fournisseur et non supprimée | émissions publiées seulement au niveau mondial : le groupe ne peut ni mesurer ni piloter son empreinte ; capacités « illimitées » qui favorisent l'effet rebond ; ateliers dépendants d'une liaison internet (quatre coupures au Portugal en 2027), incompatible avec une production en continu | à réserver à des services sans contrainte d'atelier, et seulement si le fournisseur publie des données par client |

**Trajectoire recommandée, en trois étapes** (b-2) :
1. **2028 – Mesurer et sobriété immédiate** : mesurer l'énergie de chaque salle ; éteindre, après vérification, la trentaine de serveurs inutiles ; regrouper les serveurs par virtualisation dans les salles existantes ; aucun investissement lourd dans les climatisations ; critères environnementaux dans les achats.
2. **2028-2029 – Regrouper dans le centre de données régional**, usine par usine, en commençant par Brassignac (climatisation de 2008, serveurs utilisés à 10 %), puis Saint-Orbès et le Portugal, une fois sa liaison fiabilisée, et Valcor en dernier, où le MES exige la plus grande continuité ; le serveur de secours du MES (question 3.4) peut y être hébergé.
3. **2030 – Fermer les salles** : ne garder dans chaque usine qu'un petit local technique ; recourir à l'informatique en nuage pour des services de bureau, au cas par cas, si le fournisseur rend compte de leur empreinte ; revoir chaque année les indicateurs (énergie du SI, nombre de serveurs, taux d'utilisation).

*3.5 c) – Trois bonnes pratiques Green IT*

| Bonne pratique | Constat de l'annexe 3.5 | Contenu | Indicateur possible |
|---|---|---|---|
| **Mutualiser les serveurs** (c-1) | 130 serveurs utilisés à 10 à 20 % ; une trentaine ne servent plus | virtualisation et regroupement sur une plateforme commune aux quatre usines ; extinction des serveurs inutiles ; capacité dimensionnée au juste besoin | taux moyen d'utilisation des serveurs ; nombre de serveurs |
| **Allonger le cycle de vie des postes** (c-1) | postes renouvelés tous les quatre ans quel que soit leur état ; environ 325 achetés par an ; postes détruits, jamais réemployés | renouvellement selon l'état et non par lots, durée portée à six ans pour les postes de bureau, soit environ un tiers d'achats de postes de bureau en moins (environ 150 par an au lieu de 225) ; réparation, réemploi et reconditionnement plutôt que destruction ; effacement des données et filière de traitement des déchets électroniques tracée. Pour les postes d'atelier, la durée ne s'allonge que tant qu'ils reçoivent des mises à jour de sécurité (150 d'entre eux n'en reçoivent plus, annexe 3.3) | durée de vie moyenne des postes ; part des postes réemployés ou reconditionnés |
| **Acheter de façon responsable** (c-2) | aucun critère de durée de vie ni de réparabilité ; fournisseur en nuage qui ne publie que des émissions mondiales | critères de durée de garantie, de réparabilité et de reprise dans les achats de postes et de serveurs ; dans les contrats d'hébergement, efficacité du refroidissement, origine de l'électricité et données d'émissions par client | part des achats du SI qui comportent des critères environnementaux |

**Réponses tolérées**
- Autres axes justes : sensibilisation des utilisateurs et des usines ; écoconception des services numériques développés (RGESN) ; sobriété des données (purge, archivage) ; achats responsables présentés comme un axe.
- Option 1 retenue pour Valcor seulement, avec l'option 2 pour les trois autres usines, si le candidat la justifie par la continuité du MES.
- Trajectoire en trois étapes autrement découpées, si elle commence par la mesure et la sobriété et ménage la continuité des ateliers.
- Troisième bonne pratique différente : extinction des postes de bureau la nuit et le week-end ; écoconception des applications (RGESN) ; purge des données stockées.
- Durée de vie des postes de bureau portée à cinq ans, si le candidat en tire environ un cinquième d'achats de postes de bureau en moins (180 par an au lieu de 225).

**Erreurs fréquentes**
- *Sobriété confondue avec l'économie d'énergie*, ou *empreinte du SI réduite à l'électricité* (`ET-12`, `ET-38`).
- *Informatique en nuage présentée comme neutre pour l'environnement*, sans voir le déplacement de l'empreinte ni l'effet rebond.
- *Objection de M. SAUVETERNE acceptée telle quelle* (rien à faire), ou *rejetée sans voir qu'il a raison sur la part des salles* (`JUR-T03`).
- *Durabilité traitée comme un ajout marginal*, hors de la gouvernance du SI (`JUR-T11`).
- *Calcul d'empreinte, chiffres de l'étude de l'ADEME et de l'Arcep, ou souveraineté de l'hébergement développée* — non attendus.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, IT for green, sobriété | distinction et application ; mutualisation, cycle de vie, achats responsables | F14 § 3 et § 5 | notion de cours |
| Centres de données et informatique en nuage | refroidissement, énergie bas carbone, chaleur récupérée, déplacement de l'empreinte, effet rebond | F14 § 1 et § 5 | notion de cours |
| Loi REEN | limitation du renouvellement des terminaux, centres de données moins énergivores | `loi_reen` ; F14 § 2 | en vigueur |
| RGESN, version 2 (2024) | écoconception des services numériques, dont l'hébergement | `rgesn_2024` ; F14 § 2 | publié le 17/05/2024 |
