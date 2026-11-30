# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 58 — Dossier 1 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 alignement stratégique (§ 1, alignement et SAM ; § 6, tableau de bord SI), F02 gouvernance et référentiels (§ 1, norme, référentiel et solution ; § 2, gouvernance et management ; § 3, COBIT 2019 ; § 6, comitologie), F03 architecture et urbanisation (§ 1, couches ; § 2, cartographies), F04 ESN et contrats (§ 1, typologie des contrats ; § 3, niveaux de service ; § 4, clauses critiques ; § 6, risques de la relation), F09 performance du SI (§ 2, coûts directs, indirects et cachés ; § 3.1, TCO ; § 4, tableau de bord SI), F13 intelligence artificielle (§ 1, typologie ; § 2, usages et effets métiers ; § 3, risques ; § 4, gouvernance et charte ; § 5, AI Act et calendrier), glossaire, et `ue5/fiches/referentiels_dates.yaml` (vérifiés les 25 et 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 1.1 Les effets du marché sur le modèle des agences et les orientations du système d'information | `1.1.d` Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques ; `1.1.a` Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes | 3,5 |
| 1.2 La gouvernance du système d'information commun et le tableau de bord du conseil des membres | `1.2.a` Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité ; `1.2.e` Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG | 3 |
| 1.3 La cartographie du parcours et l'assistant d'IA générative | `1.3.b` Cartographie applicative et fonctionnelle des SI ; `1.3.d` Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA ; `1.3.e` Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers | 3,5 |
| 1.4 Le coût total de possession de l'assistant | `3.1.c` Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI ; `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2 |
| 1.5 Le contrat d'intégration de l'assistant avec l'ESN | `1.4.b` Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) ; `1.4.c` Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD | 2 |
| **Dossier 1 – Aligner le système d'information commun sur « VÉLARDIS 2030 » et préparer l'arrivée de l'IA générative chez les conseillers** |  | **14** |

Répartition indicative : connaissances (alignement stratégique, gouvernance du SI, IA générative et apprentissage automatique, coût total de possession, régie, forfait et centre de services) environ 2,5 points (items 1.1 b-1, 1.2 a-1, 1.3 b-1, 1.4 a-1 pour moitié, 1.5 a-1, et les définitions incluses dans les autres items) ; analyse des annexes et recommandations environ 11,5 points, soit environ 80 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 1.1 – Les effets du marché sur le modèle des agences et les orientations du système d'information (3,5 points)

**Référence au programme**
- §1.1 – Élaborer et aligner la stratégie des SI : `1.1.d` « Outils et méthodes de veille technologique et analyse de l'impact des nouvelles technologies sur les modèles économiques » ; `1.1.a` « Définir une stratégie des systèmes d'information alignée sur les objectifs métiers, en intégrant les opportunités offertes par les technologies émergentes ». Limites : « Ne pas confondre alignement stratégique et simple adéquation technique. » « Ne pas se limiter à une veille passive : intégrer l'analyse prospective dans l'évaluation des opportunités SI. »

**Annexes mobilisées** : annexes 1.2 (évolutions du marché, chiffres 2024-2026, clientes perdues et gagnées, témoignages), 1.1 (plan « VÉLARDIS 2030 », activité, budget, système d'information), 1.3 (parcours et gouvernance) et 1.5 (SAM).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Sources de revenus : frais de service en ligne en baisse (30 € à 26 €) et environ moitié moins élevés que ceux d'une réservation par un conseiller (50 €) ; la hausse de la part en ligne (60 % à 68 %, cible 85 %) fait baisser le revenu moyen par réservation alors que le volume progresse peu ; frais 32 M€ et commissions 26 M€ ; effet sur les cotisations qui financent le GIE | 0,5 |
| a-2 | Clients : 300 PME perdues vers les plateformes gratuites, gains chez les entreprises de 250 à 1 000 salariés et les grands clients (2 530 clientes à 2 400) ; la clientèle se déplace vers des entreprises qui paient pour le conseil, l'assistance et les données ; agences inégalement exposées (témoignages de Lille et de La Roche-sur-Yon) | 0,5 |
| a-3 | Rôle du conseiller : la réservation simple passe au voyageur et aux outils ; le conseiller devient le spécialiste des voyages complexes, des imprévus et de la correction des promesses erronées des assistants grand public ; l'IA générative est à la fois une menace (concurrence des assistants grand public) et une opportunité (assistant des conseillers) | 0,5 |
| a-4 | Dépendance aux compagnies : part des tarifs disponibles dans l'outil de 95 % à 75 %, supplément de 15 € par billet réservé par le système mondial de distribution, deux compagnies seulement reliées directement, ressaisies ; conclusion : d'une rémunération à la transaction vers une rémunération du service et du conseil | 0,5 |
| b-1 | Alignement stratégique défini (mise en cohérence permanente de la stratégie du SI et de celle de l'organisation, dans les deux sens), appuyé, le cas échéant, sur le SAM ; constat : le plan ne dit rien du SI, hormis l'assistant | 0,5 |
| b-2 | Deux orientations du SI commun, chacune justifiée par un objectif du plan et par un constat des annexes | 0,5 |
| b-3 | Troisième orientation, même exigence ; orientations formulées comme des choix de stratégie du SI au service du plan et de toutes les agences, et non comme des achats de logiciels | 0,5 |

**Réponse attendue**

*1.1 a) – Les effets du marché et des technologies sur le modèle économique des agences et du GIE*

Les quatre évolutions de l'annexe 1.2 touchent les trois ressorts du modèle des agences : ce qu'elles facturent, ce que fait le conseiller, et l'accès aux tarifs qu'elles revendent. Une analyse prospective, et non un simple relevé de nouveautés, conduit à en tirer les conséquences pour le GIE, qui vit des cotisations des agences.

**Les sources de revenus** (0,5 pt) :
- le chiffre d'affaires cumulé des agences (58 M€) repose sur les frais de service (environ 32 M€) et sur les commissions (environ 26 M€) ;
- une réservation faite en ligne rapporte 26 € de frais de service en 2026, contre 30 € en 2024, soit **environ la moitié** des 50 € d'une réservation faite par un conseiller ; la baisse s'explique vraisemblablement par la concurrence des plateformes gratuites ;
- le plan pousse la part en ligne de 68 % à 85 % : chaque réservation qui passe du conseiller à l'outil fait baisser le revenu moyen par réservation, alors que le nombre de réservations ne progresse que lentement (900 000 en 2024, 950 000 en 2026). Les agences doivent donc compenser par la valeur du conseil et des services (assistance, données) ;
- pour le GIE, financé à 10 M€ par les cotisations et à 3 M€ par les commissions hôtelières, la pression sur les revenus des agences se reporte sur les cotisations : c'est la crainte exprimée par le dirigeant de La Roche-sur-Yon.

**Les clients** (0,5 pt) :
- de la fin de 2024 à la fin de 2026, le GIE passe de 2 530 à 2 400 entreprises clientes : 320 perdues, 190 gagnées ;
- les pertes sont des PME (300), parties presque toutes vers des plateformes gratuites ; les gains se font chez les entreprises de 250 à 1 000 salariés (de 340 à 355) et chez les grands clients (de 40 à 45), qui citent l'assistance jour et nuit, le conseil et les données sur les déplacements ;
- le portefeuille se déplace vers des clients exigeants, qui paient pour un service et non pour une réservation ; les agences qui servent surtout des PME sont les plus exposées, d'où des intérêts divergents entre membres (témoignages de Lille et de La Roche-sur-Yon).

**Le rôle du conseiller** (0,5 pt) :
- la réservation simple passe au voyageur (outil en ligne, assistants grand public) ;
- le conseiller se concentre sur les voyages complexes (plusieurs pays, groupes, salons) et sur les imprévus (grève, annulation, voyageur bloqué), là où les clients veulent encore un humain ;
- il doit aussi corriger ce que produisent les assistants grand public : la conseillère de Rennes reçoit des clients à qui « un assistant … a promis un prix qui n'existe pas » ;
- l'IA générative est donc à double tranchant : concurrente quand elle compose le voyage à la place de l'agence, outil du conseiller si le GIE la met à son service (deuxième objectif du plan).

**La dépendance aux compagnies aériennes** (0,5 pt) :
- la part des tarifs aériens disponibles dans l'outil commun est passée de 95 % à 75 % en deux ans : un quart des tarifs, souvent les moins chers, échappe à l'outil, ce qui affaiblit l'argument du canal en ligne et oblige les conseillers à réserver sur le site de la compagnie puis à ressaisir ;
- deux compagnies facturent un supplément de 15 € par billet réservé par le système mondial de distribution, dont l'accès coûte déjà 1,1 M€ par an au GIE ;
- seules deux compagnies sont reliées directement à l'outil : le GIE dépend de la politique de distribution de chacune.

**Conclusion** : le modèle des agences passe d'une rémunération à la transaction à une rémunération du service et du conseil ; le SI commun doit à la fois rendre le canal en ligne complet et compétitif, et outiller le conseiller pour ce qui reste humain.

*1.1 b) – L'alignement stratégique et trois orientations du SI commun*

L'**alignement stratégique** est la mise en cohérence permanente de la stratégie du SI avec la stratégie de l'organisation. Selon le modèle SAM de Henderson et Venkatraman (1993, annexe 1.5), il combine l'ajustement entre les choix externes (position sur le marché) et l'organisation interne, et l'intégration entre le domaine métier et le domaine des technologies ; il joue dans les deux sens, la technologie pouvant ouvrir des choix nouveaux (ici l'IA générative). Chez VÉLARDIS, le plan « VÉLARDIS 2030 » ne dit rien du SI, hormis l'assistant : l'alignement reste à construire (0,5 pt).

**Trois orientations du SI commun** (0,5 pt pour deux, 0,5 pt pour la troisième) :

| Orientation | Objectif du plan servi | Constats des annexes |
|---|---|---|
| **1. Faire de l'outil en ligne commun un canal complet et compétitif**, qui donne au voyageur les tarifs du marché, y compris ceux des compagnies qui vendent en direct, et lui permet de modifier son voyage seul | premier objectif : 85 % des réservations dans l'outil en 2030 | 75 % seulement des tarifs aériens disponibles ; supplément de 15 € ; réservations hors outil ressaisies ; 300 PME parties vers des plateformes gratuites |
| **2. Outiller le conseiller pour le conseil et l'imprévu** : assistant d'IA générative intégré au mid-office, dossier complet du voyageur partagé avec le centre d'assistance, files de traitement allégées | deuxième objectif : libérer les conseillers des tâches répétitives | 30 % des dossiers en file traitée à la main ; proposition préparée en 8 minutes au lieu de 20 pendant l'essai ; clients qui veulent un conseiller pour les voyages complexes |
| **3. Construire un SI commun unifié et gouverné, au service de toutes les agences** : un seul référentiel des voyageurs, un parcours sans rupture jusqu'au reporting, des décisions d'évolution partagées | troisième objectif (données fiables pour les grands clients) et quatrième (protection des données des 180 000 voyageurs) | 40 000 profils en double ; rapport trimestriel en tableur, six semaines après le trimestre et sans quatre agences ; évolutions obtenues par les plus grandes agences |

Ces orientations disent ce que le SI doit permettre aux agences de faire face au marché, avant tout choix de logiciel ; elles servent les petites comme les grandes agences.

**Réponses tolérées**
- Analyse conduite avec la chaîne de valeur (Porter, 1985), si elle reste appliquée aux agences et au GIE.
- Orientation centrée sur les données des grands clients (troisième objectif) ou sur la protection de la plateforme (quatrième objectif), si elle est justifiée par un constat.
- Perspective d'alignement du SAM nommée (potentiel concurrentiel pour l'IA, exécution de la stratégie pour l'outil en ligne), si elle est appliquée au cas.
- Lecture qui voit dans la hausse de la part en ligne un gain de productivité pour les agences, si la baisse du revenu par réservation est aussi relevée.

**Erreurs fréquentes**
- *Effets décrits sans les chiffres de l'annexe 1.2* (`JUR-T08` lire et exploiter toutes les annexes ; `JUR-T03` analyser, ne pas décrire) — l'écart de 26 € à 50 €, la chute de 95 % à 75 % et les 300 PME perdues sont les arguments centraux.
- *Alignement réduit à l'achat d'un assistant d'IA ou d'un nouvel outil de réservation* (ET-06 ; `JUR-G02` alignement réduit à un choix technique) — l'orientation dit ce que le SI doit permettre, au service du plan.
- *Veille passive : liste de technologies sans effet sur le modèle des agences* (limite du programme 1.1 ; `JUR-T01` contextualiser chaque notion).
- *Analyse des règles de vente des compagnies ou des droits des passagers* (`JUR-T07` répondre à la seule question posée) — l'énoncé donne la vente directe et les suppléments comme des faits commerciaux ; aucun droit du tourisme ni des transports n'est attendu.
- *Orientations chiffrées ou classées en portefeuille de projets* (`JUR-T07`) — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle d'alignement stratégique (SAM), Henderson et Venkatraman, 1993 | ajustement stratégique et intégration fonctionnelle ; alignement dans les deux sens | `henderson_venkatraman_1993` ; F01 § 1 | modèle théorique |
| Chaîne de valeur, Porter, 1985 (réponse tolérée) | grille d'analyse des activités | `porter_chaine_valeur_1985` ; F01 § 2 | modèle théorique |

---

### 1.2 – La gouvernance du système d'information commun et le tableau de bord du conseil des membres (3 points)

**Référence au programme**
- §1.2 – Concevoir et piloter la gouvernance des SI : `1.2.a` « Mettre en œuvre une gouvernance des systèmes d'information intégrant les parties prenantes clés, des indicateurs de performance et des critères de durabilité » ; `1.2.e` « Construction et pilotage de tableaux de bord SI intégrant des dimensions ESG (environnementales, sociales, de gouvernance) ». Limite : « Le pilotage ESG est à comprendre dans une logique d'indicateurs intégrés, non isolés. »

**Annexes mobilisées** : annexes 1.3 (gouvernance du SI commun, parcours), 1.1 (gouvernance du GIE, organigramme, budget, plan) et 1.5 (COBIT 2019, IT Balanced Scorecard).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gouvernance du SI définie (évaluer, diriger, surveiller ; distincte du management), référence à COBIT 2019 ; diagnostic : aucune règle, demandes captées par les plus grandes agences, conseil des membres sans indicateur | 0,5 |
| a-2 | Instances et rôles : conseil des membres (orientations, enveloppe, arbitrages ultimes), instance des évolutions représentant les agences de toutes tailles, administratrice, DSI (guichet unique, instruction, avancement), référents des agences, autres responsables du GIE | 0,5 |
| a-3 | Règle d'arbitrage explicite (critères tirés du plan, nombre d'agences et de réservations bénéficiaires, risques, capacité) et traitement des demandes propres à une agence ; application aux deux projets de 2026 | 0,5 |
| b-1 | Structure du tableau de bord : quatre axes adaptés de l'IT Balanced Scorecard, dont un axe ESG, chaque axe relié à un objectif du plan ; destinataire et rythme (conseil des membres) | 0,5 |
| b-2 | Deux indicateurs complets (formule, source, fréquence, cible, objectif du plan servi) | 0,5 |
| b-3 | Deux autres indicateurs complets, dont l'indicateur ESG, intégré au tableau et non isolé | 0,5 |

**Réponse attendue**

*1.2 a) – Une gouvernance du SI commun qui associe les membres*

La **gouvernance du SI** est le système par lequel l'organe de direction évalue les besoins et les options, oriente les décisions et surveille la performance et la conformité du SI, au service de la stratégie ; le management, lui, planifie et exécute dans ce cadre. COBIT 2019 (annexe 1.5) structure cette distinction (domaine « évaluer, diriger, surveiller »). Chez VÉLARDIS, la gouvernance n'existe pas : les demandes arrivent par courriel « à la personne qu'elle connaît », 60 sur 240 sont réalisées, dont 40 (les deux tiers) pour les six plus grandes agences, contre 3 sur 25 pour les 20 plus petites ; le conseil des membres approuve une liste de dépenses sans indicateur ; deux projets ont été lancés pour une seule agence (0,5 pt).

**Instances et rôles** (0,5 pt) :

| Instance ou acteur | Composition | Rôle | Rythme |
|---|---|---|---|
| **Conseil des membres**, en formation « système d'information » | neuf dirigeants élus, président M. LANDROVAL ; administratrice ; vous | valide les orientations du SI (question 1.1 b) et l'enveloppe annuelle des évolutions ; reçoit le tableau de bord (question 1.2 b) ; tranche les arbitrages que l'instance des évolutions n'a pas pu rendre | deux fois par an |
| **Comité des évolutions du SI** | six dirigeants ou référents d'agences désignés par le conseil (deux grandes, deux moyennes, deux petites agences), renouvelés par moitié chaque année ; vous ; Mme CARVIGNY (offre aux entreprises) ; M. TALMONIER (centre d'assistance) ; Mme FAUCHERAND invitée pour les données des voyageurs | examine toutes les demandes instruites, les classe selon la règle d'arbitrage, publie ses décisions à toutes les agences | mensuel |
| **Administratrice**, Mme ARBOUZAC | — | porte les orientations devant le conseil, arbitre en cas de désaccord au sein du comité, veille à l'équité entre agences | — |
| **DSI** | vous et vos équipes | guichet unique des demandes (formulaire commun, plus de courriels directs), instruction (bénéfices, agences concernées, ordre de grandeur de charge), réalisation, suivi de l'avancement | continu |
| **Référents SI des agences** | un par agence | expriment et regroupent les demandes de leur agence, relaient les décisions | — |

**Règle d'arbitrage** (0,5 pt) : chaque demande est classée selon des critères publiés : contribution à un objectif du plan « VÉLARDIS 2030 » ; nombre d'agences et part des réservations qui en bénéficient ; risque ou obligation qu'elle traite (sécurité, données des voyageurs) ; effet sur les conditions de travail des conseillers et sobriété de l'évolution (critère de durabilité : on préfère faire évoluer ce qui existe plutôt qu'ajouter un outil) ; charge au regard de la capacité de la DSI. Une part de la capacité annuelle est réservée aux demandes portées par plusieurs petites agences. Une évolution qui ne sert qu'une agence n'est réalisée que si elle peut être rendue utile à toutes, ou si l'agence la prend en charge hors de l'enveloppe commune, après décision du comité ; elle ne passe jamais avant une évolution commune.

**Application aux deux projets de 2026** :
- le **connecteur vers l'outil commercial d'une agence** (150 k€) serait passé devant le comité ; il aurait pu devenir un connecteur commun, ouvert à toutes les agences, ce qui traite aussi les profils de voyageurs en double (annexe 1.3) ;
- le **portail de reporting réservé aux clients d'une agence** (100 k€) aurait été versé dans un reporting commun à tous les grands clients, qui sert le troisième objectif du plan ;
- dans les deux cas, toutes les agences auraient connu la décision par sa publication, et non par le compte rendu de l'assemblée.

*1.2 b) – Le tableau de bord du SI présenté au conseil des membres*

Le tableau de bord s'inspire de l'IT Balanced Scorecard de Van Grembergen (2001, annexe 1.5) : quelques indicateurs équilibrés, chacun relié à un objectif du plan, présentés au conseil des membres deux fois par an, au lieu d'une liste de dépenses. Les quatre axes retenus : contribution financière, clients et membres, processus, ESG (0,5 pt). L'indicateur ESG est intégré au tableau, au même titre que les autres, et relié au deuxième objectif du plan.

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Objectif du plan servi |
|---|---|---|---|---|---|---|
| Financier | Part des dépenses du SI consacrées aux orientations du plan | dépenses du SI rattachées à une orientation du plan / dépenses totales du SI du GIE × 100 | suivi des dépenses de la DSI rapproché de la comptabilité du GIE | semestrielle | au moins 30 % en 2028 (part non mesurée en 2026) | tous : rend visible l'effort d'alignement des 7 M€ |
| Clients et membres | Part des réservations faites dans l'outil en ligne commun | réservations faites par les voyageurs dans l'outil / réservations totales × 100 | statistiques de l'outil de réservation et du mid-office | mensuelle | 85 % en 2030 (68 % en 2026), étape à 75 % en 2028 | premier objectif |
| Processus | Part des dossiers traités sans intervention manuelle au mid-office | dossiers sortis du mid-office sans passer par une file manuelle / dossiers contrôlés × 100 | journal des files du mid-office | mensuelle | au moins 85 % en 2029 (70 % en 2026) | deuxième objectif |
| ESG (social) | Part des conseillers formés à l'usage de l'assistant avant d'y accéder | conseillers formés et signataires de la charte / conseillers disposant d'un accès × 100 | registre des formations de la DSI et des référents ; liste des accès | trimestrielle | 100 % à chaque ouverture dans une agence | deuxième objectif ; maîtrise de l'IA (annexe 1.5) |

Deux indicateurs complets valent 0,5 pt ; les deux autres, dont l'indicateur ESG, 0,5 pt.

**Réponses tolérées**
- Instance des évolutions appelée « comité de pilotage du SI » ou « commission SI des membres », si elle représente les agences de toutes tailles et rend des décisions publiées.
- Règle d'arbitrage par notation des demandes (grille de quelques critères) ou par enveloppes réparties entre catégories d'agences, si elle est explicite et équitable.
- Référence à ISO/IEC 38500 (édition 2024) pour les principes de gouvernance, en principe.
- Axe « apprentissage » à la place de l'axe processus, si l'indicateur est relié au plan ; indicateur ESG de gouvernance (part des demandes d'évolution décidées par le comité selon la règle publiée, part des agences représentées dans les décisions de l'année), complet et relié au plan.
- Indicateur de satisfaction des agences (enquête semestrielle), complet.

**Erreurs fréquentes**
- *Gouvernance confondue avec l'organisation de la DSI ou réduite à un outil de tickets* (`JUR-G06` vocabulaire précis de la gouvernance) — la gouvernance dit qui décide, selon quels critères, et comment on surveille.
- *Instances sans les acteurs du cas* (`JUR-T01`) — le conseil des membres, les agences de toutes tailles, l'administratrice et la DSI doivent apparaître.
- *Analyse des pouvoirs juridiques du conseil ou de l'administratrice* (`JUR-T07`) — aucun droit des GIE n'est attendu.
- *Indicateurs sans formule, source, fréquence ou cible, ou indicateur ESG isolé, sans lien avec le plan* (ET-18 ; `JUR-A02` justifier chaque indicateur) — limite du programme 1.2.
- *Indicateur ESG tiré des émissions des voyages des clients* (`JUR-T07`) — ce dossier ne les traite pas ; l'axe ESG porte sur le SI commun et ses usages.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| COBIT 2019, ISACA | gouvernance (évaluer, diriger, surveiller) distincte du management ; référentiel, ni norme ni logiciel | `cobit_2019` ; F02 § 2 et § 3 | en vigueur |
| ISO/IEC 38500, édition 2024 (réponse tolérée) | principes de gouvernance des technologies de l'information | `iso_38500_2024` ; F02 § 4 | en vigueur |
| IT Balanced Scorecard, Van Grembergen, 2001 | axes équilibrés du tableau de bord du SI | `van_grembergen_it_bsc` ; F01 § 6 ; F09 § 4 | modèle théorique |
| Comitologie du SI | comité stratégique, comité d'arbitrage | F02 § 6 | notion de cours |

---

### 1.3 – La cartographie du parcours et l'assistant d'IA générative (3,5 points)

**Référence au programme**
- §1.3 – Diagnostiquer et piloter l'évolution des architectures et de l'urbanisation des systèmes d'information : `1.3.b` « Cartographie applicative et fonctionnelle des SI » ; `1.3.d` « Fonctionnement et usages des technologies émergentes : blockchain, registres distribués, IA, … » ; `1.3.e` « Impacts organisationnels, juridiques et comptables des nouvelles architectures sur la transformation des métiers ». Limite : « L'usage de l'IA doit notamment être analysé dans ses effets métiers et non uniquement comme outil technique. »

**Annexes mobilisées** : annexes 1.3 (parcours d'une réservation), 1.1 (système d'information), 1.4 (usages, essai, intégration) et 1.5 (AI Act, RGPD).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Cartographie lisible et légendée, en couches (métier : les cinq étapes et leurs acteurs ; fonctionnelle : fonctions du SI ; applicative : applications des annexes 1.1 et 1.3 et flux), définie en une phrase | 0,5 |
| a-2 | Trois zones de rupture repérées sur la cartographie, chacune avec sa conséquence pour les agences ou les clients | 0,5 |
| b-1 | IA générative définie et distinguée de l'apprentissage automatique, appliquée à l'assistant | 0,5 |
| b-2 | Deux opportunités et deux limites, chacune appuyée sur l'annexe 1.4 ; valorisé : écart relevé entre le temps gagné déclaré (5 heures) et le temps mesuré (moins d'une heure par conseiller et par semaine) | 0,5 |
| b-3 | Trois règles de gouvernance de l'usage, chacune en réponse à un constat de l'essai ; AI Act situé en principe (GIE utilisateur, maîtrise de l'IA, transparence, usage hors des cas à haut risque cités) | 0,5 |
| c-1 | Effets sur les tâches et les compétences du conseiller | 0,5 |
| c-2 | Responsabilité en cas d'erreur (le conseiller valide et en répond devant son agence ; l'agence répond devant son client ; l'agence et le GIE organisent le contrôle) et accompagnement des craintes | 0,5 |

**Réponse attendue**

*1.3 a) – La cartographie du parcours et trois zones de rupture*

Une **cartographie** représente le SI en couches reliées : la couche métier (processus, acteurs), la couche fonctionnelle (fonctions et informations, indépendamment des logiciels) et la couche applicative (applications et flux) ; elle sert à repérer les ressaisies, les doublons et les ruptures (0,5 pt, avec le schéma).

| Couche | 1. Demande | 2. Réservation | 3. Contrôle | 4. Facturation | 5. Reporting |
|---|---|---|---|---|---|
| **Métier** (acteurs) | voyageur ; conseiller de l'agence | voyageur ou conseiller | équipe du mid-office ; conseiller ; responsable du voyageur (accord) | agence | équipe de l'offre aux entreprises ; grand client |
| **Fonctionnelle** | recevoir la demande ; connaître le voyageur (profil) | rechercher les tarifs ; réserver ; émettre | contrôler le dossier ; appliquer la politique voyage ; traiter les anomalies | facturer le client ; suivre les commissions | consolider les voyages ; produire le rapport du client |
| **Applicative** | outil de réservation en ligne (profils) ; outils commerciaux et messageries des agences (autres profils) | outil de réservation en ligne → système mondial de distribution, interfaces directes, hôtels du programme ; sites des compagnies non reliées | mid-office (files de traitement) | progiciel de back-office du GIE (34 agences) ; progiciels propres (4 agences) | extractions en tableur |
| **Flux** | courriel ou téléphone → saisie dans l'outil commercial **(R3)** | site d'une compagnie → ressaisie dans l'outil **(R1)** | 30 % des dossiers en file manuelle **(R1)** | fichier du soir → ressaisie partielle **(R2)** | extraction trimestrielle → tableur **(R2)** |

Légende : → flux automatisé ; **(R)** zone de rupture.

**Trois zones de rupture** (0,5 pt) :
- **R1 – Entre la réservation et le contrôle** : les tarifs absents de l'outil obligent le conseiller à réserver sur le site de la compagnie puis à ressaisir ; au mid-office, 30 % des dossiers, soit environ 285 000 en 2026 (un dossier par réservation), tombent dans une file traitée à la main. Conséquence : du temps de conseiller perdu, des délais et des erreurs pour le voyageur, et un objectif de 85 % en ligne plus difficile à tenir.
- **R2 – Entre la facturation et le reporting** : quatre agences reçoivent chaque soir un fichier qu'elles ressaisissent, et le reporting se fait par extraction trimestrielle en tableur. Conséquence : des grands clients qui reçoivent leur rapport environ six semaines après le trimestre, sans les réservations de quatre agences, alors que le troisième objectif du plan exige des données fiables.
- **R3 – Entre la demande et le profil du voyageur** : environ 40 000 profils existent à la fois dans l'outil en ligne et dans les outils commerciaux des agences, avec des différences. Conséquence : des préférences ou des cartes de fidélité mal appliquées, et des données de voyageurs dispersées, plus difficiles à protéger (quatrième objectif).

La solution technique de ces ruptures n'est pas demandée.

*1.3 b) – L'assistant d'IA générative : opportunités, limites, gouvernance et AI Act*

L'**IA générative** désigne des modèles pré-entraînés sur de très grands corpus, qui produisent un contenu nouveau (texte, image, code) en réponse à une instruction en langage naturel ; ce contenu est plausible, mais non garanti exact. Elle se distingue de l'**apprentissage automatique** au sens courant, qui apprend à partir de données pour prédire ou classer (un score, une catégorie) et dont l'erreur se mesure ; toutes deux reposent sur l'apprentissage statistique, l'IA générative en étant une sous-famille. L'assistant des conseillers rédige des propositions, des réponses et des résumés : c'est de l'IA générative, alimentée par les dossiers et les politiques voyage du mid-office (0,5 pt).

**Deux opportunités et deux limites** (0,5 pt) :

| | Constat de l'annexe 1.4 | Ce que cela signifie pour le GIE |
|---|---|---|
| **Opportunité 1 : du temps rendu au conseil** | proposition préparée en 8 minutes au lieu de 20 ; environ 5 heures gagnées par conseiller et par semaine selon les intéressés, mais les données mesurées n'en confirment qu'une petite partie : 2 000 propositions × 12 minutes ≈ 400 heures pour 40 conseillers pendant environ 13 semaines, moins d'une heure par conseiller et par semaine ; les 5 heures sont une perception à mesurer | les conseillers peuvent se consacrer aux voyages complexes et aux imprévus, ce que les clients paient (question 1.1) |
| **Opportunité 2 : une réponse plus rapide en urgence** | résumé d'un dossier pour le centre d'assistance en 2 minutes au lieu de 10 | le service jour et nuit, cité par les entreprises gagnées, devient plus réactif |
| **Limite 1 : des contenus faux mais plausibles** | un tarif inventé ; une règle de politique voyage mal appliquée, envoyée sans relecture | risque commercial (prix non tenu) et risque pour le client (dépense hors politique) ; la valeur du conseiller tient justement à la fiabilité |
| **Limite 2 : la confidentialité des données des voyageurs** | noms, passeports et itinéraires de 15 voyageurs collés dans un assistant grand public, hors contrat | perte de maîtrise de données personnelles et de tarifs négociés ; atteinte à la confiance des clients |

**Trois règles de gouvernance de l'usage** (0,5 pt, avec l'AI Act) :
1. **Aucun contenu produit par l'assistant ne part sans relecture du conseiller**, et aucun tarif ne vient de l'assistant : les prix sont toujours repris de l'outil de réservation. Réponse au tarif inventé et à la règle mal appliquée envoyée sans relecture.
2. **Une charte d'usage commune à toutes les agences** : seul l'assistant contractualisé par le GIE est autorisé ; il est interdit de saisir des données de voyageurs dans un outil grand public ; l'incident est signalé à la DSI et à la déléguée à la protection des données. Réponse aux données collées dans un assistant gratuit et à l'absence de règle pendant l'essai.
3. **Un dispositif de pilotage de l'assistant** : un référent IA à la DSI, un comité d'usage avec des référents d'agences et la déléguée à la protection des données, un journal des demandes, une revue mensuelle des erreurs signalées, et la formation de chaque conseiller avant son accès. Réponse au fait que « chaque agence a fait comme elle l'entendait ».

**L'AI Act, en principe** (annexe 1.5) : le règlement (UE) 2024/1689, modifié par le règlement (UE) 2026/1744, suit une approche par les risques. Le GIE et les agences utilisent un système d'IA fourni par un éditeur. Depuis le 2 février 2025, ils doivent assurer à leur personnel un niveau suffisant de maîtrise de l'IA : c'est la formation de la règle 3. Depuis le 2 août 2026, des obligations de transparence s'appliquent : si un voyageur échangeait un jour directement avec l'assistant, il faudrait l'en informer. Les usages prévus ne figurent pas parmi les usages à haut risque cités par l'annexe (recrutement, évaluation des salariés, solvabilité), dont les règles ne s'appliqueront qu'à compter du 2 décembre 2027 ; l'assistant ne doit pas servir à évaluer les conseillers, usage qui relèverait des cas à haut risque cités par l'annexe (évaluation des salariés). Aucune qualification plus poussée n'est attendue.

*1.3 c) – Les effets sur le métier de conseiller voyage*

**Tâches et compétences** (0,5 pt) :
- les tâches répétitives (rédiger une proposition, répondre à une question sur la politique voyage, préparer une modification, résumer un dossier) sont préparées par l'assistant ; le conseiller relit, corrige et décide ;
- le temps libéré va aux voyages complexes, aux imprévus et à la relation avec les clients, ce que les entreprises attendent (annexe 1.2) ;
- les compétences évoluent : savoir formuler une demande à l'assistant, vérifier un contenu plausible mais faux, connaître les politiques voyage pour repérer une règle mal appliquée, garder le réflexe de confidentialité ; l'expertise du métier (tarifs, itinéraires, imprévus) devient plus nécessaire, pas moins ;
- risque de perte de savoir-faire si les conseillers se reposent sur l'outil sans comprendre.

**Responsabilité en cas d'erreur** (0,5 pt) :
- l'assistant ne décide pas : le conseiller qui valide et envoie la proposition en est responsable dans son travail, devant son agence ; c'est l'agence qui répond devant son client et le voyageur. L'erreur de classe affaires de l'essai engage l'agence, ni l'outil ni l'éditeur ;
- le GIE, qui choisit, intègre et paramètre l'assistant, répond devant les agences de la qualité du dispositif (règles, formation, journal, contrat avec l'éditeur et l'ESN) ;
- la relecture doit être réelle : un objectif de rendement qui supprime le temps de relecture déplace le risque sur le conseiller ;
- les craintes exprimées (quatre conseillers sur 40 craignent pour leur emploi ; dirigeant de La Roche-sur-Yon) appellent une explication claire : l'assistant soutient le conseiller, il ne le remplace pas ; trois conseillers sur quatre veulent continuer.

**Réponses tolérées**
- Cartographie en couloirs (un couloir par acteur) ou en blocs, si les couches fonctionnelle et applicative apparaissent et si les ruptures sont placées ; couche technique (hébergement au siège et dans le nuage) ajoutée en principe.
- Rupture située sur les sites des compagnies non reliées, ou sur les messageries des agences, si elle est appuyée sur l'annexe et assortie d'une conséquence.
- Opportunité tirée de la réponse aux questions sur la politique voyage ; limite tirée de la dépendance à l'éditeur (prix revu chaque année) ou de la consommation d'énergie, si elle est reliée au cas.
- Référence à ISO/IEC 42001:2023 (système de management de l'IA), en principe, pour le dispositif de pilotage.
- Règle de gouvernance sur la transparence envers les voyageurs, si elle est reliée à l'annexe 1.5.

**Erreurs fréquentes**
- *IA générative confondue avec l'apprentissage automatique* (ET-09 ; erreur type du corrigé du sujet zéro) — l'assistant produit un contenu, il ne prédit pas un score.
- *Opportunités sans limites, ou gouvernance purement technique* (ET-19 ; `JUR-T03`) — les erreurs de l'essai doivent être exploitées.
- *Fonctionnement interne des modèles décrit longuement* (limite du programme 1.3) — seuls les effets métiers sont attendus.
- *AI Act mal daté (règles du haut risque présentées comme déjà applicables) ou analysé article par article* (ET-41) — l'annexe 1.5 donne les seules dates utiles, dont le 2 décembre 2027 pour le haut risque.
- *Cartographie sans légende ni commentaire, ou réduite à une liste d'applications* (`JUR-T10` schémas lisibles ; `JUR-G07` urbanisation : le pourquoi puis le comment ; ET-20).
- *Responsabilité attribuée à l'outil ou à l'éditeur seul* (`JUR-T01`) — le conseiller qui valide répond de son contrôle devant son agence, et l'agence répond devant son client.
- *Modèle des données des politiques voyage proposé* (`JUR-T07`) — non demandé dans ce dossier.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cartographie en couches | couches métier, fonctionnelle, applicative, technique ; ruptures | F03 § 1 et § 2 | notion de cours |
| IA générative et apprentissage automatique | typologie, usages, effets métiers, risques, gouvernance, charte | F13 § 1 à § 4 | notion de cours |
| Règlement (UE) 2024/1689 (AI Act) | approche par les risques ; maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026 | `ai_act` ; F13 § 5 | en vigueur ; application échelonnée |
| Règlement (UE) 2026/1744 (omnibus numérique sur l'IA) | haut risque de l'annexe III reporté au 02/12/2027 | `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur |
| ISO/IEC 42001:2023 (réponse tolérée) | système de management de l'IA | `iso_42001_2023` ; F13 § 4 | en vigueur |

---

### 1.4 – Le coût total de possession de l'assistant (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.c` « Analyse des coûts directs et indirects : TCO, coûts cachés, ROI des projets SI » ; `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord ». Exclusions : calcul actualisé ; analyse d'écarts.

**Annexes mobilisées** : annexes 1.4 (coûts prévus, essai, régie) et 1.1 (dépenses du SI, nombre de conseillers).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Coût total de possession défini (tous les coûts sur la durée d'usage, au-delà du prix d'achat) ; calcul de tête : coûts directs 1 000 k€, coûts cachés 300 k€, total 1 300 k€ sur trois ans | 0,5 |
| a-2 | Commentaire : environ 2 500 € par conseiller sur trois ans, environ 430 k€ par an, à rapporter aux 7 M€ de dépenses du SI ; près d'un quart de coûts cachés ; coûts non chiffrés (relecture, hausse des abonnements, sortie) ; gain de temps à ne pas convertir en gain financier sans hypothèse | 0,5 |
| b-1 | Premier levier de maîtrise, appliqué au cas, avec un indicateur complet | 0,5 |
| b-2 | Second levier, même exigence | 0,5 |

**Réponse attendue**

*1.4 a) – Le coût total de possession sur trois ans*

Le **coût total de possession** (TCO) est le coût complet d'un service sur sa durée d'usage : acquisition, mise en œuvre, exploitation, support, formation, temps des utilisateurs et sortie, et pas seulement le prix facturé. Il distingue les **coûts directs**, facturés et visibles, et les **coûts cachés**, souvent du temps interne, qui n'apparaissent dans aucune facture.

| Nature | Poste (annexe 1.4) | Calcul de tête | Montant sur trois ans |
|---|---|---|---|
| Coûts directs | abonnements | 3 × 200 k€ | 600 k€ |
| | intégration au mid-office par l'ESN | une fois | 300 k€ |
| | formation facturée par l'éditeur | une fois | 100 k€ |
| | **sous-total** | | **1 000 k€** |
| Coûts cachés | supervision et gouvernance à la DSI | 3 × 50 k€ | 150 k€ |
| | temps des référents des agences | 3 × 50 k€ | 150 k€ |
| | **sous-total** | | **300 k€** |
| **Total** | | | **1 300 k€** |

En une ligne : 3 × (200 + 50 + 50) + 300 + 100 = 900 + 400 = 1 300 k€ (0,5 pt).

**Commentaire** (0,5 pt) :
- rapporté aux 520 conseillers, le coût est d'environ 2 500 € par conseiller sur trois ans ; il représente environ 430 k€ par an, soit de l'ordre de 6 % des 7 M€ de dépenses annuelles du SI du GIE ;
- près d'un quart du total (300 k€ sur 1 300 k€) est caché : sans le temps de la DSI et des référents, le projet paraît moins cher qu'il n'est ;
- le total est un minimum : le temps de relecture des conseillers n'est pas chiffré, l'éditeur peut revoir ses prix chaque année, et la sortie (changer d'éditeur, reprendre les données et le connecteur) n'est pas prévue ;
- le gain de temps de l'essai (5 heures par conseiller et par semaine, selon les intéressés) est déclaré et non mesuré : les 2 000 propositions de l'essai, à 12 minutes gagnées chacune, représentent environ 400 heures, soit moins d'une heure par conseiller et par semaine ; le bénéfice est donc à mesurer ; il ne devient un gain financier que si le temps libéré sert à du conseil facturé ou à garder des clients ; il n'est pas à convertir ici ;
- le coût sera porté par les cotisations : c'est la crainte des petites agences, à traiter par la gouvernance (question 1.2).

*1.4 b) – Deux leviers de maîtrise du coût et leur suivi*

**Levier 1 : ajuster les abonnements aux usages réels** (0,5 pt) : déployer par vagues d'agences, en commençant par les conseillers volontaires (30 sur 40 pendant l'essai) ; attribuer des abonnements nominatifs, retirer ou réaffecter ceux qui ne servent pas ; négocier avec l'éditeur un engagement pluriannuel qui plafonne la révision annuelle des prix. Le poste « abonnements » pèse 600 k€, près de la moitié du total.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'utilisation des abonnements | abonnements utilisés au moins dix fois dans le mois / abonnements payés × 100 | console d'administration de l'assistant ; factures de l'éditeur | mensuelle | au moins 90 % ; abonnement retiré ou réaffecté après deux mois sous le seuil | financier |

**Levier 2 : borner l'intégration et mutualiser l'accompagnement** (0,5 pt) : fixer le prix de l'intégration par un forfait plutôt que de la laisser filer dans la régie (1 250 jours facturés en 2026 pour 1 000 estimés, un quart de plus : question 1.5) ; former d'abord les référents, qui forment ensuite leurs collègues, et partager entre agences les guides d'usage et les exemples de demandes, pour contenir la formation et le temps des référents.

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Coût total de possession par conseiller utilisateur | coûts directs et cachés cumulés de l'assistant / conseillers utilisateurs actifs | suivi des coûts de la DSI (factures de l'éditeur et de l'ESN, temps déclarés de la DSI et des référents) ; console d'administration | trimestrielle | au plus 2 500 € par conseiller sur trois ans | financier |

**Réponses tolérées**
- Formation classée parmi les coûts cachés, si le classement est justifié (formation souvent oubliée dans le prix) : coûts directs 900 k€, coûts cachés 400 k€, total inchangé de 1 300 k€.
- Levier portant sur la supervision : concentrer le temps de la DSI sur la revue des erreurs, avec un indicateur complet (part du temps de supervision consacrée à la revue des erreurs signalées).
- Levier consistant à limiter d'abord l'assistant aux usages les plus rentables en temps (propositions et résumés), si son suivi est précisé.

**Erreurs fréquentes**
- *TCO limité aux abonnements ou au prix de l'intégration* (ET-33 ; `JUR-A03` indicateurs de coûts dans une logique ouverte) — le temps interne fait partie du coût.
- *Calcul actualisé ou retour sur investissement chiffré* (`JUR-T07`) — non demandé, et le gain de temps n'est pas un gain financier.
- *Leviers sans indicateur, ou indicateur sans cible* (ET-18).
- *Analyse d'écarts entre prévision et réalisation* (`JUR-T07`) — hors du programme de l'UE.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Coût total de possession, coûts directs, indirects et cachés | postes, horizon de trois ans, absence d'actualisation | F09 § 2 et § 3.1 | notion de cours |
| Évaluation d'un projet d'IA | coûts cachés des abonnements par utilisateur, de l'intégration et de la supervision humaine | F13 § 2 | notion de cours |

---

### 1.5 – Le contrat d'intégration de l'assistant avec l'ESN (2 points)

**Référence au programme**
- §1.4 – Gérer les relations contractuelles et opérationnelles avec les ESN : `1.4.b` « Typologie des contrats de prestation informatique (régie, forfait, infogérance, etc.) : méthodes d'intégration dans la stratégie SI et la gouvernance contractuelle » ; `1.4.c` « Cadre juridique applicable : responsabilité, confidentialité, SLA, RGPD ». Limite : l'analyse juridique approfondie des contrats est exclue.

**Annexes mobilisées** : annexes 1.4 (régie actuelle, description de l'intégration, questions ouvertes) et 1.5 (RGPD).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Régie (moyens, temps passé, client qui dirige et porte le risque), forfait (résultat, prix et délai fixés, prestataire qui porte le risque), centre de services (unités d'œuvre récurrentes à prix unitaire) présentés | 0,5 |
| a-2 | Forfait recommandé pour l'intégration et justifié par le cas (besoin décrit, périmètre stable, échéance de janvier 2028, dérive de la régie, absence d'engagement) ; suite possible en centre de services ou dans la régie pour la maintenance | 0,5 |
| b-1 | Deux clauses, chacune avec le risque qu'elle couvre dans le cas | 0,5 |
| b-2 | Deux autres clauses, même exigence | 0,5 |

**Réponse attendue**

*1.5 a) – Le type de contrat*

| Contrat | Principe | Qui porte le risque | Quand le choisir |
|---|---|---|---|
| **Régie** | l'ESN met des compétences à disposition, facturées au temps passé ; le client dirige les travaux ; l'ESN s'engage sur les moyens fournis | le client (délai, coût, résultat) | besoin évolutif ou mal défini, renfort |
| **Forfait** | l'ESN réalise un livrable défini, à prix et délai fixés, validé par une recette ; l'ESN s'engage sur le résultat | le prestataire, sauf changement du besoin | besoin stable et décrit |
| **Centre de services** | l'ESN traite un flux récurrent d'unités d'œuvre (tickets, petites évolutions) à prix unitaire, avec des engagements par unité | partagé | volume récurrent et prévisible |

(0,5 pt)

**Recommandation : un forfait pour l'intégration** (0,5 pt) :
- le besoin est décrit : ALDERVINE Services a elle-même écrit en douze pages ce qu'il faut construire (connecteur pour les quatre usages, filtrage des données, journal des demandes), et elle connaît le mid-office ;
- l'échéance est fixe (déploiement à partir de janvier 2028) et le coût prévu (300 k€) entre dans le coût total de possession : un prix et un délai fermes, avec une recette par usage, protègent le GIE ;
- la régie proposée « au fil de l'eau » laisserait le risque au GIE : en 2026, les évolutions du mid-office en régie ont été facturées 1 250 jours pour 1 000 estimés, un quart de plus, et la régie ne comporte aucun engagement ;
- le centre de services ne convient pas à un projet ponctuel ; il pourra convenir ensuite à la maintenance du connecteur et aux petites évolutions récurrentes du mid-office, avec des engagements par unité.

*1.5 b) – Quatre clauses et les risques couverts*

| Clause | Contenu attendu (principes) | Risque couvert dans le cas |
|---|---|---|
| **Niveaux de service** | disponibilité du connecteur jour et nuit, délais de prise en charge et de rétablissement selon la gravité, astreinte, mesure par le GIE, reporting mensuel, pénalités effectivement appliquées | le centre d'assistance utilisera le connecteur jour et nuit alors que l'ESN n'intervient qu'aux heures de bureau, et la régie actuelle ne prévoit aucun niveau de service : une panne de nuit laisserait des voyageurs en urgence sans réponse rapide |
| **Confidentialité** | engagement de l'ESN et de ses ingénieurs sur les dossiers, les politiques voyage des clients et les tarifs négociés ; interdiction de réutilisation ; restitution ou destruction en fin de contrat | les dossiers contiennent les tarifs négociés par le GIE avec les compagnies et les hôtels : leur divulgation affaiblirait les accords et la confiance des clients |
| **Traitement des données des voyageurs pour le compte du GIE** | l'ESN agit sur les instructions écrites du GIE, comme prestataire qui traite des données personnelles pour son compte (RGPD, annexe 1.5) : sécurité, accès limités, aucun usage de données réelles pour les essais sans accord (jeux de données fictifs ou masqués), sous-traitants soumis à accord, sort des données, assistance au GIE ; suivi par la déléguée à la protection des données | l'ESN a demandé une copie de 10 000 dossiers réels de voyageurs pour ses essais ; une fuite exposerait des noms, des passeports et des itinéraires, et le GIE en resterait responsable |
| **Propriété et réversibilité des développements** | le connecteur et ses évolutions appartiennent au GIE ou lui sont concédés sans limite ; remise du code source et de la documentation à chaque version ; plan de réversibilité (transfert à un autre prestataire ou à la DSI, assistance, délais) | le contrat actuel ne dit pas à qui appartiennent les développements et le code du mid-office est sur les serveurs de l'ESN : sans clause, le GIE dépendrait d'ALDERVINE Services pour faire évoluer ou remplacer l'assistant |

Deux clauses complètes valent 0,5 pt ; les deux autres, 0,5 pt.

**Réponses tolérées**
- Régie maintenue, mais pilotée par un chef de projet de la DSI, avec un plafond de jours, des jalons et des niveaux de service ajoutés, si le candidat montre qu'il en mesure le risque.
- Forfait précédé d'une courte phase de cadrage en régie, si elle est bornée.
- Clause d'audit ou de responsabilité citée en complément, en principe, si les quatre clauses demandées sont présentes.

**Erreurs fréquentes**
- *Régie et forfait inversés* (« la régie transfère le risque à l'ESN ») (ET-31).
- *SLA sans mesure ni conséquence* (F04 § 3, pénalités ; `JUR-A05` externalisation : sécurité, confidentialité, contractualisation).
- *Clause sur les données des voyageurs oubliée, ou données présentées comme « propriété de l'ESN »* (F04 § 7) — le GIE reste responsable de ses données.
- *Analyse juridique détaillée du contrat ou de la propriété du code* (`JUR-T07`) — seuls les principes sont attendus.
- *Organisation d'une mise en concurrence* (`JUR-T07`) — l'énoncé l'exclut.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des contrats : régie, forfait, centre de services | engagement sur les moyens ou sur le résultat, porteur du risque, critères de choix | F04 § 1 | notion de cours |
| Clauses critiques : niveaux de service, confidentialité, données personnelles, propriété, réversibilité | principes, sans analyse juridique | F04 § 3 et § 4 | notion de cours |
| RGPD, règlement (UE) 2016/679 | prestataire qui traite des données pour le compte du GIE, en principe | `rgpd` ; F04 § 4 | en vigueur |
