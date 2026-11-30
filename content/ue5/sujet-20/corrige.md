# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Sujet d'entraînement complet n° 20

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : `ue5/fiches/` et `ue5/fiches/referentiels_dates.yaml`. Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, modèles de données, indicateurs, référentiels datés, barème sur 40, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Aligner le système d'information commun sur « VÉLARDIS 2030 » et préparer l'arrivée de l'IA générative chez les conseillers | 14 | 1.1 à 1.5 | `exercices/ex58_marche_gouvernance_ia_conseillers_contrat` |
| 2 – Organiser, exploiter et partager les données des voyages | 13 | 2.1 à 2.5 | `exercices/ex59_politiques_voyage_billets_commissions_fraude` |
| 3 – Répondre aux demandes de durabilité des clients et sécuriser la plateforme commune | 13 | 3.1 à 3.5 | `exercices/ex60_emissions_clients_reseau_responsable_socle_securite` |
| **Total** | **40** | | |

---

## DOSSIER 1 – ALIGNER LE SYSTÈME D'INFORMATION COMMUN SUR « VÉLARDIS 2030 » ET PRÉPARER L'ARRIVÉE DE L'IA GÉNÉRATIVE CHEZ LES CONSEILLERS (14 points)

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

---

## DOSSIER 2 – ORGANISER, EXPLOITER ET PARTAGER LES DONNÉES DES VOYAGES (13 points)

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Le modèle des politiques voyage et des réservations, et l'interopérabilité | `2.1.b` Modélisation des données (modèles conceptuels, logiques et physiques) ; `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4,5 |
| 2.2 Les billets non utilisés et la restitution des données | `2.2.a` Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation ; `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution ; `2.2.e` Représentation visuelle des résultats et formulation de diagnostics argumentés ; `2.2.d` Outils décisionnels | 4 |
| 2.3 La gouvernance des données des voyages | `2.3.a` Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 1,5 |
| 2.4 Le registre partagé des commissions hôtelières | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.b` Fonctionnement des technologies de registres distribués (DLT) ; `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 2 |
| 2.5 L'intelligence artificielle de détection des comportements anormaux | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 1 |
| **Dossier 2 – Organiser, exploiter et partager les données des voyages** |  | **13** |

Répartition indicative : connaissances (modèle conceptuel et règles de passage, interopérabilité et ses niveaux, chaîne de traitement, choix d'une représentation, outil décisionnel, gouvernance des données et rôles, registre partagé et grille d'opportunité, MiCA, apprentissage automatique) environ 3 points (la moitié des items 2.1 a-1, 2.1 a-4, 2.1 b-1, 2.2 a-1, 2.2 c-1, 2.3-1, 2.4 a-1, 2.4 b et 2.5-1, qui mêlent définition et application, et une partie de 2.1 a-5) ; analyse des annexes et recommandations environ 10 points, soit environ 77 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, soit 59 minutes.

---

### 2.1 – Le modèle des politiques voyage et des réservations, et l'interopérabilité (4,5 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.b` « Modélisation des données (modèles conceptuels, logiques et physiques) », modèle conceptuel et modèle logique faits à la main à partir de règles de gestion écrites (six entités, une association un à un, une association plusieurs à plusieurs, des versions successives) ; `2.1.a` « Structurer et organiser les données […] afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes » ; `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », sans détail de protocole. L'interopérabilité est traitée sur le plan technique et sur le plan organisationnel (limite du programme). Aucune requête ; modèle physique seulement nommé.

**Annexes mobilisées** : annexe 2.1 (codes des entreprises clientes, politiques saisies deux fois, fichier nocturne des quatre back-offices propres, demande des grands clients, règles de gestion RG1 à RG7) ; annexe 1.1 (outil de réservation en ligne, mid-office, back-office hébergé pour 34 agences, reporting en tableur, 2 400 entreprises clientes, 45 grands clients).

**Barème indicatif (4,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Six entités, avec leur identifiant et des attributs élémentaires tirés de RG1 à RG7 ; code unique du GIE et SIREN de l'entreprise ; agence gestionnaire, prestation, fournisseur et catégorie traités en attributs, avec une justification | 0,5 |
| a-2 | Associations avoir, comporter, appartenir et concerner, avec leurs cardinalités lues dans les deux sens (entreprise sans voyageur, voyageur sans réservation) | 0,5 |
| a-3 | Réservation contrôlée au regard d'une seule version (controler, 1,1 — 0,n) et rôle de l'historique ; dérogation portée par une réservation hors politique au plus (0,1 — 1,1) ; association plusieurs à plusieurs entre dérogation et règles | 0,5 |
| a-4 | Règles de passage énoncées : table par entité, clé étrangère côté 1, clé étrangère unique pour l'association un à un, table à clé composée pour l'association plusieurs à plusieurs | 0,5 |
| a-5 | Modèle logique de sept tables, clés primaires, clés étrangères (#), clé étrangère unique dans Derogation, table Ecart à clé composée ; règle non exprimée par les clés signalée (politique de l'entreprise du voyageur ; valorisé) | 0,5 |
| b-1 | Interopérabilité définie, ses niveaux (technique, syntaxique, sémantique, organisationnel) appliqués aux quatre constats de l'annexe 2.1 A | 0,5 |
| b-2 | Mesure 1 : référentiel commun des entreprises clientes (code du GIE, SIREN, correspondance des 3 100 codes, politique saisie une fois), niveau sémantique, condition organisationnelle | 0,5 |
| b-3 | Mesure 2 : interfaces de programmation publiées par la plateforme pour les back-offices et les outils de notes de frais, à la place du fichier nocturne et des envois à la main, niveau technique, condition organisationnelle | 0,5 |
| b-4 | Mesure 3 : formats ouverts et documentés, contrat d'interface (qui publie, qui reçoit, fréquence, qualité, incidents), niveau syntaxique et organisationnel ; ordre de mise en œuvre | 0,5 |

**Réponse attendue**

*2.1 a) – Le modèle conceptuel et le modèle logique*

**Le modèle conceptuel** (0,5 pt pour les entités, 0,5 pt pour les associations hiérarchiques, 0,5 pt pour le contrôle et la dérogation) représente les objets de gestion (entités), leurs propriétés et leurs liens (associations), avec des cardinalités qui traduisent les règles de gestion, indépendamment de toute technique (F07 § 1 et 2). Les identifiants sont soulignés.

Entités et attributs :
- **Entreprise_cliente** (<u>code_client</u>, raison_sociale, siren, code_agence) (RG1) ;
- **Politique_voyage** (<u>num_politique</u>, num_version, date_effet) (RG2) ;
- **Regle** (<u>num_regle</u>, prestation_visee, categorie_voyageur, duree_trajet_min, classe_autorisee, ville, plafond_nuit) (RG3) ;
- **Voyageur** (<u>num_voyageur</u>, nom_voyageur, categorie) (RG4) ;
- **Reservation** (<u>num_reservation</u>, date_reservation, date_depart, prestation, fournisseur, montant, conformite) (RG5) ;
- **Derogation** (<u>num_derogation</u>, motif, approbateur, date_accord) (RG7).

Le **code de l'entreprise cliente** est attribué par le GIE et vaut pour toutes les agences et tous les outils ; le SIREN en est un attribut de contrôle, qui permet de reconnaître une même entreprise sous plusieurs anciens codes : c'est la réponse aux 3 100 codes de l'annexe 2.1 A. L'agence gestionnaire, la prestation, le fournisseur et la catégorie du voyageur restent des attributs : les règles de gestion ne leur donnent aucune propriété propre (F07 § 2). La ville et le plafond ne sont renseignés que pour les règles hôtelières, la classe et la durée de trajet pour les règles de transport.

| Association | Entités et cardinalités | Lecture (règle de gestion) |
|---|---|---|
| avoir | Entreprise_cliente **1,n** — Politique_voyage **1,1** | une entreprise a au moins une politique, les versions successives s'ajoutant ; une politique appartient à une seule entreprise (RG2) |
| comporter | Politique_voyage **1,n** — Regle **1,1** | une politique comporte au moins une règle ; une règle appartient à une seule politique (RG3) |
| appartenir | Voyageur **1,1** — Entreprise_cliente **0,n** | un voyageur appartient à une seule entreprise ; une entreprise peut n'avoir encore aucun voyageur (RG4) |
| concerner | Reservation **1,1** — Voyageur **0,n** | une réservation concerne un seul voyageur ; un voyageur peut n'avoir encore aucune réservation (RG5) |
| controler | Reservation **1,1** — Politique_voyage **0,n** | une réservation est contrôlée au regard d'une seule version de politique, celle en vigueur à sa date ; une politique peut n'avoir servi à aucun contrôle (RG6) |
| porter | Derogation **1,1** — Reservation **0,1** | une dérogation porte sur une seule réservation ; une réservation en porte au plus une : aucune si elle est conforme (RG7) |
| s_ecarter | Derogation **1,n** — Regle **0,n** | une dérogation s'écarte d'au moins une règle ; une règle peut n'avoir donné lieu à aucune dérogation, ou à plusieurs (RG7) |

Deux points font la qualité du modèle. D'abord, les **versions successives** de la politique sont des occurrences distinctes de Politique_voyage, et chaque réservation reste reliée à la version au regard de laquelle elle a été contrôlée (controler) : quand l'entreprise change de politique, le contrôle passé reste justifiable. Ce lien ne se déduit pas de l'entreprise du voyageur, puisque l'entreprise a plusieurs versions. Ensuite, la **dérogation** est une entité à part, reliée à une seule réservation (association un à un) et aux règles enfreintes (association plusieurs à plusieurs) : on saura quelles règles sont le plus souvent écartées, et pourquoi. Le modèle n'exprime pas, par ses seules clés, que la politique qui contrôle une réservation appartient à l'entreprise du voyageur, ni qu'une réservation conforme n'a pas de dérogation : ce sont des règles applicatives (valorisé, non exigé). Le modèle ne contient ni les profils complets des voyageurs ni aucune donnée d'émission (annexe 2.1 B).

**Le modèle logique** (0,5 pt pour les règles de passage, 0,5 pt pour les tables) s'obtient par les règles de passage (F07 § 4) :
1. chaque entité devient une table, dont l'identifiant devient la clé primaire et dont les attributs deviennent des colonnes ;
2. pour une association binaire dont une patte a une cardinalité maximale 1 et l'autre une cardinalité maximale n (avoir, comporter, appartenir, concerner, controler), l'identifiant de l'entité du côté n migre comme clé étrangère dans la table de l'entité du côté 1 ; elle est toujours renseignée, puisque la cardinalité est 1,1 ;
3. pour l'association un à un porter (1,1 — 0,1), l'identifiant de la réservation migre comme clé étrangère dans la table de la dérogation, du côté 1,1, avec une contrainte d'unicité : une réservation ne peut porter qu'une dérogation ;
4. une association dont toutes les pattes ont une cardinalité maximale n (s_ecarter) devient une table dont la clé primaire est composée des identifiants des entités reliées, chacun clé étrangère.

- Entreprise_cliente (<u>code_client</u>, raison_sociale, siren, code_agence)
- Politique_voyage (<u>num_politique</u>, num_version, date_effet, #code_client)
- Regle (<u>num_regle</u>, prestation_visee, categorie_voyageur, duree_trajet_min, classe_autorisee, ville, plafond_nuit, #num_politique)
- Voyageur (<u>num_voyageur</u>, nom_voyageur, categorie, #code_client)
- Reservation (<u>num_reservation</u>, date_reservation, date_depart, prestation, fournisseur, montant, conformite, #num_voyageur, #num_politique)
- Derogation (<u>num_derogation</u>, motif, approbateur, date_accord, #num_reservation) — #num_reservation unique
- Ecart (<u>#num_derogation, #num_regle</u>)

Le modèle physique (types, index sur les clés étrangères, listes fermées des prestations, des catégories et des motifs, motif obligatoire) se déduirait du modèle logique ; il n'est pas demandé. Le motif de la dérogation, obligatoire dans le modèle, règle aussi les 25 % de motifs non renseignés de l'annexe 2.2 D.

*2.1 b) – L'interopérabilité et trois mesures*

**L'interopérabilité** (0,5 pt) est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle (F07 § 7). Elle se joue à plusieurs niveaux : **technique** (moyen d'échange, interfaces), **syntaxique** (format des données), **sémantique** (même sens et mêmes codes) et **organisationnel** (processus, responsabilités, engagements). Les constats de l'annexe 2.1 A touchent chacun un niveau : les 3 100 codes et les politiques saisies deux fois sont un défaut **sémantique** ; le fichier nocturne est un défaut **technique** (pas d'échange au fil de l'eau, aucun retour vers la plateforme) et **syntaxique** (format propre au mid-office, sans description) ; les fichiers construits à la main pour deux grands clients, et l'absence de règle sur qui fournit quoi, sont un défaut **organisationnel**.

**Trois mesures** (0,5 pt chacune) :

| Mesure | Ce qu'elle change dans le cas | Niveau traité | Condition organisationnelle |
|---|---|---|---|
| **1. Un référentiel commun des entreprises clientes et des politiques voyage** (données de référence, gérées dans un référentiel unique : F07 § 1) | chaque entreprise reçoit un code unique du GIE, contrôlé par son SIREN ; une table de correspondance rattache les 3 100 anciens codes des agences aux 2 400 entreprises ; le groupe agroalimentaire n'a plus qu'un code et une politique, ses filiales étant rattachées au groupe ; la politique est saisie une fois dans le référentiel et lue par l'outil en ligne et par le mid-office, ce qui supprime les 30 écarts sur 200 politiques contrôlées | sémantique | un propriétaire du référentiel (l'offre aux entreprises et données) et un intendant par agence, qui seul crée ou modifie un client ; règle de création (recherche par SIREN avant toute création) ; reprise des anciens codes planifiée |
| **2. Des interfaces de programmation (API) publiées par la plateforme commune** (point d'accès documenté par lequel un système demande ou reçoit des données d'un autre : F07 § 7) | les quatre back-offices propres reçoivent chaque réservation au fil de l'eau, et renvoient leurs annulations et leurs remboursements, au lieu du fichier nocturne ; les outils de notes de frais des 30 grands clients reçoivent chaque réservation dès qu'elle est faite, sans fichier construit à la main ; une même interface sert tous les éditeurs | technique | une équipe de la DSI responsable des interfaces ; des droits d'accès limités aux données de chaque client ; un engagement de disponibilité et un suivi des incidents ; les éditeurs des notes de frais et des back-offices s'y raccordent à leurs frais |
| **3. Des formats ouverts et documentés, et un contrat d'interface** (format dont la spécification est publique, sans dépendance à un éditeur, par exemple JSON ou XML, et liste commune des données échangées) | le format propre au mid-office, non décrit, est remplacé par un format publié, le même pour les back-offices et pour les grands clients ; chaque échange est décrit par un contrat d'interface : qui publie, qui reçoit, quelles données, à quelle fréquence, avec quels contrôles de qualité, qui traite les incidents | syntaxique et organisationnel | le format et la liste des données sont arrêtés par la gouvernance des données (question 2.3) ; tout changement est annoncé et versionné ; les données transmises aux grands clients se limitent à ce dont ils ont besoin pour les notes de frais |

**Ordre de mise en œuvre** : le référentiel d'abord, sans lequel les interfaces transporteraient trois codes pour une même entreprise ; puis le format et le contrat d'interface ; puis les interfaces, en commençant par les quatre back-offices propres, dont les données manquent au reporting. Ces mesures servent le troisième objectif du plan « VÉLARDIS 2030 », des données fiables sur les déplacements.

**Réponses tolérées**
- Agence traitée en entité (Agence, reliée à l'entreprise cliente par une association gérer), ou Fournisseur et Categorie traités en entités, si le candidat le justifie : RG1 et RG5 n'en font que des attributs, mais un référentiel des fournisseurs serait utile.
- Approbateur relié à Voyageur par une association approuver (Derogation 1,1 — Voyageur 0,n), si le candidat suppose, et le dit, que les approbateurs sont des voyageurs enregistrés.
- Politique identifiée par le couple (code de l'entreprise, numéro de version), en identification relative, si elle est expliquée.
- Lien de la réservation à la politique omis, si le candidat montre qu'il retrouve la version par la date d'effet et qu'il en dit la limite (changement rétroactif de politique) ; RG6 demande toutefois de conserver ce lien.
- Notation Merise ou « pattes de corbeau », si elle est lisible (`JUR-T10`).
- Mesures équivalentes, si elles couvrent le référentiel, les interfaces et les formats, par exemple un référentiel de données maîtres nommé en toutes lettres ; une passerelle d'échange de données entre les outils, si son rôle organisationnel est précisé.

**Erreurs fréquentes**
- *Modèle conceptuel et modèle logique confondus* (`ET-23`) — clés étrangères dans le modèle conceptuel, ou clé étrangère placée du mauvais côté (#num_derogation dans Reservation sans justification, #num_reservation dans Voyageur).
- *Versions de politique écrasées* — une seule politique par entreprise, modifiée à chaque changement : le contrôle des réservations passées n'est plus justifiable.
- *Dérogation en simple attribut de la réservation* — on perd les règles enfreintes et l'association plusieurs à plusieurs ; ou cardinalité 1,1 côté réservation, qui impose une dérogation aux réservations conformes.
- *Interopérabilité réduite à la technique* (`ET-36`) — des interfaces sans référentiel commun transportent les trois codes du groupe agroalimentaire.
- *Détail technique des échanges* (`JUR-T07`) — description des messages, des méthodes d'appel ou des modes d'authentification des interfaces : non demandée.
- *Requêtes écrites* (`JUR-T07`) — la question n'en demande aucune.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle conceptuel, cardinalités, règles de passage, modèle logique | définitions et méthode | F07 § 1 à 4 | notion de cours |
| Interopérabilité : niveaux, API, formats ouverts, contrat d'interface | définitions | F07 § 7 | notion de cours |
| Données de référence et référentiel unique | définition | F07 § 1 et 6.2 | notion de cours |

---

### 2.2 – Les billets non utilisés et la restitution des données (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.a` « Maîtriser l'ensemble de la chaîne de valeur des données pour produire des analyses pertinentes et éclairer la décision stratégique à l'aide d'outils de data visualisation » ; `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution » ; `2.2.e` « Représentation visuelle des résultats et formulation de diagnostics argumentés » ; `2.2.d` « Outils décisionnels », comparés et choisis sans manipulation. Limites : aucun calcul statistique ; lecture critique des corrélations et des biais ; interprétation reliée au plan « VÉLARDIS 2030 ».

**Annexes mobilisées** : annexe 2.2 (billets non utilisés par mode, par taille de client et selon le délai, motifs, réservations hors politique, limites des chiffres, affirmation du dirigeant de l'agence d'Amiens, restitution actuelle et deux options) ; annexe 2.1 (codes des clients, fichier nocturne, annulations et remboursements qui ne reviennent pas) ; annexe 1.1 (950 000 réservations, 45 grands clients, objectif de données fiables).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Chaîne de traitement présentée ; collecte et nettoyage, chacun avec une limite (Saint-Brieuc ; remboursements partiels saisis comme des annulations, doublons) | 0,5 |
| a-2 | Structuration et analyse, chacune avec une limite (définition changée en 2025 ; taux pour 100 billets émis, tailles de clients) | 0,5 |
| a-3 | Restitution et décision, avec une limite (ruptures non signalées) ; conclusion | 0,5 |
| b-1 | Deux constats argumentés et chiffrés, avec leur portée | 0,5 |
| b-2 | Troisième constat argumenté et chiffré | 0,5 |
| b-3 | Affirmation appréciée : part des billets réservés tôt, prix, motifs, limites des chiffres, corrélation et causalité ; conclusion et leviers | 0,5 |
| c-1 | Comparaison des deux options selon trois critères appliqués au cas ; recommandation de l'option 2 | 0,5 |
| c-2 | Outil décisionnel recommandé comme démarche (définitions communes, droits par client, compétences) ; représentation visuelle choisie et justifiée (barres groupées en taux) | 0,5 |

**Réponse attendue**

*2.2 a) – La chaîne de traitement des billets non utilisés*

**La chaîne de traitement des données** (0,5 pt avec la collecte et le nettoyage) est la suite des étapes par lesquelles des données brutes deviennent une information utile à la décision : collecte, nettoyage, structuration, analyse, restitution (F08 § 1). Une donnée perdue ou mal saisie en amont n'est rattrapée par aucune analyse. Pour les billets non utilisés :

| Étape | Ce que fera la chaîne | Limite traitée |
|---|---|---|
| **Collecte** | chargement automatique des réservations (outil en ligne), des contrôles et dérogations (mid-office), des annulations, échanges et remboursements (back-office du GIE et quatre back-offices propres, par les interfaces de la question 2.1) ; contrôle d'exhaustivité par agence et par mois, avec une alerte quand une agence n'envoie rien | l'agence de Saint-Brieuc n'a rien transmis pendant six mois, sans que personne ne le voie : environ 500 billets non utilisés manquent en 2026 |
| **Nettoyage** | règles écrites de classement des opérations : un remboursement partiel reste un billet non utilisé, partiellement remboursé, et non une annulation ; repérage des doublons (deux billets pour un même voyageur et un même trajet) ; rattachement de chaque réservation au code unique de l'entreprise ; journal des corrections | environ 2 000 billets par an sortent des billets non utilisés, et leur part non remboursée n'est comptée nulle part ; les doublons (15 % des cas examinés) et les 3 100 codes faussent le comptage par client |
| **Structuration** | définition du billet non utilisé écrite et datée dans le dictionnaire de données ; série recalculée à définition constante, ou rupture signalée ; chaque billet rattaché au mode, à la taille du client, au délai de réservation, à la conformité et au motif | la définition changée en 2025 ajoute environ 3 000 billets par an : 2024 n'est pas comparable aux années suivantes |
| **Analyse** | taux pour 100 billets émis plutôt que nombres, par mode, par taille de client et par délai ; valeur non remboursée, et pas seulement valeur payée ; comparaisons à périmètre et à définition constants | les tailles de clients n'émettent pas le même nombre de billets (300 000, 165 000, 200 000) ; une hausse en nombre peut ne refléter que l'activité |
| **Restitution et décision** | tableau de bord trimestriel aux agences et aux grands clients, chacun limité à ses données, annoté des ruptures et des corrections ; décisions sur le suivi des remboursements et sur la politique voyage | les chiffres du rapport annuel ont été publiés sans aucune de ces annotations, d'où des conclusions hâtives comme celle de l'annexe 2.2 F |

**Conclusion** (0,5 pt avec la restitution) : les limites de l'annexe 2.2 sont des défauts de collecte, de saisie et de définition, non documentés ; la chaîne les traite une fois pour toutes, par des contrôles, des règles écrites et un dictionnaire, au lieu des extractions trimestrielles en tableur. Elle suppose les interfaces et le référentiel de la question 2.1.

*2.2 b) – Trois constats et l'affirmation du dirigeant de l'agence d'Amiens*

**Trois constats** parmi les suivants (0,5 pt pour deux constats, 0,5 pt pour le troisième : le fait chiffré, son interprétation et sa portée) :
1. **Les billets non utilisés augmentent bien plus vite que l'activité, même corrigés.** Publiés, ils passent de 19 000 à 28 000, soit près de 50 % de plus. À la définition de 2024, 2026 en compte environ 25 000 ; en ajoutant les remboursements partiels (environ 2 000 chaque année) et les billets manquants de Saint-Brieuc (environ 500), la série corrigée passe d'environ 21 000 à environ 27 500, soit une hausse de près d'un tiers, quand les billets émis n'augmentent que d'environ 5 % (630 000 à 665 000). La hausse est donc réelle : près d'un tiers, et non près de la moitié comme le montrent les chiffres publiés, mais six fois plus que celle des billets émis (les deux lectures sont acceptées si le candidat dit laquelle il retient).
2. **L'enjeu est concentré sur l'avion et sur les grands clients.** L'avion représente 5 000 k€ des 6 000 k€ de billets non utilisés en 2026, plus des quatre cinquièmes de la valeur, et sa part remboursée baisse de 40 % à 30 % : environ 3,5 M€ restent non remboursés pour l'avion seul, environ 3,9 M€ en tout. Les grands clients ont la moitié des billets non utilisés (14 000 sur 28 000) pour 30 % des billets émis, soit 7 pour 100 billets émis contre 3 pour les autres, et ne s'en font rembourser que 25 % de la valeur contre 45 %. C'est moins de 1 % du volume d'affaires, mais c'est une perte supportée par les clients que le GIE veut garder, et que personne ne suit (annexe 2.2 B).
3. **Les réservations hors politique progressent, et leur premier motif tient à l'outil.** Leur part passe de 12 % à 16 %, et atteint 25 % chez les grands clients. Le premier motif renseigné est le « tarif conforme introuvable dans l'outil en ligne » (30 %), et non le comportement des voyageurs ; un quart des dérogations n'a aucun motif, ce qui empêche toute analyse : c'est un défaut de qualité que le motif obligatoire du modèle de la question 2.1 corrige.
4. **Les réservations sont de plus en plus tardives.** Le délai moyen passe de 18 à 14 jours ; 55 % des billets non utilisés ont été réservés dans les sept jours précédant le départ, au prix moyen le plus élevé (500 € en avion, contre 250 € plus de trois semaines avant).

**L'affirmation du dirigeant de l'agence d'Amiens** (0,5 pt) n'est pas fondée, et sa solution aggraverait le coût des voyages :
- les billets réservés plus de trois semaines avant le départ ne sont que 15 % des billets non utilisés, pour 20 % des billets émis : ils sont **moins** souvent perdus que la moyenne ; ceux de la dernière semaine sont 55 % des billets non utilisés pour 45 % des billets émis ;
- les motifs examinés ne mettent pas en cause la date de réservation : réunions annulées ou déplacées (40 %), retours non utilisés (25 %), doublons dont l'un est réservé hors de l'outil (15 %) ;
- l'interdiction reporterait les réservations vers des délais où le billet d'avion coûte en moyenne 350 € ou 500 € au lieu de 250 € : l'économie sur les billets perdus serait inférieure au surcoût sur tous les autres ;
- les chiffres mêmes sur lesquels il s'appuie ont trois limites (définition, données manquantes, remboursements partiels), et une impression tirée d'un total annuel n'établit aucune cause (`ET-26`, `JUR-D06`).

Conclusion : les leviers sont ailleurs : suivre chaque billet non utilisé et en demander le remboursement ou l'échange, surtout pour les grands clients ; repérer les doublons grâce au référentiel et aux interfaces ; proposer des tarifs modifiables pour les trajets dont la date est incertaine ; alerter le voyageur avant le départ. Leur effet se mesurera dans la chaîne de a).

*2.2 c) – Les deux options de restitution, l'outil décisionnel et la représentation*

**Comparaison selon trois critères** (0,5 pt avec la recommandation), parmi les suivants :

| Critère | Option 1 : tableaux de bord de l'éditeur | Option 2 : outil décisionnel en libre-service |
|---|---|---|
| **Couverture et fiabilité des données** | les seules réservations de l'outil en ligne (68 %) ; ni les réservations faites hors de l'outil, ni les annulations, remboursements et billets non utilisés constatés après le départ, qui sont dans les back-offices : l'option 1 ne peut pas produire l'analyse de a) | toutes les sources, y compris les back-offices ; condition : les interfaces des quatre back-offices propres et le référentiel commun (question 2.1) |
| **Adaptation aux besoins et définitions** | 20 tableaux prédéfinis, avec les définitions de l'éditeur ; aucune analyse propre aux grands clients | tableaux communs et analyses composées par chaque utilisateur, à partir d'indicateurs définis en commun ; risque de définitions concurrentes si la gouvernance fait défaut |
| **Délai, coût et compétences** | 3 mois ; 60 k€ par an, soit 180 k€ sur trois ans ; aucune compétence nouvelle | 9 mois ; 150 k€ puis 50 k€ par an, soit 300 k€ sur trois ans, plus un analyste de données non chiffré ; en contrepartie, les 15 jours-personne d'extraction par trimestre (60 par an) disparaissent |
| **Maîtrise des données** | données et indicateurs dans l'outil de l'éditeur, sous contrat jusqu'en 2029 : dépendance accrue | données du GIE, hébergées dans son nuage, réutilisables pour les grands clients et pour le programme hôtelier |

**Recommandation** : l'**option 2**, parce qu'elle seule couvre les données des back-offices, sans lesquelles l'analyse des billets non utilisés est impossible, et parce qu'elle laisse les données au GIE. L'option 1 peut être tolérée pour quelques mois en transition, si le candidat en dit les limites.

**L'outil décisionnel recommandé** (0,5 pt avec la représentation) n'est pas qu'un logiciel : c'est une démarche qui collecte, intègre et restitue les données pour la décision (`ET-05`, F08 § 6). Ses conditions de réussite dans le cas : des définitions communes (billet non utilisé, réservation hors politique) écrites dans le dictionnaire ; des droits d'accès qui limitent chaque agence à ses clients et chaque grand client à ses données ; un analyste et une formation des utilisateurs ; une gouvernance des données qui arbitre les indicateurs (question 2.3).

**La représentation visuelle** : un **diagramme en barres groupées**, une série de barres par taille d'entreprise cliente et, dans chaque série, une barre pour l'avion et une pour le train, en **billets non utilisés pour 100 billets émis**, axe commençant à zéro, avec la moyenne en ligne de référence. Les barres comparent bien des catégories (F08 § 5) ; le taux neutralise l'effet de taille, alors qu'en nombres les PME paraîtraient aussi touchées que les grands clients ; un second graphique, ou une info-bulle, peut donner la valeur non remboursée. À éviter : le diagramme en secteurs, qui ne croise pas deux dimensions, les valeurs absolues et les effets en trois dimensions.

**Réponses tolérées**
- Autres étapes de la chaîne, si elles couvrent collecte, nettoyage, structuration, analyse et restitution (chargement nommé ETL, base d'analyse) ; autres limites rattachées à l'étape juste.
- Autres constats chiffrés et argumentés (part remboursée du train stable à 60 % ; valeur moyenne d'un billet d'avion non utilisé d'environ 400 €).
- Lecture de la hausse en nombres publiés (+ 9 000), si le candidat signale au moins une des limites.
- Affirmation jugée partiellement fondée, si le candidat montre qu'une interdiction ne viserait que 15 % des billets non utilisés et en mesure le surcoût.
- Tableau à double entrée coloré selon le taux (carte de chaleur) ; barres empilées à 100 % de la valeur par mode, si le candidat justifie le message retenu.

**Erreurs fréquentes**
- *Chaîne incomplète ou réduite à l'outil* (`JUR-D01`, `ET-05`) — l'outil de restitution présenté sans collecte, nettoyage ni règles ; *BI réduite à un simple outil* (`JUR-D02`).
- *Corrélation prise pour une causalité* (`ET-26`) — accepter ou rejeter l'affirmation sur la seule hausse du total, sans le tableau des délais ni les motifs.
- *Données d'avant comparées sans précaution* (`JUR-D06`) — 2024 comparé à 2026 sans la nouvelle définition.
- *Valeurs absolues au lieu de taux* — conclure que les PME perdent autant de billets que les grands clients.
- *Calcul statistique ou manipulation d'outil* (`JUR-T07`) — non demandés.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle, collecte, nettoyage, restitution | définitions et méthode | F08 § 1 | notion de cours |
| Choix d'une représentation, biais, corrélation et causalité | méthode | F08 § 5 | notion de cours |
| Outils décisionnels en principe, critères de choix | définitions | F08 § 6 | notion de cours |

---

### 2.3 – La gouvernance des données des voyages (1,5 point)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.a` « Mettre en place une gouvernance stratégique de la donnée intégrant les enjeux de qualité, de conformité, de sécurité, de valorisation et de cycle de vie des actifs numériques » ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) ». Limites : rôles illustratifs, non normatifs ; valorisation abordée de façon critique. Ni gouvernance du système d'information (dossier 1), ni analyse juridique des données personnelles (bases légales, droits des personnes, obligations des parties).

**Annexes mobilisées** : annexe 2.3 (agence de Vannes, grand client, achats et partenariats, offre aux entreprises, constats de la DSI, déléguée à la protection des données) ; annexe 2.6 (DAMA-DMBOK, RGPD en principe) ; annexe 1.1 (GIE, agences indépendantes, organigramme).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Gouvernance des données définie (rôles, règles, instance) et ses enjeux appliqués au cas ; DAMA-DMBOK situé comme référentiel ; les données des voyages ne sont la « propriété » ni de l'agence ni du GIE | 0,5 |
| 2 | Trois rôles, chacun confié à un acteur du cas, avec sa mission | 0,5 |
| 3 | Deux règles communes, chacune en réponse à une demande de l'annexe 2.3 | 0,5 |

**Réponse attendue**

**La gouvernance des données** (0,5 pt) est l'ensemble des rôles, des règles et des instances qui fixent qui décide de quoi sur les données (définitions, qualité, accès, usages, partage, conservation) pour qu'elles soient fiables, protégées et utilisées conformément aux engagements de l'organisation ; elle traite les données comme un actif (F07 § 8). Le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.6), place la gouvernance au centre de ses onze domaines ; ici, les domaines prioritaires sont les données de référence, la qualité et la sécurité des accès. Dans un GIE de 38 sociétés indépendantes, l'enjeu est d'abord de **valorisation** (programme hôtelier, comparaisons pour les grands clients) et de **confiance** : les trois demandes de l'annexe 2.3 se contredisent parce qu'aucune règle ne dit à qui servent les données. Les profils sont des données personnelles des voyageurs (annexe 2.6) : ni l'agence de Vannes ni le GIE n'en sont « propriétaires » au sens où ils pourraient en disposer librement (F07 § 8.6).

**Trois rôles** (0,5 pt), parmi les suivants :
1. **Propriétaire des données des entreprises clientes et des réservations** : Mme CARVIGNY, responsable de l'offre aux entreprises et des données ; elle fixe les définitions, la qualité attendue, les droits d'accès et les usages autorisés, et répond des données devant l'administratrice.
2. **Intendants des données** : un référent données dans chaque agence ; il crée et tient les fiches de ses clients dans le référentiel, veille à la saisie des motifs de dérogation et corrige les anomalies signalées par la chaîne de traitement.
3. **Comité des données des voyages** : instance qui réunit l'offre aux entreprises et données, la DSI, les achats et partenariats, des dirigeants d'agences désignés par le conseil des membres et, pour avis, la déléguée à la protection des données ; il arrête les règles d'usage et de partage, arbitre les demandes (programme hôtelier, comparaisons sectorielles) et suit la qualité.
4. **Dépositaire technique** : la DSI, qui exploite les outils, applique les droits d'accès et les règles de conservation et de restitution, sans décider des usages.
5. **Conseil et contrôle de la conformité** : Mme FAUCHERAND, déléguée à la protection des données, qui conseille sur les finalités et la minimisation et contrôle leur respect.

**Deux règles communes** (0,5 pt), parmi les suivantes :
1. **Des usages limités à des finalités écrites, et le partage sous forme agrégée** (réponse au grand client, à Mme VARENGUEL et à Mme CARVIGNY) : les données d'une entreprise cliente servent d'abord à la servir (réservation, contrôle, restitution) ; tout autre usage figure sur une liste de finalités approuvée par le comité et communiquée aux clients. La négociation du programme hôtelier et les comparaisons sectorielles se font sur des données agrégées de toutes les agences, sans identifier ni l'entreprise ni le voyageur ; un client peut demander que ses données en soient exclues. Toutes les agences transmettent les nuitées par la chaîne commune, ce qui met fin aux 34 envois dans des formats différents.
2. **Une règle de sortie d'une agence** (réponse à l'agence de Vannes) : à son départ, l'agence reçoit, dans un format ouvert, les données des entreprises clientes qui la suivent, avec l'accord de chacune d'elles ; elle ne reçoit pas des profils « à elle » ; les données qui ne servent plus sont supprimées selon les durées fixées, et celles déjà agrégées dans les analyses communes y restent sous cette forme.
3. **Une règle de qualité et de responsabilité** : toute entreprise cliente est créée dans le référentiel commun par l'intendant de son agence, après recherche par SIREN ; la qualité de chaque domaine est mesurée et présentée chaque trimestre au comité.

**Réponses tolérées**
- Un responsable des données du GIE (Chief Data Officer) à la place du propriétaire, si son rôle est distingué de celui de la DSI (ne pas le confondre avec un directeur du numérique).
- Propriété confiée à l'entreprise cliente pour ses données, et le GIE en dépositaire, si les rôles sont précisés et attribués.
- Règles portant sur la sécurité des accès ou la conservation, si elles répondent à une demande de l'annexe.
- Restitution à l'agence sortante des données de ses clients, si le candidat suppose, et le dit, que le GIE traite ces données pour le compte de l'agence (annexe 2.6, prestataire agissant sur instructions), sans analyse juridique.

**Erreurs fréquentes**
- *« Les données sont la propriété de l'agence » ou « du GIE »* (F07 § 10) — l'agence de Vannes ne peut pas emporter des profils comme un stock.
- *Gouvernance des données confondue avec celle du SI*, ou réduite à la DSI — les rôles sont d'abord métier ; la DSI est au cœur de la gouvernance des données, sans en être le seul acteur (`JUR-G10`).
- *Analyse juridique du RGPD* (`JUR-T07`) — bases légales, droits des personnes et obligations des parties ne sont pas demandés ; *déléguée à la protection des données présentée comme responsable des données* (`ET-29`).
- *Rôles listés sans acteur du cas* (`JUR-T01`) — « nommer un data owner » sans dire qui.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre des domaines de la gestion des données | `dama_dmbok2` ; F07 § 8.2 | en vigueur |
| Règlement (UE) 2016/679 (RGPD) | finalités déterminées, minimisation, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| Rôles de la gouvernance des données ; valeur des données | définitions | F07 § 8.1 et 8.6 | notion de cours |

---

### 2.4 – Le registre partagé des commissions hôtelières (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) », registre partagé et synchronisé, consensus, horodatage, permissionné, distinction avec une base de données distribuée ; `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO ». Limites : aucun développement de registre ni de contrat automatisé ; MiCA en principe, sans analyse juridique ; aucun traitement comptable ou fiscal des jetons.

**Annexes mobilisées** : annexe 2.4 (problème des commissions, proposition de TÉLIOVA, coûts, avis, alternative centralisée) ; annexe 2.6 (MiCA, ISO 22739:2024, RGPD) ; annexe 2.3 (grand client opposé à l'usage de ses nuitées) ; annexe 1.1 (2 100 hôtels, base du programme hôtelier, part des commissions dans le budget du GIE).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Registre partagé défini (copies synchronisées, inscriptions signées et horodatées, blocs chaînés, consensus, permissionné) et distingué d'une base centralisée ; appliqué à la proposition | 0,5 |
| a-2 | Grille d'opportunité appliquée : acteurs qui écrivent, confiance et tiers de confiance, inaltérabilité et oracle, données partageables, volume, coût et adoption | 0,5 |
| a-3 | Comparaison avec l'alternative centralisée (causes traitées, coûts sur trois ans, délai, adoption) ; conclusion argumentée | 0,5 |
| b | Ce que MiCA encadre : émission des jetons par un émetteur agréé ; conservation et échange par un prestataire agréé selon MiCA depuis le 02/07/2026 ; conséquence pratique pour le GIE | 0,5 |

**Réponse attendue**

*2.4 a) – L'opportunité de la proposition de TÉLIOVA*

**Un registre partagé fondé sur une chaîne de blocs** (0,5 pt) est un registre distribué dont chaque participant autorisé (nœud) détient une copie ; les inscriptions, signées par leur auteur et horodatées, sont regroupées en blocs chaînés par leurs empreintes et ajoutées selon une règle de consensus, si bien qu'une inscription passée ne peut plus être modifiée sans que cela se voie. Il permet à des acteurs qui ne se font pas confiance de partager une même information sans dépendre d'un tiers (F11 § 1 ; vocabulaire de l'ISO 22739:2024). Il se distingue d'une base de données centralisée, ou distribuée, tenue sous l'autorité d'un administrateur qui peut la modifier (`ET-08`). La proposition de TÉLIOVA est une chaîne **privée et permissionnée**, dont les nœuds seraient le GIE, TÉLIOVA et quelques groupes hôteliers ; les 1 800 hôtels indépendants et les agences n'y accéderaient que par le portail de TÉLIOVA.

**La grille d'opportunité** (0,5 pt), appliquée au cas (F11 § 2.2) :

| Question de la grille | Réponse dans le cas | Verdict |
|---|---|---|
| Plusieurs acteurs écrivent-ils dans le registre ? | oui : l'outil en ligne inscrit les réservations, les hôtels les arrivées et les départs | favorable |
| Se méfient-ils les uns des autres, sans tiers de confiance accepté ? | en partie : hôtels et GIE se contestent les séjours (1,2 M€), mais la méfiance porte sur les faits déclarés, pas sur la tenue du registre ; le GIE, partie aux contrats, est déjà l'intermédiaire accepté qui facture et encaisse, et un journal horodaté consultable par l'hôtel (annexe 2.4 D) suffit à rendre ses écritures vérifiables ; en pratique, les nœuds seraient surtout le GIE et TÉLIOVA, et tous les autres passeraient par le portail de TÉLIOVA : c'est une plateforme centrale, sous un autre nom | peu favorable |
| Faut-il une inscription inaltérable et horodatée ? | utile pour prouver ce qui a été déclaré et quand ; mais le registre garantit l'inscription, pas la vérité de la donnée : c'est l'hôtel, celui qui paie la commission, qui inscrit le départ ou la non-présentation (40 % des contestations), et un séjour réservé hors de l'outil (20 %) n'y figure jamais ; « il n'y aura plus de contestation » est faux | peu favorable |
| Les données peuvent-elles être partagées ? | le registre copierait chez chaque nœud le nom du voyageur, son entreprise, l'hôtel, les dates et le prix : les groupes hôteliers verraient les séjours chez leurs concurrents, le grand client de l'annexe 2.3 s'y oppose, et des données personnelles inscrites pour toujours se concilient mal avec la minimisation (annexe 2.6) ; il faudrait n'y inscrire que des empreintes | défavorable |
| Le volume et le délai sont-ils compatibles ? | environ 150 000 séjours par an : sans difficulté, et un consensus sans minage limite la consommation d'énergie ; mais ce volume ne demande aucune technologie distribuée | neutre |
| Le coût et l'adoption sont-ils justifiés ? | 400 + 3 × (120 + 40) = 880 k€ sur trois ans, plus 2 000 € de connecteur par hôtel ; le portefeuille de jetons à alimenter d'avance rebute les indépendants (Saint-Malo), les groupes refusent de changer leur règlement mensuel, les agences veulent des euros ; dépendance envers trois partenaires, dont une jeune entreprise créée en 2024 | défavorable |

**Comparaison avec l'alternative centralisée et conclusion** (0,5 pt) : le module de rapprochement de l'éditeur du back-office traite les causes réelles des contestations : un format commun de dépôt des séjours, un rapprochement automatique, le suivi de chaque contestation et un journal horodaté consultable par l'hôtel et l'agence, qui apporte la traçabilité recherchée ; le prélèvement autorisé par l'hôtel raccourcit le délai d'encaissement de 120 jours sans jetons. Il coûte 150 + 3 × 40 = 270 k€ sur trois ans, soit 610 k€ de moins, il est en service en six mois et prolonge un outil que le GIE utilise déjà. Les deux solutions visent le même gain : une partie des 1,2 M€ contestés ou impayés (15 % des 8 M€ facturés) et une grande partie du travail des quatre personnes du rapprochement.

**Conclusion** : la proposition de TÉLIOVA n'est pas opportune aujourd'hui ; la méfiance porte sur la vérité des séjours déclarés, que le registre ne garantit pas (oracle), et les données ne peuvent pas être partagées entre hôtels concurrents, et le règlement en jetons répond à un problème de moyen de paiement que le GIE n'a pas : son problème est la preuve du séjour et le délai. Il est recommandé de retenir l'alternative centralisée, complétée de l'interface proposée par les groupes hôteliers et d'une incitation à réserver dans l'outil, pour réduire les séjours réservés directement auprès des hôtels. Le registre pourrait être réexaminé si le programme était partagé avec d'autres réseaux, sans tiers de confiance commun.

*2.4 b) – Ce que MiCA encadre dans le règlement en jetons*

**MiCA** (0,5 pt), règlement (UE) 2023/1114, applicable depuis le 30/12/2024 et, pour les jetons de monnaie électronique, depuis le 30/06/2024 (annexe 2.6), encadre dans la proposition :
- **l'émission des jetons de monnaie électronique** adossés à l'euro : ce sont des jetons stables qui se réfèrent à une seule monnaie officielle, et leur émetteur doit être agréé comme établissement de crédit ou établissement de monnaie électronique ; le GIE devrait vérifier l'agrément de l'émetteur partenaire de TÉLIOVA ;
- **les services du prestataire** qui conserverait les jetons pour le compte du GIE et des agences et les échangerait contre des euros : ce sont des services sur crypto-actifs, réservés à un prestataire agréé ; depuis le 02/07/2026, seuls les prestataires agréés selon MiCA peuvent exercer, et un ancien enregistrement sous le régime français ne suffit plus ;
- en conséquence, TÉLIOVA, que l'annexe ne présente ni comme émetteur ni comme prestataire agréé, ne pourrait ni émettre, ni conserver, ni échanger elle-même les jetons.

Le règlement ne dit rien de l'opportunité du registre, de sa gouvernance, du contrat automatisé ni des contestations avec les hôtels. Les questions comptables et fiscales des jetons relèvent d'autres règles et ne sont pas demandées.

**Réponses tolérées**
- Critère de la confiance jugé favorable (hôtels et GIE se contestent les séjours), si le candidat montre que le registre ne vérifie pas le départ déclaré par l'hôtel.
- Projet pilote sur 30 hôtels volontaires (groupes hôteliers) recommandé, s'il est assorti de conditions : empreintes seulement dans le registre, règlement en euros, critères d'arrêt.
- Autres questions de grille équivalentes (gouvernance du consortium, intégration au back-office, réversibilité) ; coût sur trois ans omis, si l'écart de coûts est décrit.
- Prestataire nommé par son sigle (PSCA), si l'agrément selon MiCA est précisé.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée* (`ET-08`) ; *« infalsifiable » sans nuance, oubli de l'oracle* (F11 § 2.3) — le registre garantit l'inscription, pas la vérité du départ déclaré par l'hôtel.
- *Projet jugé sans grille ni alternative* (F11 § 6) — technologie présentée comme immédiatement opérationnelle, sans coût, adoption ni gouvernance.
- *Champ de MiCA étendu à des questions qu'il ne traite pas* (`ET-35`) ; *régime français antérieur présenté comme encore valable après le 01/07/2026* (F11 § 6).
- *Développement ou contrat automatisé décrit en détail* (`JUR-T07`) — non demandé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Règlement (UE) 2023/1114 (MiCA) | jetons de monnaie électronique, émetteur agréé, prestataires de services sur crypto-actifs agréés, fin de la période transitoire le 01/07/2026 | `mica` ; F11 § 3 | applicable depuis le 30/12/2024 (jetons stables depuis le 30/06/2024) |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués | `iso_22739_2024` ; F11 § 3.4 | 2e édition, en vigueur |
| Règlement (UE) 2016/679 (RGPD) | minimisation, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |
| Principes, grille d'opportunité, limites des registres distribués | définitions et méthode | F11 § 1 et 2 | notion de cours |

---

### 2.5 – L'intelligence artificielle de détection des comportements anormaux (1 point)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (détection de fraude, analyse comportementale ; limites : faux positifs, biais, explicabilité). Limites : aucun développement d'algorithme ; la politique de sécurité de la plateforme n'est pas à traiter.

**Annexes mobilisées** : annexe 2.5 (fraudes de 2026, module proposé, essai) ; annexe 2.6 (RGPD en principe) ; annexe 1.1 (180 000 voyageurs, centre d'assistance joignable jour et nuit, part des réservations en ligne).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Module situé dans l'apprentissage automatique (score de risque, détection d'anomalies), distingué de l'IA générative ; deux apports appliqués à l'annexe 2.5 | 0,5 |
| 2 | Deux limites appliquées à l'annexe 2.5 (faux positifs et charge, explicabilité et dépendance, données personnelles, fraudes manquées), avec une conséquence | 0,5 |

**Réponse attendue**

**La famille de l'IA** (0,5 pt avec les apports) : le module relève de l'**apprentissage automatique** : il apprend à partir de l'historique le comportement habituel de chaque voyageur et repère ce qui s'en écarte (détection d'anomalies), pour produire un **score de risque** ; il ne produit aucun contenu, à la différence de l'IA générative (F13 § 1 ; `ET-09`).

**Deux apports**, parmi les suivants :
1. **Détecter ce que les règles fixes ne voient pas, avant le départ.** Les règles actuelles n'ont repéré aucun des 120 comptes utilisés en 2026 ; pendant l'essai, le module a signalé 40 des 45 fraudes, bloquées avant l'émission du billet, alors que sept fraudes sur dix étaient découvertes après le départ, 25 jours plus tard en moyenne. Pour 80 k€ par an, il aurait évité l'essentiel (40 fraudes sur 45 à l'essai) des quelque 300 k€ de fraudes facturées aux clients en 2026.
2. **S'adapter à chaque voyageur et aux nouvelles fraudes.** Il compare chaque réservation au comportement propre du voyageur et à celui de l'ensemble des voyageurs des clients de l'éditeur, et repère des combinaisons (appareil nouveau, passager inconnu, délai inhabituel) qu'aucune règle écrite ne décrit ; il sert l'objectif du plan de protéger les données des 180 000 voyageurs et la confiance des clients.

**Deux limites** (0,5 pt), parmi les suivantes :
1. **Beaucoup de faux positifs, et leur coût.** 260 des 300 alertes de l'essai, près de neuf sur dix, visaient des voyageurs de bonne foi ; à raison de 10 minutes par alerte, l'essai a demandé 50 heures au centre d'assistance, et, rapporté aux quelque 650 000 réservations en ligne de l'année, ce serait de l'ordre de 5 000 alertes et 800 heures, de jour comme de nuit ; trente voyageurs ont attendu leur billet plusieurs heures et deux grands clients se sont plaints. Le seuil arbitre entre fraudes manquées et voyageurs bloqués : il doit être fixé par le GIE, pas par l'éditeur.
2. **Un score sans explication.** Le module ne dit pas pourquoi il alerte : le centre d'assistance ne peut ni l'expliquer au voyageur ni corriger une erreur répétée, et le GIE dépend de l'éditeur pour le réglage ; il risque aussi de pénaliser certains profils (voyageurs souvent à l'étranger ou qui se connectent la nuit).
3. **Des données personnelles et une analyse des comportements.** Le module exploite les heures, lieux et appareils de connexion des voyageurs, et le comportement des voyageurs d'autres clients de l'éditeur : il faut en limiter les données à la finalité de détection de la fraude et encadrer leur traitement par l'éditeur dans le contrat (annexe 2.6, en principe).
4. **Il n'est pas infaillible et ne traite pas la cause.** Cinq fraudes ont échappé au module ; les comptes ont été pris par des mots de passe réutilisés ou des faux courriels : la détection complète la protection des comptes, qui relève de la politique de sécurité, sans la remplacer.

**Réponses tolérées**
- Module présenté comme mêlant détection d'anomalies et apprentissage sur des fraudes connues (supervisé), si la distinction avec l'IA générative est faite.
- Apport tiré de l'allègement des contestations de factures par les entreprises clientes.
- Limite tirée de la dépendance envers l'éditeur, sous contrat jusqu'en 2029.

**Erreurs fréquentes**
- *IA générative confondue avec l'apprentissage automatique* (`ET-09`).
- *Opportunités sans limites, ou l'inverse* (`ET-19`) — un module « qui règle la fraude », ou rejeté pour ses seuls faux positifs.
- *Politique de sécurité développée* (`JUR-T07`) — authentification, mots de passe ou mesures techniques des comptes ne sont pas demandés ici.
- *Réponse générale, sans les chiffres de l'essai* (`JUR-T01`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie de l'IA, apprentissage automatique et IA générative | définitions | F13 § 1 | notion de cours |
| Détection de la fraude, faux positifs, biais, explicabilité | usages et risques | F13 § 2 et 3 | notion de cours |
| Règlement (UE) 2016/679 (RGPD) | finalités déterminées, minimisation, prestataire agissant sur instructions, en principe | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

## DOSSIER 3 – RÉPONDRE AUX DEMANDES DE DURABILITÉ DES CLIENTS ET SÉCURISER LA PLATEFORME COMMUNE (13 points)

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
