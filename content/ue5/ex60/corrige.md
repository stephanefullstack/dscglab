# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 60 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation, F12 sécurité et résilience, F14 numérique responsable, F15 RGPD opérationnel, `commun/fiches/CSRD_ESRS_omnibus.md` et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les données d'émissions demandées par les grands clients | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) ; `4.3.a` Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale | 3,5 |
| 3.2 Le numérique responsable dans le réseau | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ; `4.3.c` Gouvernance SI orientée RSE : inclusion, éthique, sobriété | 2 |
| 3.3 Les risques de la plateforme commune | `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers ; `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.d` Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. | 3 |
| 3.4 Le socle de sécurité commun au GIE et à ses membres | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques ; `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ; `4.2.e` Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques | 3 |
| 3.5 La revue de la chaîne des données d'émissions | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ; `3.2.a` Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance | 1,5 |
| **Dossier 3 – Répondre aux demandes de durabilité des clients et sécuriser la plateforme commune** |  | **13** |

Répartition indicative : connaissances (attentes des ESRS, sobriété et Green IT, typologie des risques, obligations du RGPD et apport de l'ISO/IEC 27001:2022, politique de sécurité fondée sur l'analyse des risques, contrôle clé) environ 3 points (items 3.1 a-1, 3.2 a-1, 3.3 a-1, 3.3 b-3, 3.4 a-1 et 3.5 a-1, chacun en partie appliqué au cas) ; analyse des annexes et recommandations environ 10 points, soit environ 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 58 minutes.

---

### 3.1 – Les données d'émissions demandées par les grands clients (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » ; `4.3.a` « Déployer une stratégie SI responsable en intégrant les principes de durabilité, de sobriété numérique et les exigences réglementaires en matière de RSE et de performance environnementale ». Limites : le champ de la CSRD est donné par l'énoncé, jamais déterminé ; ni codes d'exigences des ESRS, ni points de données ; aucun calcul d'émissions ; aucun bilan des émissions du GIE ; la vérification des informations de durabilité des clients n'est pas à traiter.

**Annexes mobilisées** : annexe 3.1 (demande des grands clients, 350 000 réservations des grands clients en 2026, méthode de l'éditeur, 20 000 vols hors de l'outil, train et hôtel non couverts, tableurs de trois agences, deux écarts relevés, données de 2027), annexe 3.6 (CSRD, Omnibus I, ESRS révisées, GHG Protocol) et annexe 1.1 (45 grands clients qui représentent 38 % du volume d'affaires et publient selon les ESRS, outil en ligne, mid-office, back-office hébergé pour 34 agences, quatre agences qui gardent le leur, reporting trimestriel en tableur, objectif 3 du plan).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Attentes des ESRS présentées en principe (état de durabilité, double matérialité, chaîne de valeur, informations sur le climat, vérification par un auditeur de durabilité) et reliées à la demande : les déplacements des salariés font partie des émissions de la chaîne de valeur des clients ; aucun assujettissement déterminé | 0,5 |
| a-2 | Exigences de collecte : tous les modes, tous les canaux, toutes les agences, données saisies à la source, avec les chiffres de l'annexe | 0,5 |
| a-3 | Exigences de traçabilité et de fiabilité : rattachement à la réservation, méthode et facteurs uniques et documentés, corrections tracées, vérifiabilité | 0,5 |
| a-4 | Rôle de la DSI : organiser la collecte et garantir la qualité et la traçabilité, distingué de celui des clients et de leur auditeur | 0,5 |
| b-1 | Deux premières mesures (méthode et facteurs communs ; collecte à la source pour tous les modes et canaux), chacune justifiée par un constat | 0,5 |
| b-2 | Deux autres mesures (traçabilité de bout en bout ; contrôle avant livraison et livraison sobre), chacune justifiée, et inscription de la chaîne dans une stratégie SI responsable | 0,5 |
| b-3 | Un indicateur complet (formule, source, fréquence, cible, axe), relié à un constat | 0,5 |

**Réponse attendue**

*3.1 a) – Ce qu'attendent les ESRS et ce que cela exige du système d'information du GIE*

**Les attentes des ESRS** (a-1) : les entreprises dans le champ de la CSRD établissent un **état de durabilité** selon les ESRS. Il repose sur la **double matérialité** : l'entreprise publie ses impacts sur les personnes et l'environnement et les effets des enjeux de durabilité sur sa situation. Il couvre la **chaîne de valeur**, en amont et en aval, et comprend des normes transversales et des normes thématiques, dont une norme sur le changement climatique (annexe 3.6 ; fiche commune § 1 et § 2). Les informations publiées doivent être **fiables et justifiables**, puisque l'état de durabilité est vérifié par un auditeur de durabilité. Les ESRS révisées s'appliquent aux exercices ouverts à compter du 01/01/2027 : d'où la demande « à partir de l'exercice 2027 ». Application : les déplacements professionnels des salariés font partie des autres émissions indirectes de la chaîne de valeur (scope 3, GHG Protocol) ; pour les 45 grands clients, le GIE est donc un **fournisseur de données** dont dépend une partie de leur état de durabilité. L'énoncé donne leur situation ; le GIE n'a ni assujettissement à déterminer, ni bilan de ses propres émissions à établir.

**Les exigences de collecte** (a-2) :
- **Tous les modes** : en 2026, seuls des vols ont une estimation (120 000 sur les 350 000 réservations des grands clients, environ un tiers) ; le train (105 000) et l'hôtel (77 000), soit plus de la moitié des réservations, n'en ont aucune. Il faut collecter la distance du trajet en train (non enregistrée aujourd'hui), le nombre de nuitées et le pays de l'hôtel, et la classe pour tous les modes.
- **Tous les canaux** : les 20 000 vols réservés par les conseillers sur les sites des compagnies manquent ; le second client a compté 3 000 vols contre 2 600 dans le rapport. La source de l'exhaustivité doit être l'ensemble des réservations facturées, et non le seul outil en ligne.
- **Toutes les agences** : trois agences calculent à part dans des tableurs ; quatre agences gardent leur propre progiciel de back-office (annexe 1.1) et leurs réservations doivent rejoindre la chaîne.
- **À la source** : les données doivent être saisies dans le dossier de réservation, au moment de la réservation, et non reconstituées après coup ; les données de janvier à septembre 2027, qui ont les mêmes lacunes, devront être complétées à partir des dossiers et des back-offices pour la livraison de février 2028.

**Les exigences de traçabilité et de fiabilité** (a-3) :
- **Traçabilité** : chaque émission doit pouvoir être rattachée à sa réservation (identifiant du dossier), à la méthode et à la version des facteurs d'émission utilisés, et chaque correction doit laisser une trace. Aujourd'hui, un tableur corrigé est renvoyé sans dire ce qui a changé : l'auditeur du client ne peut pas remonter d'un chiffre à la réservation.
- **Fiabilité** : une seule méthode et une seule table de facteurs, documentées, stables et datées, pour tout le réseau. Aujourd'hui, la méthode de l'éditeur est inconnue et ses facteurs ont changé en mars 2026 sans prévenir, si bien que deux trimestres ne sont pas comparables ; trois agences ont leurs propres facteurs, et le premier client a reçu deux chiffres écartés d'environ 20 % pour les mêmes vols. Des contrôles (complétude des dossiers, rapprochement avec les réservations facturées) doivent précéder chaque livraison.

**Le rôle de la DSI** (a-4) : la DSI est l'**architecte de la collecte** (sources, flux entre l'outil en ligne, le mid-office et les back-offices, données à saisir, calcul en un seul endroit) et la **garante de la qualité et de la traçabilité** des données (contrôles, conservation des versions, piste d'audit, documentation remise aux clients) (F14 § 2). Elle conçoit la chaîne avec l'équipe de l'offre aux entreprises de Mme CARVIGNY, qui porte la relation avec les clients et le choix de la méthode, et elle obtient de l'éditeur la documentation de sa méthode ou cesse de l'utiliser pour le rapport. Elle ne publie pas les informations de durabilité des clients et ne les vérifie pas : ce rôle revient aux clients et à leurs auditeurs.

*3.1 b) – Quatre mesures pour la chaîne des données d'émissions*

| Mesure | Ce qu'elle organise | Constat de l'annexe 3.1 |
|---|---|---|
| **1. Une méthode et une table de facteurs d'émission communes au réseau** (b-1) | une méthode écrite, une table de facteurs tirée de sources publiques reconnues, datée et versionnée, tenue par l'équipe de l'offre aux entreprises avec la DSI ; la même pour les 38 agences et pour tous les modes ; tout changement est décidé, daté et annoncé aux clients | méthode de l'éditeur inconnue, facteurs changés en mars 2026 sans prévenir ; trois agences avec leurs propres facteurs ; écart d'environ 20 % pour les mêmes vols |
| **2. Une collecte à la source, pour tous les modes et tous les canaux, et un calcul en un seul endroit** (b-1) | le mid-office complète chaque dossier (mode, distance, classe, nuitées, pays) et met en file les dossiers incomplets ; les réservations faites hors de l'outil et celles des quatre agences qui gardent leur back-office rejoignent la chaîne ; un module commun calcule les émissions de toutes les réservations ; les tableurs des agences disparaissent | 20 000 vols hors de l'outil absents ; train et hôtel non couverts ; distance du train non enregistrée ; 3 000 vols contre 2 600 |
| **3. Une traçabilité de bout en bout** (b-2) | l'identifiant de la réservation est porté jusqu'à chaque ligne d'émission, avec la version de la méthode et des facteurs ; les corrections sont journalisées ; chaque fichier livré est conservé ; un dossier de méthode est remis aux clients pour leur auditeur | demande de rattachement à chaque réservation et de vérification ; tableurs corrigés et renvoyés sans trace |
| **4. Un contrôle avant livraison et une livraison sobre** (b-2) | avant chaque livraison, rapprochement des réservations facturées et des réservations portant une émission, écarts expliqués ; un fichier standard par client, produit par la chaîne commune, à la place des extractions assemblées en tableur ; seules les données demandées sont collectées, en un seul exemplaire, avec une durée de conservation fixée | rapport trimestriel en tableur ; deux écarts découverts par les clients et non par le GIE ; fichier de l'exercice 2027 attendu avant la fin de février 2028 |

**Une stratégie de système d'information responsable** (b-2) : ces mesures ne sont pas un ajout au reporting. Elles répondent à l'objectif 3 du plan « VÉLARDIS 2030 », que le SI commun doit servir, et elles font de la donnée d'émissions une **donnée de gestion du réseau**, saisie une fois, contrôlée et partagée. La sobriété s'y applique aussi : une seule chaîne au lieu de trois tableurs et d'une méthode d'éditeur, aucune copie inutile. Priorité : la méthode commune et le rattrapage des données de 2027 d'abord, sans quoi le fichier de février 2028 ne pourra pas être livré.

**Indicateur** (b-3) :

| Nom | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de couverture traçable des réservations des grands clients | réservations des grands clients dont l'émission est calculée par la méthode commune et rattachée au dossier / réservations facturées aux grands clients sur la période × 100 | module commun de calcul des émissions et progiciels de back-office des agences | trimestrielle, et avant chaque livraison annuelle | 100 % pour le fichier de l'exercice 2027 remis en février 2028, contre 0 % en 2026 selon cette définition (seuls 120 000 vols sur 350 000 réservations, environ un tiers, avaient une estimation, faite par la méthode de l'éditeur) | environnement |

**Réponses tolérées**
- ESRS présentées par leur architecture (normes transversales, normes thématiques environnementales, sociales et de gouvernance) sans mention de la double matérialité, si le lien avec la chaîne de valeur des clients est fait.
- « Scope 3 » non cité, si le candidat montre que les déplacements des salariés relèvent des émissions indirectes des clients.
- Autres mesures justes : obtenir de l'éditeur la documentation de sa méthode ou un calcul conforme à la méthode commune ; former les conseillers à la saisie des données de durabilité dans le dossier ; donner aux clients un accès en ligne à leurs données au lieu d'un fichier. Quatre mesures suffisent, si chacune est justifiée par l'annexe.
- Mesures 1 et 2 réunies, si une quatrième mesure distincte est proposée.
- Autres indicateurs complets : part des dossiers des grands clients complets dès la réservation (cible 95 % fin 2028) ; nombre d'écarts signalés par les clients sur les fichiers livrés (cible zéro) ; axe client ou processus admis.

**Erreurs fréquentes**
- *Calcul des émissions d'un trajet ou d'un client* — non demandé : les chiffres de l'annexe sont des volumes à interpréter.
- *Assujettissement des clients ou du GIE discuté, ou champ de la CSRD recalculé* (`ET-17`) — juste : l'énoncé le donne ; la fiche commune proscrit tout calcul d'assujettissement.
- *CSRD réduite à un rapport annuel ; rôle de la DSI confondu avec celui de l'auditeur de durabilité des clients* (`ET-17`) — juste : la DSI organise la collecte et garantit la qualité ; l'auditeur vérifie.
- *Attentes des ESRS récitées sans lien avec les demandes de l'annexe* (`JUR-T01`, `ET-39`).
- *Durabilité traitée comme un ajout au reporting* — limite du programme : l'intégrer à la stratégie du SI.
- *Codes d'exigences ou points de données des ESRS cités* — ni demandés, ni utiles.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Directive (UE) 2022/2464 (CSRD), modifiée par les directives (UE) 2025/794 et 2026/470 | état de durabilité, chaîne de valeur, vérification | `csrd`, `csrd_omnibus` ; fiche commune § 1, § 3 et § 5 | en vigueur ; Omnibus I non transposé en France |
| Règlement délégué (UE) 2026/1563 (ESRS révisées) | double matérialité, normes transversales et thématiques, exercices ouverts à compter du 01/01/2027 | `esrs_2026` ; fiche commune § 2 | applicable le 01/01/2027 |
| GHG Protocol (édition révisée de 2004 ; Scope 3 Standard, 2011) | scopes 1, 2 et 3, déplacements professionnels | `ghg_protocol` ; F14 § 4 | en vigueur |
| Rôle du SI et de la DSI dans les données de durabilité | architecte de la collecte, garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |

---

### 3.2 – Le numérique responsable dans le réseau (2 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements » ; `4.3.c` « Gouvernance SI orientée RSE : inclusion, éthique, sobriété ». Limites : aucun calcul d'empreinte ; aucun chiffre de l'étude de l'ADEME et de l'Arcep ; aucune procédure de choix d'un prestataire.

**Annexes mobilisées** : annexe 3.2 (900 postes renouvelés tous les quatre ans, devenir des 230 postes remplacés en 2026, 120 postes de trois ans remplacés, écrans du centre d'assistance, 250 000 carnets imprimés, trois agences engagées, idée de centrale d'achat et de reconditionnement, objections), annexe 3.6 (loi REEN) et annexe 1.1 (38 agences indépendantes de 4 à 70 salariés, postes achetés par chaque agence, assemblée et conseil des membres).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Sobriété numérique (interroger d'abord le besoin) distinguée du Green IT (réduire l'empreinte du SI lui-même), sans réduire l'une ou l'autre à l'économie d'énergie, et appliquées au réseau | 0,5 |
| a-2 | Trois actions (cycle de vie des postes ; achats et reconditionnement mis en commun ; usages), chacune appuyée sur un constat chiffré de l'annexe | 0,5 |
| b-1 | Gouvernance adaptée à 38 sociétés indépendantes : instance, charte, engagements progressifs, rôle des agences engagées et réponse aux objections | 0,5 |
| b-2 | Un indicateur complet (formule, source, fréquence, cible, axe) suivi par cette gouvernance | 0,5 |

**Réponse attendue**

*3.2 a) – Sobriété, Green IT et trois actions pour le réseau*

**Définitions** (a-1) : le **Green IT** vise à réduire l'empreinte environnementale du système d'information lui-même : équipements, logiciels, hébergement et usages, par l'allongement de la durée de vie, les achats responsables, la réparation, le réemploi et le recyclage. La **sobriété numérique** commence plus tôt : elle interroge le **besoin** avant de chercher l'efficacité (faut-il imprimer, renouveler, laisser allumé ?) ; elle ne se réduit pas à une économie d'énergie (F14 § 3). Application : dans le réseau, le premier levier tient aux postes, car la fabrication des terminaux pèse lourd dans l'empreinte du numérique (F14 § 1, sans chiffre) ; or les 900 postes sont renouvelés tous les quatre ans sans reprise. La sobriété vise aussi les 250 000 carnets imprimés par habitude et les écrans allumés la nuit.

**Trois actions** (a-2) :

| Action | Contenu | Constat de l'annexe 3.2 |
|---|---|---|
| **Allonger le cycle de vie des postes** | durée d'usage portée de quatre à six ans, comme à Nantes ; réparer ou ajouter de la mémoire avant de remplacer ; exiger des outils communs et des éditeurs d'outils commerciaux qu'ils fonctionnent sur des postes anciens (lutte contre l'obsolescence logicielle, axe de la loi REEN) ; fin de vie tracée : réemploi, reconditionnement, recyclage par une filière agréée | renouvellement tous les quatre ans ; 120 postes de trois ans remplacés pour une mise à jour ; 130 postes stockés, 40 en déchetterie, devenir inconnu |
| **Mettre en commun les achats et le reconditionnement** | centrale portée par le GIE : catalogue commun de postes durables et réparables, part de postes reconditionnés, reprise des anciens postes ; inventaire commun ; adhésion volontaire et choix dans le catalogue, pour respecter la liberté des agences | 225 postes achetés par an auprès d'une vingtaine de fournisseurs ; petites agences sans informaticien ; proposition de l'agence de Nantes |
| **Rendre les usages sobres** | carnet de voyage envoyé par courriel par défaut, imprimé seulement à la demande du voyageur ; extinction ou mise en veille des 16 postes et de leurs écrans inoccupés la nuit au centre d'assistance ; charte d'usage et sensibilisation des 840 salariés, en s'appuyant sur l'expérience de Caen et de Lille | 250 000 carnets imprimés par habitude ; 20 postes à trois écrans allumés jour et nuit pour quatre conseillers de nuit ; aucune charte commune |

*3.2 b) – La gouvernance du numérique responsable du réseau*

**Gouvernance** (b-1) : le GIE ne peut rien imposer seul à 38 sociétés indépendantes ; il doit **faire adhérer** et **faciliter**.
- **Instance** : un **comité du numérique responsable** du réseau, animé par la DSI, qui réunit des dirigeants ou des référents des agences (dont celles de Nantes, Caen et Lille, et des petites agences), la responsable des achats et partenariats et l'équipe du support ; il propose les règles, suit les actions et rend compte chaque année au conseil des membres. La démarche fait partie de la gouvernance d'ensemble du SI commun et du plan « VÉLARDIS 2030 », et non d'un projet à part.
- **Charte** : une **charte commune du numérique responsable**, adoptée par l'assemblée des membres, qui fixe un socle d'engagements simples pour toutes les agences (durée d'usage minimale, reprise des anciens postes, carnets envoyés par courriel) et des engagements volontaires plus exigeants.
- **Engagements** : chaque agence choisit son niveau d'engagement et fait chaque année une auto-évaluation courte ; les trois agences engagées servent de pilotes et partagent leurs pratiques ; les services du GIE (centrale, reprise, supports de sensibilisation) rendent l'action facile pour une agence de quatre salariés. Réponse aux objections : la liberté de choix demeure dans le catalogue, et la charte ne demande pas de temps, puisque le GIE prend en charge les achats et la reprise.

**Indicateur** (b-2) :

| Nom | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Durée moyenne d'usage des postes du réseau | somme des durées d'usage des postes retirés dans l'année / nombre de postes retirés dans l'année | inventaire commun des postes tenu par la centrale du GIE, alimenté par les agences | annuelle, présentée au comité du numérique responsable puis au conseil des membres | six ans en 2030, contre environ quatre ans en 2026 | environnement |

**Réponses tolérées**
- Green IT présenté sous le nom de « numérique responsable », si la sobriété en est distinguée.
- Autres actions justes : imprimantes partagées et impression recto verso ; postes du siège gardés plus longtemps ; écoconception du site vitrine ou de l'outil en ligne (RGESN) citée en complément. Trois actions suffisent, si les trois domaines demandés sont couverts.
- Gouvernance confiée à une commission du conseil des membres, ou à un référent du numérique responsable dans chaque agence, si elle associe les agences et reste incitative.
- Autres indicateurs complets : part des postes achetés qui sont reconditionnés (cible 30 % en 2029) ; part des agences signataires de la charte (axe gouvernance) ; nombre de carnets imprimés par an (cible : division par cinq en 2029).

**Erreurs fréquentes**
- *Sobriété numérique réduite à une économie d'énergie ; sobriété et Green IT confondus* (`ET-12`).
- *Empreinte des postes réduite à leur consommation électrique* (`ET-38`) — juste : la fabrication pèse le plus ; allonger la durée de vie est le premier levier.
- *Chiffres de l'étude de l'ADEME et de l'Arcep cités, ou empreinte calculée* — non demandés, et à ne pas citer sans source datée.
- *Règles imposées par le GIE aux agences, sans adhésion ni facilitation* — inefficace avec des sociétés indépendantes (`JUR-T01`).
- *Actions génériques sans lien avec l'annexe* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Loi n° 2021-1485 du 15 novembre 2021 (REEN) | sensibilisation, limitation du renouvellement des terminaux, obsolescence logicielle, reconditionnement | `loi_reen` ; F14 § 2 | en vigueur |
| Green IT, sobriété numérique, actions par domaine | durée de vie, reconditionnement, achats, usages | F14 § 3 | notion de cours |
| Gouvernance du numérique responsable | comité, charte, intégration à la gouvernance du SI | F14 § 0 ; § 8, point 6 | notion de cours |

---

### 3.3 – Les risques de la plateforme commune (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » ; `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » ; `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. ». Limites : aucune analyse de sécurité technique détaillée ; aucune démarche de conformité formelle à une norme ; aucun assujettissement à déterminer ; le droit des données personnelles n'est mobilisé qu'en principe (la qualification du GIE et des agences au regard du RGPD relève de l'UE 1 et n'est pas demandée).

**Annexes mobilisées** : annexe 3.3 (panne du 17 mars 2026, rançongiciel d'Évreux, comptes de voyageurs détournés, connexion sans second facteur, 80 comptes de salariés partis dont 12 utilisés, 40 000 profils exportés dans 22 agences, questionnaires de 9 grands clients, absence d'analyse des risques et de plan de continuité, échelles), annexe 3.4 (remarque de la déléguée à la protection des données), annexe 3.6 (RGPD, ISO/IEC 27001:2022, ISO/IEC 27005:2022) et annexe 1.1 (plateforme commune, 180 000 profils, 45 grands clients).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Typologie des risques présentée et risque formulé comme un événement redouté (cause, événement, conséquence) | 0,5 |
| a-2 | Quatre risques, un par type, situés dans la plateforme commune et justifiés par l'annexe 3.3 | 0,5 |
| a-3 | Cotation cohérente avec les échelles et classement : la propagation d'une attaque et la violation des données des voyageurs en tête (3 × 3), puis la perte de grands clients (3 × 2) et la panne (2 × 2) | 0,5 |
| b-1 | Premier risque : option « réduire » justifiée et deux mesures adaptées | 0,5 |
| b-2 | Second risque : option justifiée et deux mesures adaptées | 0,5 |
| b-3 | Obligations du RGPD en cas de violation situées en principe et appliquées ; apport de l'ISO/IEC 27001:2022 au GIE, norme distinguée d'une solution | 0,5 |

**Réponse attendue**

*3.3 a) – Quatre risques, cotés et classés*

**Typologie** (a-1) : les risques liés aux systèmes d'information se classent en **cybermenaces** (attaques et malveillances, internes ou externes), **défaillances opérationnelles** (pannes, erreurs, défauts d'un prestataire), **risques réglementaires** (manquement à une obligation) et **risques métiers** (atteinte à l'activité, aux clients, à la réputation) (F12 § 0 et § 5). Un risque se formule comme un **événement redouté**, avec sa cause et sa conséquence, et non comme un constat : « 80 comptes de salariés partis » est une faiblesse, pas un risque.

**Quatre risques** (a-2, a-3) :

| Type | Événement redouté (cause → événement → conséquence) | Vraisemblance | Gravité | Niveau |
|---|---|---|---|---|
| **R1 – Cybermenace** | un courriel piégé, un mot de passe volé ou le compte d'un salarié parti permet à un attaquant d'entrer par le poste ou le compte d'une agence → un rançongiciel ou un vol de données atteint la plateforme commune → toutes les agences sont arrêtées plusieurs jours et les données des 180 000 voyageurs sont exposées | 3 : rançongiciel constaté à Évreux en 2026, et les causes demeurent (mot de passe seul, aucune exigence sur les postes, comptes de partis actifs) | 3 : toutes les agences arrêtées plus d'une journée, données de milliers de voyageurs | **9** |
| **R2 – Risque réglementaire** | des profils copiés hors de la plateforme ou un compte resté actif après un départ → les données personnelles de voyageurs (identité, numéro de passeport) sont divulguées ou consultées sans droit → violation de données au sens du RGPD, non détectée ou notifiée trop tard, et manquement à l'obligation de sécurité | 3 : faiblesse connue non corrigée (40 000 profils exportés dans 22 agences, 12 comptes de partis utilisés, dont un chez un concurrent) | 3 : données personnelles de milliers de voyageurs | **9** |
| **R3 – Défaillance opérationnelle** | une mise à jour ou une panne de l'éditeur ou de l'hébergeur → l'outil de réservation en ligne est indisponible → aucune agence ne réserve dans l'outil, faute de procédure de secours, et les ressaisies s'accumulent | 2 : constatée le 17 mars 2026, mais l'éditeur a depuis corrigé sa procédure de mise à jour | 2 : toutes les agences gênées une journée au plus (environ 4 000 réservations différées) | **4** |
| **R4 – Risque métier** | le GIE ne peut pas démontrer la sécurité de toutes les agences → des grands clients ne reconduisent pas leur contrat ou écartent le réseau de leurs consultations → perte de volume d'affaires | 3 : faiblesse connue non corrigée (aucune exigence de sécurité imposée aux membres ; 9 questionnaires sans réponse complète ; un client conditionne sa reconduction), même si aucun client n'est encore parti | 2 : perte de quelques grands clients (le client qui pose une condition pèse 2 % du volume d'affaires) | **6** |

**Classement** : R1 et R2 (niveau 9) sont à traiter en priorité, selon la règle de l'administratrice ; R4 (niveau 6) puis R3 (niveau 4) viennent ensuite. Les deux premiers sont d'ailleurs liés : les comptes restés actifs et les postes non maîtrisés des agences ouvrent la plateforme à une attaque comme à une fuite.

*3.3 b) – Traitement des deux risques les plus graves, RGPD et ISO/IEC 27001:2022*

**R1 – Propagation d'une attaque à la plateforme** (b-1) : **réduire** le risque. L'accepter est exclu (niveau 9, activité de toutes les agences en jeu) ; l'éviter supposerait de fermer la plateforme aux agences, qui en vivent ; le transférer à un assureur ne couvrirait qu'une partie des pertes et n'empêcherait pas l'arrêt (annexe 3.6, ISO/IEC 27005:2022).
- **Authentification à plusieurs facteurs** pour tous les accès des agences à l'outil en ligne et au mid-office, avec des droits limités au besoin de chaque salarié : un mot de passe volé ou hameçonné ne suffit plus.
- **Sauvegardes hors ligne de la plateforme et procédure de reprise éprouvée**, complétées par des exigences minimales pour tout poste qui se connecte (mises à jour, protection contre les logiciels malveillants, sauvegarde) : si une attaque passe, l'arrêt est court et les données sont restaurées.

**R2 – Violation des données des voyageurs** (b-2) : **réduire** le risque et **éviter** sa principale source en supprimant les copies inutiles.
- **Fin des exports complets de profils** : recenser et supprimer les copies des 22 agences ; l'accès aux profils se fait dans la plateforme ; un export reste possible pour un besoin justifié, sans numéro de passeport, limité et journalisé.
- **Cycle de vie des comptes** : chaque agence signale tout départ au GIE ; le compte est fermé le jour même ; les comptes inactifs sont suspendus automatiquement ; revue trimestrielle des comptes avec chaque agence. S'y ajoute une **procédure commune de gestion des violations** : signalement immédiat au GIE et à la déléguée à la protection des données, registre des violations, préparation des notifications.

**RGPD et ISO/IEC 27001:2022** (b-3) :
- **RGPD** (annexe 3.6 ; F15 § 6) : les données personnelles doivent être protégées par des mesures de sécurité adaptées au risque. Une **violation de données** est une atteinte à leur confidentialité, à leur intégrité ou à leur disponibilité : un rançongiciel qui chiffre des fichiers de clients en est une. Elle est **notifiée à l'autorité de contrôle** dans les meilleurs délais et, si possible, dans les 72 heures après en avoir pris connaissance, sauf absence de risque ; elle est **communiquée aux voyageurs** si le risque est élevé (le numéro de passeport l'est probablement) ; **toute violation est documentée**, même non notifiée. Application : la déléguée ne saurait aujourd'hui ni qui prévenir dans l'agence, ni comment tenir le délai ; la procédure commune, l'inventaire des copies et le registre rendent ces obligations tenables, quel que soit l'acteur qui doit notifier.
- **ISO/IEC 27001:2022** (annexe 3.6 ; F12 § 2) : c'est une **norme d'exigences** d'un système de management de la sécurité de l'information, et non une solution ni un logiciel. Elle apporte au GIE un cadre pour organiser la sécurité du réseau autour d'une **appréciation des risques commune** au GIE et aux agences, avec l'engagement de la direction, des rôles définis, des mesures choisies dans son annexe A (93 mesures, dont la gestion des accès, des fournisseurs et des sauvegardes) et une **amélioration continue**. Elle donne aussi une référence reconnue pour répondre aux questionnaires des grands clients, sans qu'une démarche formelle de conformité soit à engager ici.

**Réponses tolérées**
- Fraude aux comptes des voyageurs (120 comptes détournés) retenue comme cybermenace, ou comme risque métier (billets facturés aux clients), si elle est formulée comme un événement redouté et cotée avec les échelles.
- R3 coté 3 en vraisemblance (aucune procédure de secours commune) ou en gravité, s'il est justifié : il reste derrière R1 et R2.
- R4 coté 2 en vraisemblance (perte de clients non encore constatée), ou 3 en gravité si le candidat suppose le départ de plusieurs grands clients, à condition de le dire. S'il atteint ainsi 3 × 3, le candidat peut traiter R1 et R2 en justifiant son choix entre les trois risques de niveau 9.
- R2 traité par réduction seule ; transfert partiel par une assurance mentionné en complément.
- Autres mesures justes : sensibilisation au hameçonnage des 840 salariés des agences ; surveillance des connexions inhabituelles ; chiffrement des données des profils. Deux mesures par risque suffisent.
- EBIOS Risk Manager ou ISO/IEC 27005:2022 cités comme démarches d'analyse des risques, sans développement.

**Erreurs fréquentes**
- *Risques formulés comme des constats* (« comptes non désactivés ») plutôt que comme des événements redoutés (`JUR-T03`).
- *Norme, guide et solution confondus* (« installer l'ISO/IEC 27001 ») (`ET-01`, `JUR-S06`) ; *ISO/IEC 27001:2022 présentée comme une liste de contrôles techniques* (`ET-11`).
- *RGPD confondu avec NIS 2, ou délai de notification erroné* (`ET-10`) — juste : 72 heures, à l'autorité de contrôle, pour une violation présentant un risque.
- *Qualification du GIE et des agences au regard du RGPD, droits des personnes ou sanctions développés* — hors du périmètre de l'UE 5 (UE 1) et non demandés.
- *Démarche de conformité formelle à la norme, ou assujettissement à NIS 2, proposés* — hors programme ou hors sujet.
- *Mesures techniques détaillées ou essais techniques* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | sécurité, violation de données, notification en 72 heures, communication aux personnes, documentation | `rgpd` ; F15 § 6 | en vigueur |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information fondé sur les risques, annexe A, amélioration continue | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 | gestion des risques liés à la sécurité de l'information, options de traitement | `iso_27005_2022` ; F12 § 2 | en vigueur |
| Typologie des risques et menaces | cybermenaces, défaillances, risques réglementaires et métiers ; rançongiciel, hameçonnage | F12 § 0 et § 5 | notion de cours |

---

### 3.4 – Le socle de sécurité commun au GIE et à ses membres (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » ; `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques » ; `4.2.e` « Rôles et responsabilités des acteurs dans la gouvernance des systèmes critiques ». Limites : la mise en œuvre technique n'est pas exigée ; aucun réglage d'équipement ni aucun essai technique ; aucune démarche de conformité formelle à une norme ; aucune analyse juridique du règlement intérieur, des pouvoirs de l'administratrice ou de la responsabilité des membres.

**Annexes mobilisées** : annexe 3.4 (extraits du règlement intérieur, sécurité absente, ingénieur à mi-temps, témoignages de Mme QUINTAVEL, de M. ROUVELLIER, de M. BRASSENAY et de Mme FAUCHERAND, décision du conseil des membres), annexe 3.3 (incidents et faiblesses), annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27005:2022, guide d'hygiène) et annexe 1.1 (gouvernance du GIE, organigramme, agences de 4 à 70 salariés, postes et messageries propres à chaque agence).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Politique de sécurité fondée sur l'analyse des risques définie (objectifs CID et traçabilité, périmètre, principes, organisation, règles, contrôle ; mesures proportionnées aux risques) et appliquée au réseau, qui n'en a pas | 0,5 |
| a-2 | Deux premiers principes du socle, chacun justifié par un constat | 0,5 |
| a-3 | Deux autres principes, chacun justifié, socle proportionné à une agence de quatre salariés | 0,5 |
| b-1 | Rôles et responsabilités des acteurs demandés, cohérents avec l'annexe 1.1 et l'annexe 3.4 (responsable de la sécurité distinct de la production, déléguée distincte du responsable de la sécurité) | 0,5 |
| b-2 | Premier moyen de faire respecter le socle, adapté à des membres indépendants | 0,5 |
| b-3 | Second moyen, et réponse argumentée à Mme QUINTAVEL | 0,5 |

**Réponse attendue**

*3.4 a) – La politique de sécurité et les principes du socle commun*

**Définition** (a-1) : la politique de sécurité du système d'information est le document de référence, approuvé par la direction, qui fixe les **objectifs** de sécurité (confidentialité, intégrité, disponibilité et traçabilité), le **périmètre**, les **principes**, l'**organisation** et les responsabilités, les **règles** et le **dispositif de contrôle** ; elle se décline en procédures et en chartes (F12 § 1). Elle est **fondée sur l'analyse des risques** quand ses mesures découlent de risques identifiés et hiérarchisés (ISO/IEC 27005:2022), et non d'un catalogue appliqué partout ; elle s'améliore en continu (ISO/IEC 27001:2022). Application : le GIE et ses membres n'ont ni analyse des risques commune, ni règle de sécurité ; le socle commun est la partie de cette politique qui s'impose à tous, GIE et agences, et il découle des risques R1 et R2 de la question 3.3. Il doit rester « à la portée d'une agence de quatre salariés » : quelques règles simples, appuyées sur le guide d'hygiène de l'ANSSI, plutôt qu'un catalogue complet.

**Quatre principes du socle** (a-2, a-3) :

| Principe | Contenu | Constat qui le justifie |
|---|---|---|
| **1. Une responsabilité partagée sur un périmètre commun** (a-2) | le socle couvre tout ce qui touche la plateforme commune et les données des voyageurs, y compris chez les agences : postes qui s'y connectent, comptes, copies de données ; chaque agence reste maîtresse de ses moyens, mais répond du respect du socle | règlement intérieur muet sur la sécurité ; rançongiciel d'Évreux ; plateforme dont dépendent les 38 agences |
| **2. Des accès nominatifs, forts et retirés à temps** (a-2) | tout accès à la plateforme est personnel, protégé par une authentification à plusieurs facteurs, limité au besoin du salarié et fermé dès son départ, que l'agence signale le jour même | mot de passe seul ; 80 comptes de partis, dont 12 utilisés ; aucun interlocuteur désigné pour fermer un compte |
| **3. Les données des voyageurs restent dans la plateforme** (a-3) | pas de copie des profils hors des outils autorisés ; toute extraction est justifiée, limitée aux données nécessaires et tracée ; toute fuite est signalée sans délai | 40 000 profils exportés dans 22 agences, inconnus du registre ; délai de notification impossible à tenir |
| **4. Des exigences minimales et proportionnées pour les postes, soutenues par le GIE** (a-3) | mises à jour, protection contre les logiciels malveillants, sauvegarde hors ligne, sensibilisation au hameçonnage ; le GIE fournit les moyens communs (sauvegarde, supports de sensibilisation, conseils) aux agences sans informaticien | agence d'Évreux sans sauvegarde hors ligne ; « nous n'avons pas d'informaticien » ; socle voulu à la portée d'une agence de quatre salariés |

*3.4 b) – Les rôles et les moyens de faire respecter le socle*

**Rôles et responsabilités** (b-1) :

| Acteur | Rôle dans la sécurité du réseau |
|---|---|
| Administratrice, Mme ARBOUZAC | porte le socle et le propose au conseil des membres, qui le soumet à l'assemblée ; arbitre les moyens ; accepte les risques résiduels pour le GIE ; désigne le responsable de la sécurité ; dirige la gestion d'une crise touchant la plateforme ; rend compte au conseil |
| Vous, DSI | faites conduire l'analyse des risques commune ; élaborez le socle avec le responsable de la sécurité ; appliquez les mesures sur la plateforme (authentification, revue des comptes, journaux, sauvegardes, procédure de secours) ; fournissez aux agences les services communs ; suivez les indicateurs |
| Responsable de la sécurité du GIE, à désigner | rattaché à l'administratrice et distinct de l'exploitation, pour ne pas contrôler son propre travail (M. BRASSENAY partage aujourd'hui son temps entre les deux) ; tient l'analyse des risques ; anime le réseau des référents ; suit l'application du socle et les auto-évaluations ; gère les incidents ; conduit la sensibilisation et la veille |
| Dirigeants d'agences | responsables de la sécurité de leur agence (postes, comptes, messagerie) et du respect du socle ; désignent un référent ; signalent sans délai les départs et les incidents ; répondent à l'auto-évaluation annuelle |
| Référents sécurité des agences | interlocuteurs du responsable de la sécurité, sans être forcément informaticiens : signalent les départs, relaient les alertes et la sensibilisation, vérifient l'application des règles dans l'agence |
| Déléguée à la protection des données, Mme FAUCHERAND | informe, conseille et contrôle la conformité au RGPD des traitements des données des voyageurs ; fait tenir le registre, y compris des copies existantes ; tient le registre des violations et prépare les notifications avec les acteurs concernés ; elle n'est pas responsable de la sécurité, ce qui créerait un conflit d'intérêts |

**Deux moyens de faire respecter le socle** (b-2, b-3) :
- **Une règle commune adoptée par les membres eux-mêmes** (b-2) : le socle est proposé par le conseil des membres à l'assemblée de juin 2028 et adopté comme règle commune, à la majorité des deux tiers prévue par le règlement intérieur ; chaque agence signe un engagement et désigne son référent. La règle vient du collectif des 38 agences, et non du GIE seul.
- **Un accès à la plateforme subordonné au socle, et une vérification par auto-évaluation** (b-3) : le GIE applique sur ses propres systèmes ce qui dépend de lui (authentification à plusieurs facteurs obligatoire, comptes inactifs suspendus, extractions limitées) ; chaque agence remplit chaque année une auto-évaluation courte, dont la synthèse est présentée au conseil ; les agences en retard sont accompagnées, et une agence qui refuse les règles d'accès ne peut plus se connecter.

**Réponse à Mme QUINTAVEL** (b-3) : le GIE ne vient pas contrôler ses postes ; il protège la **plateforme commune**, dont son agence dépend autant que les autres. Une faiblesse chez un membre peut arrêter les 38 agences, comme l'a montré Évreux. Le socle est décidé par les membres, à la portée d'une agence de six salariés, et il ne lui coûte ni audit ni informaticien : l'auto-évaluation remplace le contrôle sur place, et les services du GIE fournissent les moyens. Il protège aussi ses propres clients, qui commencent à poser des questions de sécurité.

**Réponses tolérées**
- Autres principes justes : signalement sans délai de tout incident au GIE et gestion de crise commune ; procédure de secours commune en cas d'indisponibilité de l'outil en ligne ; sensibilisation obligatoire de tous les salariés. Quatre principes suffisent, s'ils sont justifiés.
- Responsable de la sécurité mutualisé avec d'autres réseaux ou recruté à mi-temps, si son indépendance vis-à-vis de l'exploitation est assurée.
- Conseil des membres et assemblée ajoutés aux acteurs.
- Autres moyens : catalogue de services de sécurité financés par les cotisations ; tableau de l'avancement des agences présenté au conseil ; clause de sécurité dans l'engagement d'adhésion. Deux moyens suffisent, s'ils respectent l'indépendance des membres.

**Erreurs fréquentes**
- *Politique de sécurité confondue avec une charte d'usage, ou réduite à une liste de mesures techniques* (`ET-27`, `JUR-S01`).
- *Responsable de la sécurité présenté comme un technicien, ou rattaché à l'exploitation qu'il contrôle* (`ET-15`).
- *Déléguée à la protection des données chargée de la sécurité* (`ET-29`).
- *Socle imposé par le GIE seul, contrôles sur place dans les agences* — contraire à l'indépendance des membres et à la décision du conseil.
- *Analyse juridique du règlement intérieur, des pouvoirs de l'administratrice ou de la responsabilité des membres* — hors du périmètre de l'UE 5.
- *Réglages d'équipements ou essais techniques* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 27001:2022 | politique de sécurité, engagement de la direction, rôles, amélioration continue | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27005:2022 | mesures découlant des risques identifiés et hiérarchisés | `iso_27005_2022` ; F12 § 2 | en vigueur |
| Guide d'hygiène informatique de l'ANSSI, version de 2017 | mesures de base : sensibilisation, comptes, authentification, mises à jour, sauvegardes | `guide_hygiene_anssi_2017` ; F12 § 2 | en vigueur |
| Politique de sécurité, CID et traçabilité, acteurs | objectifs, principes, organisation, responsable de la sécurité, déléguée à la protection des données | F12 § 1 ; F15 § 1 | notion de cours |

---

### 3.5 – La revue de la chaîne des données d'émissions (1,5 point)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes » ; `3.2.a` « Conduire des missions d'audit et de contrôle des systèmes d'information afin d'évaluer leur performance, leur conformité réglementaire et la qualité de leur gouvernance ». Limites : aucun essai technique ; ni échéancier, ni rapport de la revue ; la revue n'est ni un audit légal, ni la vérification des informations de durabilité des clients.

**Annexes mobilisées** : annexe 3.5 (demande du conseil, chaîne prévue pour l'exercice 2027, revue en janvier 2028, livraison en février 2028, auditeurs de durabilité des clients) et annexe 3.1 (sources des données, méthode de l'éditeur, 20 000 vols hors de l'outil, tableurs de trois agences, écarts relevés, corrections sans trace).

**Barème indicatif (1,5 pt)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Contrôle clé défini ; étapes de la revue (cadrage, cartographie du processus, évaluation des risques, contrôles clés et tests, restitution) appliquées à la chaîne des données d'émissions | 0,5 |
| a-2 | Premier contrôle clé : risque couvert et manière de le tester | 0,5 |
| a-3 | Second contrôle clé : risque couvert et manière de le tester | 0,5 |

**Réponse attendue**

**Contrôle clé et étapes de la revue** (a-1) : un **contrôle clé** est un contrôle dont le bon fonctionnement suffit à couvrir un risque important : s'il fait défaut, une erreur significative peut atteindre le fichier remis au client sans être détectée. La revue concentre ses tests sur ces contrôles, d'abord sur leur conception, puis sur leur fonctionnement effectif (notion de cours ; F10 § 1.2 pour la conception puis l'effectivité, § 2 pour la typologie des contrôles). Étapes :
1. **Cadrage** : objectif (s'assurer que les données d'émissions de l'exercice 2027 sont exhaustives, exactes et traçables avant la livraison de février 2028) ; périmètre (de la réservation au fichier de chacun des 45 grands clients) ; référentiel (méthode commune du GIE et demandes des clients) ; accès aux données et aux personnes.
2. **Cartographie du processus** : sources (outil en ligne, réservations hors de l'outil, mid-office, back-offices des 34 agences et des quatre autres, tableurs des trois agences pour le premier semestre), table des facteurs d'émission, calcul, production et envoi du fichier ; acteurs et points de passage d'un outil à l'autre.
3. **Évaluation des risques** à chaque étape : réservations oubliées (hors de l'outil, back-offices propres) ; données fausses ou manquantes (distance, classe, nuitées) ; facteurs erronés ou changés sans trace ; formules de tableur ; modifications non tracées.
4. **Contrôles clés et tests** : repérer les contrôles qui couvrent les risques les plus forts, puis les tester sur un échantillon.
5. **Restitution** : constats et recommandations au conseil des membres, avant la livraison.

**Premier contrôle clé : le rapprochement d'exhaustivité** (a-2) : avant chaque livraison, l'équipe de l'offre aux entreprises rapproche, par client et par mode, les réservations facturées dans les progiciels de back-office et les réservations présentes dans le fichier d'émissions, et chaque écart est expliqué et corrigé. Risque couvert : des réservations manquent, comme les 20 000 vols réservés hors de l'outil ou les 400 vols qu'a relevés le second client. Test : refaire le rapprochement pour quelques clients et quelques mois, y compris pour des agences qui gardent leur propre back-office ; vérifier que les écarts ont été analysés ; suivre quelques factures jusqu'au fichier, et quelques lignes du fichier jusqu'à leur dossier.

**Second contrôle clé : la gestion de la table des facteurs d'émission** (a-3) : une seule table, à la source documentée ; toute modification est approuvée par une seconde personne, datée et journalisée. Risque couvert : des facteurs changés sans trace ou différents d'une agence à l'autre, comme en mars 2026 et dans les tableurs des trois agences. Test : examiner le journal des modifications et les approbations de l'exercice ; vérifier, sur un échantillon de lignes, que le facteur appliqué est celui de la version en vigueur à la date du déplacement ; vérifier que les données du premier semestre issues des tableurs ont bien été reprises avec la table commune.

**Réponses tolérées**
- Autres contrôles clés justes : contrôle de complétude des dossiers au mid-office (dossier sans distance ni classe mis en file) ; contrôle des accès et des modifications manuelles du fichier avant envoi (piste d'audit) ; validation de chaque fichier par une seconde personne avant son envoi. Deux contrôles suffisent, s'ils sont reliés à un risque de l'annexe et assortis d'un test.
- Étapes regroupées autrement (prise de connaissance, analyse des risques, programme de travail, tests, restitution), si la cartographie, l'évaluation des risques et les contrôles clés y figurent.
- Remarque sur l'indépendance de Mme SORBELIN, salariée d'une agence membre, si elle reste brève : la question ne porte pas sur les conditions de la revue.

**Erreurs fréquentes**
- *Revue confondue avec l'audit légal des comptes ou avec la vérification des informations de durabilité des clients* (`ET-34`).
- *Contrôle interne et audit confondus* (F10 § 7) — juste : le rapprochement est un contrôle ; la revue évalue les contrôles.
- *Échéancier ou rapport de la revue rédigés* — non demandés (`JUR-T07`).
- *Contrôles cités sans le risque qu'ils couvrent ni la manière de les tester* (`JUR-T01`).
- *Essais techniques proposés* — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Démarche d'audit du SI | cadrage, prise de connaissance, analyse des risques, programme de travail, tests, restitution | F10 § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles applicatifs, rapprochements, contrôles préventifs et détectifs | F10 § 2 | notion de cours |
| Piste d'audit et traçabilité | rattachement de chaque donnée à sa source, corrections tracées | F10 § 3.2 | notion de cours |
