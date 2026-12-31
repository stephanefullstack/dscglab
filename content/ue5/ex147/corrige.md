# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 147 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.2, feuilles de constats et hiérarchisation des priorités ; § 3.1 et § 3.2, séparation des tâches, habilitations et piste d'audit ; § 5, note de synthèse d'audit), F11 blockchain et cryptoactifs (§ 1, registre distribué, consensus, distinction avec une base de données ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 0 et § 5, typologie des risques et menaces ; § 1, critères de sécurité ; § 2, ISO/IEC 27001:2022 et EBIOS Risk Manager ; § 3, Zero Trust, gestion des identités et des accès, authentification multifacteur, micro-segmentation, shadow IT, indicateurs d'efficacité ; § 4, sauvegardes hors ligne et continuité), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2, cybersécurité défensive et offensive ; § 3, risques ; § 4, gouvernance et charte ; § 5.2, calendrier de l'AI Act), F14 numérique responsable (§ 3, Green IT, sobriété et leviers ; § 4, PUE et indicateurs ; § 5, nuage et centres de données), F15 RGPD opérationnel (§ 4, protection des données dès la conception ; § 5, prestataires ; § 6, violation de données), F06 connaissances (§ 5, signature électronique et niveaux du règlement eIDAS), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1 point, environ 4 minutes et demie), quelques lignes par item suffisent.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit flash des stocks en agence | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2,5 |
| 3.2 Un registre distribué des prix dérogatoires ? | `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 1 |
| 3.3 Les risques du système d'information | `4.1.a` Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA ; `4.1.b` Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers | 3,5 |
| 3.4 L'architecture de confiance du groupe | `4.2.c` Notions d'architecture de confiance (authentification, chiffrement, segmentation) | 3,5 |
| 3.5 Une trajectoire de numérique responsable | `4.3.f` Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et rendre responsable le système d'information** |  | **14** |

Répartition indicative : connaissances (techniques de rédaction d'un diagnostic et d'une note ; critères de valeur ajoutée d'un registre distribué ; typologie et démarche de gestion des risques ; principes d'une architecture de confiance ; leviers d'une transition numérique responsable) environ 2,25 points (les items 3.1-1, 3.3-1, 3.4-1 et 3.5-1, la moitié de l'item 3.2-1) ; analyse des annexes et recommandations environ 11,75 points, soit environ 84 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – L'audit flash des stocks en agence (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse » (constat, risque, recommandation, priorité, échéance ; note bornée, hiérarchisée, adressée à un destinataire). Limites : ni démarche ni méthodologie d'audit, ni critères d'évaluation, ni facteurs de succès d'un audit ; aucune écriture, aucune règle comptable, aucun audit légal, aucune norme d'audit ; aucune valorisation des stocks.

**Annexes mobilisées** : annexe 3.1 (périmètre, point fort de la plateforme, six observations de Mme BRIZARDEL, demande du président) et annexe 1.1 (70 agences de DORMENAC Distribution, progiciel de gestion du négoce, plateforme logistique automatisée depuis 2026, troisième objectif de « Cap Chantier 2032 » : intégrer HALDREVIN).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Techniques de rédaction présentées : diagnostic d'audit (constat factuel et chiffré, cause, risque, recommandation qui traite la cause, priorité, responsable, échéance) ; note de synthèse (destinataire nommé, longueur bornée, appréciation d'ensemble en tête, constats hiérarchisés et non inventaire, faits chiffrés, ton neutre visant les dispositifs, recommandations actionnables, décisions attendues) | 0,5 |
| 2 | Six observations hiérarchisées et classement justifié par l'enjeu (fraude ou perte possible, montants), la fréquence, le lien de cause à effet (les ajustements libres et les comptes d'anciens salariés expliquent ou masquent la démarque, qui en est le symptôme) et la facilité de correction ; les retours ou les inventaires tournants en priorité plus basse, justifiée | 0,5 |
| 3 | Trois diagnostics dont le constat reprend les faits et les chiffres de l'annexe et dont le risque est précis (pertes ou détournements masqués, actes non imputables, stock faux qui fausse le réassort et la disponibilité affichée) | 0,5 |
| 4 | Recommandations qui traitent la cause (motif obligatoire, validation au-delà d'un seuil, état revu ; retrait des comptes et procédure de départ ; rapprochement des totaux et correction tracée), avec priorité et échéance cohérentes avec mai 2029 et le comité de direction de juin 2029 ; un responsable est apprécié | 0,5 |
| 5 | Note de synthèse rédigée, adressée au président, de vingt lignes au plus : appréciation d'ensemble en tête, trois à quatre constats chiffrés et hiérarchisés, actions avec responsable et échéance, décisions attendues ; aucun nom de salarié | 0,5 |

Les items 3 et 4 sont acquis pour trois observations quelconques, isolées ou regroupées, dès lors que chaque diagnostic porte ses cinq rubriques. Un diagnostic sans risque ou sans échéance vaut au plus la moitié de sa part d'item. Une note qui dépasse nettement vingt lignes ou qui recopie les six observations dans l'ordre de l'annexe vaut au plus la moitié de l'item 5.

**Réponse attendue**

*Les techniques de rédaction* (item 1). Un **diagnostic d'audit** présente, pour chaque faiblesse, le **constat** établi sur des faits vérifiables et chiffrés, sa **cause**, le **risque** qu'il fait courir, la **recommandation** qui traite la cause et non le symptôme, la **priorité**, le **responsable** et l'**échéance** (F10 § 1.2). Une **note de synthèse** s'adresse à un **destinataire** nommé, en une longueur **bornée** ; elle commence par l'**appréciation d'ensemble**, **hiérarchise** trois à cinq constats au lieu de tout inventorier, s'appuie sur des **faits chiffrés**, garde un ton **neutre** qui vise les dispositifs et non les personnes, formule des **recommandations actionnables** (un verbe, un responsable, une échéance) et dit les **décisions attendues** du lecteur (F10 § 5).

*La hiérarchie des six observations* (item 2).

| Rang | Observation | Justification |
|---|---|---|
| 1 | **O2 – Ajustements de stock libres** | environ 600 vendeurs peuvent modifier le stock sans motif ni validation ; 36 000 diminutions en 2028, environ 1,6 M€ au prix d'achat ; personne ne revoit : une perte, une erreur ou un détournement peuvent être effacés du stock sans trace de leur cause ; c'est la faiblesse qui rend possibles toutes les autres |
| 2 | **O5 – Comptes d'anciens salariés actifs** | 80 comptes sur 1 000 (8 %), dont 5 utilisés après le départ, notamment pour des ajustements : des actes non imputables ; correction rapide et peu coûteuse |
| 3 | **O6 – Démarque inconnue en forte hausse** | 1,5 M€ en 2026, 3,0 M€ en 2028 : doublée en deux ans ; c'est le **symptôme** et la mesure de l'enjeu ; la concentration (dix agences pour la moitié) et la coïncidence avec les agences qui ajustent le plus orientent les contrôles, sans prouver une causalité |
| 4 | **O3 – Transferts non rapprochés** | 800 lignes sur 40 000 (2 %) en écart en mars 2029, corrigées à la main par l'agence sans retour à la plateforme : des écarts entre deux logiciels se transforment en démarque, et personne ne sait si la perte est à la plateforme, dans le camion ou à l'agence |
| 5 | **O1 – Inventaires tournants abandonnés** | 35 agences sur 70 seulement ont fait tous leurs comptages, dix aucun : le contrôle qui détecterait les écarts en cours d'année n'existe que dans la moitié des agences ; il devient utile une fois les ajustements maîtrisés |
| 6 | **O4 – Retours remis en rayon sans contrôle** | 30 retours sur 300 (10 %) sans vente d'origine, 20 articles incomplets : dans l'échantillon des dix agences visitées : risque réel de remboursements indus, probablement présent dans toutes les agences, mais sans montant connu et corrigible par une règle simple (retour rattaché à la vente d'origine) ; à traiter après les accès et les ajustements |

*Les trois diagnostics* (items 3 et 4).

| | Constat (annexe 3.1) | Risque | Recommandation | Priorité, responsable et échéance |
|---|---|---|---|---|
| **C1 – Des ajustements de stock sans motif, sans validation et sans revue** (O2, avec O6) | environ 600 vendeurs peuvent saisir un ajustement ; environ **48 000** en 2028, dont **trois sur quatre** diminuent le stock, pour environ **1,6 M€** au prix d'achat ; ni motif, ni validation, ni état ; neuf des dix agences qui concentrent la moitié de la démarque (**3,0 M€** en 2028, contre 1,5 M€ en 2026) sont parmi celles qui ajustent le plus | pertes, erreurs ou détournements **effacés du stock** sans trace de leur cause ; aucune séparation entre celui qui vend et celui qui corrige le stock ; stock faux qui fausse le réassort, la disponibilité affichée aux installateurs et la mesure de la démarque | **droit d'ajuster retiré aux vendeurs** et réservé au responsable d'agence ou à son adjoint ; **motif obligatoire** choisi dans une liste (casse, erreur de saisie, vol constaté) ; **validation** par le responsable régional au-delà d'un seuil ; **état mensuel** des ajustements par agence et par auteur, revu par le responsable d'agence et par le contrôle de gestion (F10 § 3.1 et § 3.2) ; contrôle approfondi dans les dix agences qui concentrent la démarque | **priorité 1** ; directeur des agences, direction des systèmes d'information pour les droits et l'état ; droits et motif en **juin 2029** ; état mensuel revu dès juillet 2029 ; contrôle des dix agences avant septembre 2029 |
| **C2 – Des comptes d'anciens salariés toujours actifs** (O5) | **80** comptes sur environ **1 000** (8 %) appartiennent à des salariés partis ; **5** ont servi après le départ, notamment pour des ajustements ; départs signalés « quand on y pense » | actes faits sous l'identité d'un absent, donc **non imputables** ; accès indu aux prix nets et aux données des installateurs, que le RGPD impose de protéger par des mesures adaptées (annexe 3.6) | **désactivation immédiate** des 80 comptes et examen des cinq utilisations après départ ; **procédure arrivées, mobilités, départs** : la sortie enregistrée par les ressources humaines déclenche le retrait des droits le jour même ; **revue semestrielle** des comptes et des droits par chaque responsable d'agence | **priorité 1** (correction rapide, risque immédiat) ; direction des systèmes d'information et responsables d'agence ; désactivation en **mai 2029** ; procédure en **septembre 2029** ; première revue en **décembre 2029** |
| **C3 – Des transferts de la plateforme non rapprochés** (O3) | environ **40 000** lignes de transfert par mois ; **800** (2 %) en écart en mars 2029 ; quantité reçue corrigée à la main par l'agence, sans information de la plateforme ; aucun rapprochement des totaux expédiés et reçus | écarts transformés en démarque **sans cause connue** (plateforme, camion ou agence) ; erreurs ou détournements pendant le transport non détectés ; deux logiciels durablement discordants | **rapprochement quotidien** des quantités expédiées et reçues, édité par l'interface ; tout écart **tracé** (auteur, motif) et **signalé à la plateforme**, qui l'analyse avant toute correction ; suivi mensuel du taux de lignes en écart par agence | **priorité 2** (enjeu réel mais circonscrit, correction plus longue) ; directrice ou directeur de la logistique et direction des systèmes d'information ; rapprochement en **septembre 2029** ; analyse des causes fin **2029** |

Points d'appui de la correction :
- le **point fort** (inventaire permanent de la plateforme, écarts sous 0,5 %) montre que l'outil sait tenir un stock juste : le problème des agences tient aux droits et aux contrôles, non à l'outil ;
- la démarque est le **symptôme** : un candidat qui en fait un « constat » doit en rechercher la cause (ajustements, transferts, comptages) ; la coïncidence entre agences à forte démarque et agences qui ajustent le plus est une **corrélation** qui oriente les contrôles, non une preuve ;
- les recommandations portent sur les droits, les traces et les contrôles du SI, sans valorisation des stocks ni écriture.

*La note de synthèse* (item 5). Exemple de note (vingt lignes au plus) :

<!-- note -->
À : M. Édouard DORMENAC, président — De : la direction administrative et financière — Mai 2029
Objet : audit flash des stocks des 70 agences de DORMENAC Distribution (2028)

Appréciation d'ensemble : nos stocks d'agence ne sont plus maîtrisés. La démarque inconnue a doublé en deux ans (1,5 M€ en 2026, 3,0 M€ en 2028), et nos contrôles ne permettent pas d'en connaître la cause : chacun peut modifier le stock sans laisser de trace.

Ce qui est grave :
1. environ 600 vendeurs peuvent corriger le stock sans motif ni validation : 36 000 baisses en 2028, environ 1,6 M€, jamais revues.
2. 80 comptes d'anciens salariés restent actifs ; cinq ont servi après le départ.
3. 2 % des transferts de la plateforme arrivent avec un écart, corrigé à la main sans contrôle.
La plateforme, elle, tient un stock juste (écarts sous 0,5 %) : l'outil n'est pas en cause.

Ce que nous faisons :
- comptes des anciens salariés fermés en mai ; retrait des droits au départ dès septembre (DSI) ;
- ajustements réservés aux responsables d'agence, avec motif, dès juin ; état mensuel revu (directeur des agences) ;
- rapprochement quotidien des transferts en septembre (logistique, DSI).

Décisions attendues en juin : valider ces règles et un contrôle approfondi des dix agences qui font la moitié de la démarque.
<!-- /note -->

**Réponses tolérées**
- Autre hiérarchie, si elle est justifiée par l'enjeu, la cause et la facilité de correction (par exemple O5 en premier, correction immédiate ; O1 avant O3).
- Autre choix de trois observations (par exemple les inventaires tournants : comptages simplifiés aux heures creuses, suivi du taux de réalisation par agence ; ou les retours : retour obligatoirement rattaché à la vente d'origine, contrôle de l'état par un second salarié), si chaque diagnostic porte ses cinq rubriques et s'appuie sur les chiffres de l'annexe.
- Démarque traitée comme constat, si sa cause est recherchée et la recommandation porte sur les contrôles qui la font baisser.
- Note de synthèse présentée en paragraphes, sans intertitres, si elle reste hiérarchisée et dans la borne.

**Erreurs fréquentes**
- *Observations recopiées sans hiérarchie ni risque* ; note qui reprend les six observations dans l'ordre de l'annexe (`JUR-T03` analyser et argumenter, ne pas décrire ; `JUR-S07` note de synthèse concise).
- *Recommandations qui traitent le symptôme* (« sensibiliser les vendeurs », « faire baisser la démarque ») sans traiter la cause, ou sans responsable ni échéance (`JUR-T01` contextualiser chaque notion).
- *Démarche d'audit décrite* à la place du diagnostic et de la note demandés, ou *audit du SI confondu avec l'audit légal* (valorisation des stocks, écritures) (`JUR-T07` répondre à la seule question posée ; `ET-34` audit du SI confondu avec l'audit légal).
- *Corrélation prise pour une causalité* : affirmer que les ajustements « sont » des vols (`ET-26` corrélation et causalité confondues).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit et note de synthèse | constat, cause, risque, recommandation, priorité, responsable, échéance ; note bornée, hiérarchisée, adressée à un destinataire | F10 § 1.2 et § 5 | notion de cours |
| Séparation des tâches, habilitations et piste d'audit | validation par une autre personne, revue des droits, motif et trace des modifications | F10 § 3.1 et § 3.2 | notion de cours |
| RGPD | sécurité des données des installateurs | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.2 – Un registre distribué des prix dérogatoires ? (1 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain » (besoin réel ou effet de mode, alternative centralisée, intégration au progiciel, données personnelles, consommation énergétique). Limites : ni cryptoactifs ni jetons, ni typologie des applications ; aucun développement de chaîne de blocs ; aucune écriture ; aucun droit de la concurrence.

**Annexes mobilisées** : annexe 3.2 (circuit des prix dérogatoires, constats de la direction des achats, fonction inutilisée du progiciel, proposition de TRESSALYS), annexe 3.6 (ISO 22739:2024, RGPD) et annexe 1.1 (650 fabricants, progiciel de gestion du négoce qui gère les achats et les prix).

**Barème indicatif (1 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critères de valeur ajoutée présentés (plusieurs acteurs qui écrivent ; absence de confiance ou de tiers accepté ; besoin d'une preuve horodatée et inaltérable ; données partageables ; volume, intégration, coût et énergie ; sinon, une base centralisée suffit ; ISO 22739 n'en fixe que le vocabulaire) et besoin réel apprécié : deux parties écrivent, mais les litiges viennent d'accords dispersés et non rattachés aux ventes, non d'un manque de confiance ; trois fabricants sur 180, 5 % des accords | 0,5 |
| 2 | Alternative centralisée proposée (fonction du progiciel : numéro d'accord, quantités, durée, rattachement de chaque vente, échange mensuel de fichiers avec les fabricants) ; deux limites ou coûts justifiés (540 k€ contre 90 k€ sur trois ans, pour au mieux 20 k€ d'abandons évités par an ; nœuds exploités par TRESSALYS ; données personnelles inscrites de façon inaltérable ; intégrité de l'inscription et non vérité de l'accord) ; recommandation motivée | 0,5 |

**Réponse attendue**

*Critères et besoin réel* (item 1). Un **registre distribué** est **répliqué entre les nœuds** de plusieurs participants et mis à jour selon une règle de **consensus**, sans administrateur unique ; chaque inscription, horodatée et chaînée aux précédentes, est pratiquement inaltérable ; une **base centralisée** est tenue par un administrateur auquel les utilisateurs font confiance (F11 § 1). ISO 22739:2024 n'en fixe que le **vocabulaire** (annexe 3.6). Sa valeur ajoutée se juge par une grille (F11 § 2.2) : plusieurs acteurs écrivent-ils dans le même registre ? se défient-ils, sans tiers de confiance accepté ? faut-il une preuve horodatée et inaltérable ? les données peuvent-elles être partagées ? le volume, l'intégration, le coût et l'énergie sont-ils compatibles ? Si l'une des deux premières réponses est négative (un seul acteur écrit, ou les acteurs se font confiance ou acceptent un tiers de confiance), une base centralisée suffit.
- **Deux parties écrivent**, le fabricant (l'accord) et le groupe (les ventes) : la première condition est en partie remplie ;
- mais les **litiges** (1 M€ contestés, 400 k€ abandonnés en 2028) viennent d'**accords introuvables**, dispersés dans les messageries, sur trente portails et dans des tableurs, et de ventes **non rattachées** à un accord : c'est un problème d'organisation et de données, non de défiance entre partenaires : les fabricants ont remboursé sans contestation environ 11 M€ sur 12, la relation fonctionne ;
- l'**effet de réseau** manque : **trois fabricants sur 180**, **5 %** des accords, et les deux premiers fabricants de pompes à chaleur refusent.

*Alternative, limites et recommandation* (item 2).
- **Alternative centralisée** : mettre en service la **fonction de gestion des accords du progiciel** : chaque accord reçoit un numéro, ses quantités et sa durée ; chaque vente au prix dérogatoire est **rattachée** à l'accord au moment de la vente ; la demande de remboursement est produite par le progiciel avec la référence de l'accord ; un **échange mensuel de fichiers** avec les fabricants volontaires permet de rapprocher les deux listes ; les accords reçus par courriel sont saisis dans le progiciel avant toute vente.
- **Limites ou coûts** (deux attendues) :
  - **le coût** : registre 90 + 3 × 150 = **540 k€** sur trois ans, contre 60 + 3 × 10 = **90 k€** pour la fonction du progiciel, six fois moins ; avec 5 % des accords, le registre éviterait au mieux 5 % des 400 k€ abandonnés, soit environ **20 k€ par an** ;
  - **une décentralisation de façade** : TRESSALYS exploiterait les nœuds des fabricants qui n'en veulent pas ; la confiance repose alors sur un tiers, une jeune entreprise dont le groupe dépendrait ;
  - **les données personnelles** : le nom de l'installateur, souvent un artisan en nom propre, et l'adresse du chantier, chez un particulier, seraient inscrits dans un registre inaltérable partagé, à rebours de la minimisation et de la durée de conservation limitée (annexe 3.6) ;
  - **l'intégrité n'est pas la vérité** : le registre prouve qu'une inscription n'a pas changé, non que la vente rattachée à l'accord est juste ; une erreur de saisie deviendrait inaltérable (F11 § 2.3).

**Recommandation** : **ne pas retenir** le registre de TRESSALYS et mettre en service la **fonction du progiciel**, avec une règle simple : aucune vente au prix dérogatoire sans numéro d'accord. Le registre distribué serait à réexaminer si une démarche de la profession réunissait de nombreux distributeurs et fabricants, chacun exploitant son nœud, et si seules des empreintes des accords, sans donnée personnelle, étaient inscrites.

**Réponses tolérées**
- Essai limité aux trois fabricants intéressés, si le candidat le conditionne à des nœuds exploités par les participants, à l'absence de données personnelles inscrites et à la mise en service préalable de la fonction du progiciel.
- Alternative fondée sur un portail d'échange des accords entre le groupe et les fabricants, relié au progiciel, si elle est centralisée et rattache chaque vente à un accord.
- Mention, en une phrase, d'un consensus économe en énergie (validation entre membres identifiés, sans calcul intensif) comme point non bloquant.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données partagée*, ou présentée comme garantissant la justesse des accords inscrits (`ET-08` blockchain confondue avec une base de données distribuée).
- *Avantages sans limites* : promesse de « régler tous les litiges » acceptée sans examen du besoin ni de l'adhésion des fabricants (`ET-19` opportunités sans risques).
- *ISO 22739 présentée comme une norme d'exigences ou certifiable* ; développement technique, jetons ou droit de la concurrence — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, grille d'opportunité, limites | nœuds, consensus, inaltérabilité ; plusieurs acteurs qui écrivent sans se faire confiance ; base centralisée ; données saisies, données personnelles, coût, intégration | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | minimisation, durée de conservation limitée | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – Les risques du système d'information (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.a` « Détecter, évaluer et traiter les risques associés aux systèmes d'information, en intégrant les dimensions réglementaires, éthiques et technologiques, y compris les apports de l'IA » (démarche de détection, d'évaluation et de traitement, cotation, traitement, apports et limites de l'IA) ; `4.1.b` « Typologies des risques SI : cybermenaces, défaillances opérationnelles, risques réglementaires et métiers » (classement, cartographie probabilité × impact). Limites : aucune qualification pénale, aucune sanction, aucune analyse juridique ; aucun système d'IA classé dans une catégorie de risque ; aucun test technique de sécurité ; ni analyse d'impact sur l'activité ni ateliers détaillés d'une méthode ; l'architecture des accès relève de la question 3.4.

**Annexes mobilisées** : annexe 3.3 (cinq situations, échelle de cotation et zones), annexe 3.6 (RGPD, AI Act, ISO/IEC 27001:2022, EBIOS Risk Manager) et annexe 1.1 (31 000 installateurs clients, 18 agences d'HALDREVIN, progiciel de négoce depuis 2015, commande en ligne à 18 % du chiffre d'affaires).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Typologie présentée (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier) et démarche décrite : détection (veille, incidents, signalements, enquêtes, supervision), évaluation (probabilité × impact sur une échelle commune, cartographie), traitement (réduire, éviter, transférer, accepter ; responsable, échéance, suivi), en intégrant les dimensions réglementaires (RGPD, AI Act), éthiques (loyauté envers les clients, usage responsable de l'IA) et technologiques ; une méthode comme EBIOS Risk Manager citée en principe | 0,5 |
| 2 | Cinq situations classées selon la typologie, chacune formulée comme un événement (cause → événement → conséquence) ; un classement double est accepté s'il est argumenté | 0,5 |
| 3 | Cotations justifiées par l'échelle de l'annexe et placement sur la cartographie : S1, S2 et S3 en zone rouge (12), S4 (8) et S5 (8) en zone orange | 0,5 |
| 4 | Traitement de S1, les faux courriels aux installateurs : mesures techniques, organisationnelles et humaines appliquées (protection du nom de domaine et authentification des courriels du groupe, coordonnées bancaires figées sur les factures et jamais modifiées par courriel, information des installateurs, recherche de l'origine de la fuite, notification si des données personnelles ont fuité) | 0,5 |
| 5 | Traitement de S2, le rançongiciel : sauvegardes isolées et hors ligne, restaurations testées, séparation du réseau d'HALDREVIN, plan de continuité des agences en mode dégradé | 0,5 |
| 6 | Traitement de S3, l'IA générative des vendeurs : interdiction des données identifiantes et des prix nets dans les outils grand public, outil d'IA fourni et encadré par le groupe, charte, formation à la maîtrise de l'IA, relecture humaine de tout devis | 0,5 |
| 7 | Apports de l'IA (détection des courriels frauduleux et des comportements anormaux, alerte sur les changements de coordonnées, contrôle de vraisemblance des tarifs, outil d'IA encadré) et limites (faux positifs et faux négatifs, attaques elles-mêmes augmentées par l'IA, hallucinations, explicabilité, données à protéger, contrôle humain nécessaire) | 0,5 |

Les items 4 à 6 sont acquis si le traitement porte sur les trois situations de la zone rouge, quelle que soit la cotation exacte retenue ; un traitement qui se réduit à l'achat d'un outil vaut au plus la moitié de l'item. Une cotation différente d'un niveau est acceptée si elle est justifiée par l'échelle ; si elle modifie les trois risques les plus élevés, les items 4 à 6 sont appréciés sur les trois risques retenus par le candidat.

**Réponse attendue**

*Typologie et démarche* (item 1). Un risque lié au SI est un **événement redouté**, décrit par sa **cause** et sa **conséquence**, apprécié par sa **probabilité** et son **impact**. On distingue (F12 § 0 et § 5) :
- la **cybermenace** : un acte malveillant contre le SI ou ses utilisateurs (hameçonnage, usurpation, fraude au changement de coordonnées bancaires, rançongiciel), aujourd'hui rendu plus crédible par l'IA ;
- la **défaillance opérationnelle** : une panne, une erreur, une obsolescence ou la défaillance d'un prestataire qui interrompt ou fausse le service ;
- le **risque réglementaire** : un manquement à une règle applicable, ici le RGPD ou l'AI Act (annexe 3.6) ;
- le **risque métier** : une atteinte à l'activité, aux clients, à la marge ou à la réputation, née de l'usage du SI.

La **démarche** suit trois temps : **détecter** (veille sur les menaces, signalements des clients et des salariés, incidents, enquêtes d'usage, supervision du SI) ; **évaluer** (cotation de la probabilité et de l'impact sur une échelle commune, cartographie, priorités) ; **traiter** (réduire, éviter, transférer, accepter, avec un responsable, une échéance et un suivi du risque résiduel). Elle intègre trois dimensions : **réglementaire** (sécurité des données personnelles, notification d'une violation, maîtrise de l'IA), **éthique** (loyauté envers les installateurs exposés à la fraude, usage responsable de l'IA, transparence) et **technologique** (sauvegardes, segmentation, obsolescence). Une méthode comme **EBIOS Risk Manager** (annexe 3.6) structure cette appréciation, notamment par l'écosystème (prestataires, clients) ; ISO/IEC 27001:2022 en fait un processus d'amélioration continue (F12 § 2).

*Classement et cotation des cinq situations* (items 2 et 3).

| Situation (cause → événement → conséquence) | Type | Probabilité | Impact | Niveau et zone |
|---|---|---|---|---|
| **S1 – De faux courriels détournent les paiements des installateurs** : adresse proche de celle du groupe, données de commandes réelles → installateurs qui paient sur un faux compte → pertes chez les clients, confiance atteinte, fuite de données probable | cybermenace (usurpation, fraude au changement de coordonnées bancaires) ; dimension métier et éthique | **4** : trois vagues en trois mois, « plusieurs fois par an » | **3** : de nombreux clients touchés (soixante signalements), 210 k€ perdus, données de commandes probablement compromises | **12, rouge** |
| **S2 – Un rançongiciel arrête des agences** : sauvegardes sur le même réseau, réseau relié à celui du groupe → chiffrement des serveurs et des sauvegardes → agences arrêtées, données perdues, propagation possible au groupe | cybermenace, avec une défaillance opérationnelle (sauvegardes non isolées) | **3** : déjà arrivé dans le groupe en octobre 2028, cause non corrigée | **4** : 18 agences en mode dégradé pendant quatre jours, livraisons arrêtées, environ 0,6 M€ de chiffre d'affaires perdu, neuf jours de données perdus | **12, rouge** |
| **S3 – Des données de clients confiées à un assistant d'IA grand public** : comptes personnels gratuits, aucun outil fourni → prix nets et coordonnées réutilisables par le fournisseur, contenu inventé dans un devis → manquement à la protection des données, fuite de prix confidentiels, devis faux | risque réglementaire (RGPD, maîtrise de l'IA) et risque métier (confidentialité des prix, qualité des devis) ; dimension éthique | **4** : se produit déjà chaque semaine, pour un vendeur sur trois | **3** : atteinte à des données personnelles d'installateurs et de particuliers ; prix nets exposés | **12, rouge** |
| **S4 – Le progiciel de négoce privé de correctifs** : fin du support après le 31/12/2031, passage à la version courante long et souvent retardé → progiciel exploité sans correctifs de sécurité → vulnérabilité du cœur du SI (achats, stocks, ventes, prix, facturation) | défaillance opérationnelle (obsolescence, dépendance à l'éditeur) | **2** : possible dans les trois ans (un projet sur trois dépasse d'un an, ce qui conduirait au-delà de fin 2031) | **4** : toutes les agences dépendent du progiciel | **8, orange** |
| **S5 – Un prix erroné publié en ligne** : import d'un tableur sans contrôle de vraisemblance → borne au dixième de son prix pendant six heures → 90 commandes honorées à perte | risque métier (marge, image), né d'une défaillance opérationnelle | **4** : deux erreurs en 2028, une en avril 2029 : plusieurs fois par an | **2** : quelques clients, perte d'environ 60 k€ (moins de 100 k€) | **8, orange** |

*Le traitement des trois risques de la zone rouge* (items 4 à 6).

| Risque | Option | Mesures (dimensions) | Responsable et échéance |
|---|---|---|---|
| **S1 – Faux courriels** (item 4) | réduire | **technologique** : protéger le nom de domaine du groupe et authentifier ses courriels pour que les messageries des clients rejettent les imitations ; surveiller les noms de domaine proches ; **organisationnelle** : coordonnées bancaires du groupe imprimées sur chaque facture émise par la plateforme agréée et **jamais modifiées par courriel** ; numéro d'appel unique pour vérifier toute demande ; **humaine et éthique** : prévenir sans délai les 31 000 clients (courriel, comptoirs, site), accompagner les sept installateurs victimes ; **réglementaire** : rechercher l'origine des données de commandes et, si une violation est établie, la notifier à l'autorité de contrôle dans les 72 heures (annexe 3.6) | direction des systèmes d'information et direction commerciale ; information des clients en mai 2029, protection du nom de domaine en juin 2029 |
| **S2 – Rançongiciel** (item 5) | réduire, puis transférer le risque résiduel | **sauvegardes isolées** du réseau, dont une copie hors ligne et non modifiable, pour HALDREVIN comme pour le groupe ; **restaurations testées** chaque trimestre ; **séparation** du réseau d'HALDREVIN de celui du groupe (question 3.4) ; **plan de continuité** des agences (vente au comptoir en mode dégradé, liste des clients et des prix consultable hors ligne) et **plan de reprise** avec une durée d'interruption et une perte de données maximales fixées ; correctifs de sécurité appliqués ; une cyberassurance peut couvrir le risque résiduel | direction des systèmes d'information et équipe informatique d'HALDREVIN ; sauvegardes isolées avant septembre 2029, premier test de restauration avant fin 2029 |
| **S3 – IA générative grand public** (item 6) | réduire (éviter pour les données identifiantes) | **réglementaire** : interdire la saisie de prix nets et de données identifiantes dans les outils grand public, conformément à la minimisation et à la sécurité des données (annexe 3.6) ; **technologique** : fournir un **assistant d'IA sous contrat**, sans réutilisation des données, hébergé dans l'Union européenne, avec un modèle de devis ; **humaine** : **charte** d'usage de l'IA et **formation** des vendeurs à la maîtrise de l'IA, obligatoire depuis le 2 février 2025 (annexe 3.6 ; F13 § 4) ; **éthique** : relecture humaine de tout devis avant envoi, responsabilité du vendeur maintenue | direction commerciale, direction des systèmes d'information et personne chargée de la protection des données ; interdiction et charte en juin 2029, outil encadré fin 2029 |

S4 et S5, en zone orange, sont à traiter dans l'année : calendrier du passage à la version courante avec une marge avant fin 2031 et suivi en comité de direction (S4) ; contrôle de vraisemblance des prix importés et validation à deux personnes au-delà d'un écart (S5).

*Ce que l'IA peut apporter, et ses limites* (item 7).
- **Apports** : des outils d'**apprentissage automatique** repèrent les courriels frauduleux et les noms de domaine imitant le groupe ; une **analyse des comportements** détecte des connexions ou des chiffrements de fichiers inhabituels, signe d'un rançongiciel en cours ; un **contrôle de vraisemblance** signale un prix importé très éloigné du prix habituel (S5) ; une **IA générative encadrée** aide les vendeurs sans exposer les données (S3) (F13 § 2).
- **Limites** : les **fausses alertes** et les **attaques non vues** (une alerte est une probabilité, non une preuve) ; les attaquants utilisent eux aussi l'IA pour écrire des courriels sans fautes et imiter une signature ; l'IA générative **invente** des contenus plausibles (la puissance inventée de S3) ; les outils doivent être **expliqués** et nourris de données que le groupe doit protéger ; aucune IA ne remplace les mesures simples (sauvegardes isolées, coordonnées figées, contre-appel). Elle reste sous **contrôle humain** (F13 § 3).

**Réponses tolérées**
- S1 classée aussi en risque métier (confiance des clients) ou S5 en défaillance opérationnelle, si le classement est argumenté.
- Cotation de S5 à 3 en probabilité (niveau 6, zone orange), si elle est justifiée : la zone et les trois risques les plus élevés ne changent pas.
- Cotation de S4 à 3 en probabilité (fin du support certaine, retard fréquent) : zone rouge, si elle est justifiée ; le candidat traite alors quatre risques ou en retient trois de façon motivée.
- Mention de la responsabilité du fournisseur de l'outil d'IA comme prestataire traitant des données pour le compte du groupe, en principe.
- Mention de l'obligation de transparence de l'AI Act si l'assistant rédige des contenus remis aux clients, en principe.

**Erreurs fréquentes**
- *Typologie récitée sans cotation ni traitement*, ou risques formulés comme des thèmes (« la cybersécurité ») plutôt que comme des événements (`JUR-T01` contextualiser chaque notion ; `JUR-T03` analyser et argumenter, ne pas décrire).
- *IA présentée comme infaillible*, ou solution unique à tous les risques (`ET-19` opportunités sans risques) ; *IA générative confondue avec l'apprentissage automatique* (`ET-09` IA générative confondue avec l'apprentissage automatique).
- *Usage d'outils non approuvés réduit à une faute individuelle*, sans offre officielle ni charte (`JUR-S07` SI fantômes et BYOD).
- *Qualification pénale de la fraude*, sanction, test technique ou classement de l'assistant dans une catégorie de risque de l'AI Act — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Typologie des risques du SI, cotation et traitement | cybermenaces, défaillances, risques réglementaires et métiers ; probabilité, impact, options de traitement ; menaces augmentées par l'IA ; sauvegardes hors ligne | F12 § 0, § 4 et § 5 | notion de cours |
| EBIOS Risk Manager | méthode d'appréciation des risques numériques, en principe | `ebios_rm_1_5` ; F12 § 2 | version 1.5 (2024) |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, amélioration continue | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Intelligence artificielle | apprentissage automatique et IA générative ; cybersécurité défensive et offensive ; hallucination, confidentialité ; charte et formation | F13 § 1 à § 4 | notion de cours |
| AI Act | maîtrise de l'IA depuis le 02/02/2025 ; transparence depuis le 02/08/2026 ; aucun système classé | `ai_act`, `omnibus_numerique_ia` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | minimisation, sécurité, notification d'une violation sous 72 heures | `rgpd` ; F15 § 4 et § 6 | applicable depuis le 25/05/2018 |

---

### 3.4 – L'architecture de confiance du groupe (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.c` « Notions d'architecture de confiance (authentification, chiffrement, segmentation) » (modèle Zero Trust comme cadre d'architecture, authentification forte, accès conditionnel, micro-segmentation, chiffrement, signature électronique au sens du règlement eIDAS, indicateur d'efficacité). Limites : aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; ni politique de sécurité ni rôles de sécurité.

**Annexes mobilisées** : annexe 3.4 (architecture actuelle, résumé de la doctrine Zero Trust, demande de M. SORVANDE), annexe 3.6 (Zero Trust, eIDAS, ISO/IEC 27001:2022, RGPD) et annexe 1.1 (88 agences ouvertes de 7 h à 18 h, 140 technico-commerciaux itinérants, 120 chauffeurs-livreurs, 31 000 clients, plateforme automatisée, rachat d'HALDREVIN).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Principes présentés : Zero Trust comme cadre d'architecture et non produit (aucune confiance liée à la place dans le réseau, chaque accès vérifié selon l'identité, l'équipement et le contexte, moindre privilège, surveillance continue, démarche progressive) ; authentification forte (deux facteurs de nature différente) ; accès conditionnel ; micro-segmentation contre les déplacements d'un attaquant ; chiffrement des données stockées et des échanges ; signature électronique et ses niveaux | 0,5 |
| 2 | Authentification des vendeurs au comptoir et des technico-commerciaux : comptes nominatifs, fin de la session commune, facteur de possession rapide au comptoir (badge personnel) sans ralentir l'affluence, second facteur pour les accès itinérants | 0,5 |
| 3 | Authentification des chauffeurs-livreurs et des installateurs clients : terminal verrouillé et lié à son chauffeur avec un code personnel ; comptes nominatifs par salarié de l'installateur, gérés par le dirigeant, second facteur pour les opérations sensibles | 0,5 |
| 4 | Deux règles d'accès conditionnel précises (par exemple la télémaintenance des automates ouverte à la demande, pour une durée limitée, par compte nominatif et limitée à la zone des automates ; un accès itinérant autorisé seulement depuis un portable du groupe chiffré et à jour ; une commande livrée à une nouvelle adresse qui exige une nouvelle authentification) | 0,5 |
| 5 | Segmentation du réseau (zones des agences, de la plateforme et des automates, du siège et des serveurs, d'HALDREVIN, des visiteurs ; échanges limités au nécessaire) et chiffrement (portables, terminaux, échanges, sauvegardes) appliqués aux faits de l'annexe | 0,5 |
| 6 | Signature des devis : signature électronique avancée au sens du règlement eIDAS (signataire identifié, lien univoque, modification ultérieure détectable), horodatage, version figée ; signature qualifiée non nécessaire pour un devis courant | 0,5 |
| 7 | Un indicateur d'efficacité complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les principes d'une architecture de confiance* (item 1). Le **modèle Zero Trust** est un **cadre d'architecture**, et non un produit : être dans le réseau ne donne droit à **aucune confiance** ; **chaque accès** est vérifié selon l'**identité** de l'utilisateur, l'**état de son équipement** et le **contexte**, autorisé pour le **seul besoin** (moindre privilège), puis **surveillé** ; il se met en place **par étapes** et complète la défense en profondeur (annexes 3.4 B et 3.6 ; F12 § 3). Il s'appuie sur :
- l'**authentification forte** : au moins **deux facteurs de nature différente** (ce que l'on sait, ce que l'on possède, ce que l'on est), à distinguer de l'identification (dire qui l'on est) et de l'autorisation (ce que l'on a le droit de faire) ;
- l'**accès conditionnel** : une règle qui accorde, restreint ou refuse l'accès selon le contexte (équipement, lieu, horaire, sensibilité de l'opération) ;
- la **micro-segmentation** : le découpage du réseau en zones fines aux échanges limités, qui empêche un attaquant ou un rançongiciel de passer d'une zone à l'autre ;
- le **chiffrement** des données stockées et échangées, qui les rend illisibles sans la clé en cas de vol ou d'interception ;
- la **signature électronique**, qui identifie le signataire et garantit l'intégrité d'un document, à trois niveaux au sens du règlement eIDAS (annexe 3.6).

*L'authentification de quatre publics* (items 2 et 3).

| Public | Architecture proposée | Fait de l'annexe 3.4 |
|---|---|---|
| **Vendeurs au comptoir** (item 2) | **comptes nominatifs** et fin de la session commune ; **badge personnel** posé sur le lecteur du poste (facteur de possession) et code court : un changement de vendeur en quelques secondes, sans ralentir le comptoir à 7 heures ; verrouillage automatique du poste quand le vendeur s'éloigne ; chaque vente, remise et ajustement imputé à son auteur | session commune, vendeurs connectés sous l'identifiant du premier arrivé, aucun second facteur |
| **Technico-commerciaux itinérants** (item 2) | **second facteur** (application sur le téléphone professionnel) pour tout accès au logiciel de relation client et au progiciel hors des agences ; portable **enregistré** auprès du groupe | accès depuis n'importe quel réseau par identifiant et mot de passe ; quatre portables volés en 2028 |
| **Chauffeurs-livreurs** (item 3) | terminal **verrouillé** par un code personnel (ou une empreinte) et attribué nominativement au chauffeur pour sa tournée ; **gestion de flotte mobile** : verrouillage et effacement à distance, applications limitées à la tournée ; données de la tournée effacées du terminal en fin de journée | 120 terminaux sans verrouillage qui affichent adresses, noms, téléphones et photos ; six perdus ou volés en 2028 |
| **Installateurs clients** (item 3) | **un compte par salarié** de l'installateur, créé et retiré par le dirigeant (référent du compte), avec des droits limités (commander, consulter les prix nets, gérer les adresses) ; **second facteur** pour la connexion depuis un nouvel appareil et pour les opérations sensibles | compte unique partagé ; douze commandes passées par un ancien salarié et livrées sur un autre chantier |

*Deux règles d'accès conditionnel* (item 4).
1. **Télémaintenance des automates** : l'accès de l'éditeur n'est ouvert qu'**à la demande**, pour une **durée limitée**, après validation par la plateforme, par un **compte nominatif** par technicien avec second facteur ; il ne donne accès qu'à la **zone des automates** et chaque session est **journalisée**. Fait : accès permanent, compte partagé, personne ne sait qui se connecte, accès possible aux serveurs du siège.
2. **Accès itinérant** : le logiciel de relation client et le progiciel ne sont accessibles hors des agences que depuis un **portable du groupe enregistré, chiffré et à jour**, avec second facteur ; une connexion depuis un pays ou à un horaire inhabituels déclenche une nouvelle authentification et une alerte. Fait : accès depuis n'importe quel réseau, portables non chiffrés.

Autres règles acceptées : commande livrée à une **nouvelle adresse** de chantier ou montant inhabituel → nouvelle authentification de l'installateur ; accès au progiciel depuis un poste de comptoir **en dehors des heures d'ouverture** refusé.

*Segmentation et chiffrement* (item 5).
- **Segmentation** : le réseau unique est découpé en **zones** aux échanges limités au nécessaire : agences (postes de comptoir), plateforme et **automates**, serveurs du siège, **HALDREVIN**, accès des prestataires, visiteurs ; un poste d'agence ne joint plus les automates ; le réseau d'HALDREVIN ne communique avec celui du groupe que pour les échanges utiles, ce qui aurait contenu le rançongiciel d'octobre 2028 sans compter sur une coupure de maintenance.
- **Chiffrement** : disques des 140 portables et stockage des 120 terminaux chiffrés (un vol n'expose plus les prix nets ni les adresses des chantiers) ; échanges chiffrés entre les agences, la plateforme et le siège, et sur le site de commande ; sauvegardes chiffrées. Ces mesures protègent les données personnelles des installateurs et des particuliers, comme le demande le RGPD (annexe 3.6).

*La signature des devis* (item 6). Le devis est accepté par **signature électronique avancée** au sens du règlement eIDAS : signataire **identifié** (compte nominatif de l'installateur ou code reçu sur son téléphone), signature liée au devis **de manière univoque**, **toute modification ultérieure détectable** ; **horodatage électronique** et version du devis **figée** dans le progiciel. La signature qualifiée, équivalente à une signature manuscrite, n'est pas nécessaire pour un devis courant ; elle peut être réservée aux très gros chantiers. Elle répond aux 40 litiges de 2028 sur la version, les quantités ou les prix.

*L'indicateur d'efficacité* (item 7, un seul attendu) : **taux de comptes nominatifs protégés par un second facteur** = nombre de comptes actifs des salariés et des installateurs, nominatifs et protégés par un second facteur / nombre total de comptes actifs ; source : annuaire des comptes du groupe et comptes de la commande en ligne ; fréquence mensuelle ; cible 100 % fin 2030 ; axe processus.

La démarche est **progressive** : comptes nominatifs, séparation d'HALDREVIN et télémaintenance d'abord (risques avérés), puis segmentation complète, chiffrement et signature des devis ; elle s'inscrit, en principe, dans une démarche de management de la sécurité conforme à ISO/IEC 27001:2022 (contrôle des accès, authentification, cryptographie, réseaux, fournisseurs : annexe 3.6), sans démarche de certification.

**Réponses tolérées**
- Autre indicateur complet qui mesure l'efficacité d'une mesure : **délai moyen de retrait des droits au départ d'un salarié** = somme des délais entre la date de départ et la désactivation des comptes / nombre de départs du mois ; source : registre des départs de la direction des ressources humaines et journal de l'annuaire des comptes ; mensuelle ; cible moins d'un jour ouvré fin 2029 ; axe processus ; ou **taux de devis acceptés par signature électronique avancée** = nombre de devis acceptés par signature électronique avancée / nombre de devis acceptés ; source : progiciel de négoce et service de signature ; mensuelle ; cible 80 % fin 2030 ; axe client.
- Biométrie du téléphone ou du terminal comme second facteur, si le candidat la présente comme un facteur parmi d'autres et maintient un recours en cas d'échec.
- Signature électronique simple pour les petits devis, si le candidat en explique la force probante plus faible et maintient l'identification et l'horodatage.

**Erreurs fréquentes**
- *Zero Trust présenté comme un produit* à acheter (`JUR-S03` Zero Trust, cadre architectural et non solution logicielle ; `ET-04` Zero Trust présenté comme un produit).
- *Authentification forte confondue avec un mot de passe complexe* ; identification, authentification et autorisation confondues (`ET-28` identification, authentification et autorisation confondues) ; *gestion de flotte mobile confondue avec la gestion des données de référence* (`ET-13` MDM sans précision).
- *Sécurité réduite à une liste d'outils*, sans lien avec les faits ni indicateur, ou indicateur incomplet (`JUR-S05` mesures opérationnelles cohérentes ; `ET-18` indicateurs génériques).
- *Paramétrage d'équipements, test technique de sécurité ou démarche de certification* — non attendus (`JUR-T07` répondre à la seule question posée) ; *norme, référentiel et solution confondus* (`JUR-S06` confondre référentiels, normes et solutions techniques).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Modèle Zero Trust | cadre d'architecture, aucune confiance implicite, accès vérifié en contexte, zones, démarche progressive | `zero_trust_anssi` ; F12 § 3 | avis de 2021 |
| Architecture de confiance | authentification multifacteur, accès conditionnel, gestion des identités et des accès, gestion de flotte mobile, micro-segmentation, chiffrement, indicateurs d'efficacité | F12 § 3 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information ; mesures sur les accès, l'authentification, la cryptographie, les réseaux, les fournisseurs | `iso_27001_2022` ; F12 § 2 | en vigueur |
| Règlement eIDAS | services de confiance ; signature simple, avancée, qualifiée ; horodatage | `eidas_910_2014`, `eidas2` ; F06 § 5 | en vigueur |
| RGPD | sécurité des données des installateurs, des particuliers et des salariés | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Une trajectoire de numérique responsable (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.f` « Stratégies de transition numérique responsable (cloud éthique, datacenters verts, réduction de l'empreinte carbone) » (choix d'hébergement selon l'énergie, la localisation et la dépendance, tension entre IA et sobriété, modèles frugaux, sobriété des services, trajectoire suivie par des indicateurs). Limites : aucun calcul d'émissions, aucun chiffre d'étude sur l'empreinte du numérique, aucun assujettissement à un cadre, aucun calcul de rentabilité ; ni grille de maturité, ni mesure de l'empreinte, ni données d'un état de durabilité.

**Annexes mobilisées** : annexe 3.5 (deux salles, trois options d'hébergement, assistant de dimensionnement, catalogue en ligne, demande de la directrice générale), annexe 3.6 (RGESN, AI Act, RGPD) et annexe 1.1 (140 000 références, rachat d'HALDREVIN, quatrième objectif de « Cap Chantier 2032 » : réduire l'empreinte environnementale du système d'information).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Leviers présentés : hébergement (efficacité énergétique, électricité bas-carbone, récupération de chaleur, mutualisation, localisation et droit applicable, durée de vie des serveurs), modèles d'IA frugaux (modèle adapté à la tâche, mesure de la consommation, usage réservé à ce qui a de la valeur), sobriété des services (questionner le besoin, écoconception RGESN, contenus adaptés, purge des données) ; numérique responsable non réduit à l'électricité, intégré à la gouvernance du SI | 0,5 |
| 2 | Trois options comparées selon quatre critères justifiés par l'annexe (par exemple empreinte environnementale, localisation et maîtrise des données, continuité, dépendance et réversibilité, coût et délai) | 0,5 |
| 3 | Option retenue et motivée (la colocation régionale : PUE 1,3, électricité bas-carbone, chaleur récupérée, serveurs récents conservés, données en France, secours au siège, six mois, coût sur trois ans inférieur à la modernisation), avec ses conditions (engagements chiffrés au contrat, réversibilité) | 0,5 |
| 4 | Position argumentée sur l'assistant : le modèle spécialisé plus petit (90 % de réponses justes contre 85 %, environ dix fois moins d'électricité par réponse, données des logements conservées, périmètre limité) ; le calcul reste fait par les règles de la profession ; information des utilisateurs et contrôle humain | 0,5 |
| 5 | Position argumentée sur le catalogue : sobriété (images adaptées à l'écran et compressées, vidéos à la demande et non pour toutes les pompes à chaleur, purge des médias des références jamais consultées, une seule copie de travail), avec le bénéfice pour les installateurs sur chantier (affichage plus rapide en réseau mobile) | 0,5 |
| 6 | Trajectoire en trois étapes datées jusqu'en 2032, cohérente avec les choix précédents (décider et lancer ; regrouper et mettre en sobriété ; ancrer dans la gouvernance du SI et généraliser) | 0,5 |
| 7 | Deux indicateurs complets (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Les leviers d'une transition numérique responsable* (item 1). Une stratégie de transition numérique responsable réduit l'empreinte du SI **dans la durée** et l'intègre à la **gouvernance du SI** (choix d'architecture, contrats, projets), au lieu d'en faire un ajout marginal (F14 § 3 et § 5) :
- **l'hébergement** : un centre de données **efficace** (PUE proche de 1), alimenté par une **électricité bas-carbone**, qui **récupère sa chaleur**, mutualisé ; la **localisation** et le **droit applicable** au prestataire comptent pour la maîtrise des données ; garder les **serveurs** récents, car leur fabrication pèse dans l'empreinte, au même titre que l'électricité ;
- **les modèles d'IA frugaux** : choisir le **plus petit modèle qui suffit** à la tâche, mesurer sa consommation avant de le déployer, réserver l'IA aux usages qui ont de la valeur : l'IA et les données massives sont en tension avec la sobriété ;
- **la sobriété des services** : **questionner le besoin** avant l'efficacité, **écoconcevoir** les services (RGESN, annexe 3.6 : contenus adaptés à l'écran, service utilisable sur des équipements anciens), **purger** les données inutiles et éviter les copies multiples.
Le **numérique responsable ne se réduit pas à l'électricité** : fabrication des équipements, volumes de données, usages et durée de vie comptent aussi.

*La comparaison des trois options* (item 2).

| Critère | Option 1 – Salle du siège modernisée | Option 2 – Colocation régionale | Option 3 – Nuage public |
|---|---|---|---|
| **Empreinte environnementale** | PUE 2 → 1,6, électricité sans engagement d'origine, chaleur rejetée ; serveurs récents conservés | PUE **1,3**, électricité **bas-carbone** garantie, **chaleur récupérée** pour un réseau de chaleur ; serveurs récents conservés | PUE moyen 1,2 annoncé, mais origine de l'électricité variable et **aucune donnée propre au groupe** ; **85 serveurs arrêtés sans réemploi**, dont la moitié a moins de cinq ans : l'efficacité affichée masque un gaspillage de matériel |
| **Localisation et maîtrise des données** | en France, dans les locaux | en France, prestataire établi en France, accès réservé au groupe | dans l'Union européenne, mais **fournisseur soumis aussi au droit de son pays d'origine** : hébergé dans l'Union européenne ne signifie pas souverain |
| **Continuité** | un seul site : une panne ou un sinistre arrête tout | deux salles séparées et un secours au siège | plusieurs centres : bonne continuité |
| **Dépendance et réversibilité** | aucune | contrat de cinq ans, serveurs propriété du groupe : sortie possible | outils propres au fournisseur, données sortantes facturées, progiciel non pris en charge : forte dépendance |
| **Coût et délai** | 1,2 + 3 × 0,3 = **2,1 M€** sur trois ans ; 12 mois | 0,3 + 3 × 0,4 = **1,5 M€** sur trois ans ; **6 mois** | 0,4 M€ puis 0,5 à 0,7 M€ par an, selon l'usage ; 18 mois et progiciel à faire évoluer |

*L'option retenue* (item 3) : la **colocation régionale** (option 2). Elle est la meilleure sur l'empreinte réelle (électricité bas-carbone, chaleur récupérée, serveurs conservés), garde les données **en France** chez un prestataire qui n'a pas accès aux serveurs, apporte un **secours** que la salle unique du siège n'offre pas, se fait en **six mois**, avant le remplacement des climatiseurs, et coûte moins que la modernisation. Conditions : **engagements chiffrés au contrat** (PUE, origine de l'électricité, chaleur récupérée, relevés mensuels transmis au groupe), **réversibilité** organisée en fin de contrat, accès physiques et journaux sous le contrôle du groupe. Le nuage public pourra être réexaminé application par application, après le passage du progiciel à la version courante.

*L'assistant de dimensionnement* (item 4). Retenir le **modèle spécialisé plus petit** : à l'essai, il donne **plus de réponses justes** (90 % contre 85 %), consomme **environ dix fois moins d'électricité par réponse**, **garde les données des logements** dans le SI du groupe (protection des données personnelles des particuliers dès la conception, annexe 3.6) et ne répond qu'au dimensionnement : un modèle **adapté à la tâche** suffit, un grand modèle généraliste qui « répond à tout » n'apporte rien ici. Son coût n'est pas plus élevé sur trois ans (200 + 3 × 60 = 380 k€ contre 3 × 150 = 450 k€), sans calcul de rentabilité demandé. Conditions : la **puissance reste calculée** par les règles de la profession, l'assistant n'aide qu'à décrire le logement et à choisir le matériel ; une réponse sur dix reste fausse, d'où une **validation** par l'installateur ou le technico-commercial ; les utilisateurs sont **informés** qu'ils échangent avec un système d'IA (transparence, annexe 3.6) ; la consommation par réponse est suivie.

*Le catalogue en ligne* (item 5). Le catalogue est un **service à rendre sobre**, au bénéfice même des installateurs : une page de **8 Mo** met **10 secondes** à s'afficher sur un chantier alors que **70 %** des consultations viennent d'un téléphone. Position : **adapter et compresser** les images à l'écran qui les affiche (RGESN, annexe 3.6) ; **vidéos chargées à la demande**, et non une vidéo en très haute définition pour chaque pompe à chaleur : réserver la vidéo aux produits dont l'installation le justifie ; **purger ou archiver** les médias des **70 000 références** jamais consultées en 2028 ; **une seule copie de travail** plus la sauvegarde, au lieu de trois copies ; règle d'écoconception pour tout nouveau contenu. Le volume de **60 To**, qui croît de 30 % par an, doit baisser au lieu de croître.

*La trajectoire jusqu'en 2032* (item 6).
1. **2029-2030 – Décider et lancer** : choix de la colocation régionale et contrat assorti d'engagements environnementaux ; règles d'écoconception du catalogue et premières purges ; choix du modèle spécialisé pour l'assistant ; mesure des indicateurs de départ.
2. **2030-2031 – Regrouper et rendre sobre** : déménagement des deux salles (fin de la salle d'HALDREVIN), réemploi ou recyclage tracé des serveurs retirés ; images adaptées et vidéos à la demande sur tout le catalogue ; assistant en service avec suivi de sa consommation.
3. **2031-2032 – Ancrer et généraliser** : critères de numérique responsable dans tous les projets et contrats du SI (RGESN pour les nouveaux services, mesure avant tout déploiement d'IA), revue annuelle des indicateurs en comité de direction, durée d'usage des serveurs et des équipements allongée.

*Deux indicateurs complets* (item 7).
- **PUE de l'hébergement du groupe** = énergie totale consommée par l'hébergement / énergie consommée par les équipements informatiques ; source : relevés mensuels du centre de données en colocation ; fréquence mensuelle ; cible 1,3 au plus en 2031 ; axe environnement.
- **Poids moyen d'une page de produit** = volume de données transférées pour l'affichage des pages de produit / nombre de pages de produit affichées ; source : mesures d'audience et de performance du site et de l'application ; fréquence mensuelle ; cible 1 Mo au plus fin 2030 ; axe environnement.

**Réponses tolérées**
- Autres indicateurs complets : **électricité consommée par réponse de l'assistant de dimensionnement** = électricité consommée par les serveurs de l'assistant / nombre de réponses du mois ; source : compteurs du centre de données et journal de l'assistant ; trimestrielle ; cible : pas de hausse d'une version à l'autre du modèle ; axe environnement ; ou **volume des images et vidéos du catalogue** = somme des volumes stockés des images et des vidéos, toutes copies comprises ; source : outil de gestion des contenus du site et sauvegardes ; trimestrielle ; cible 30 To au plus fin 2031 ; axe environnement.
- Option 1 retenue, si le candidat la justifie par la maîtrise complète et l'absence de dépendance, et traite ses faiblesses (secours sur un second site, engagement d'électricité bas-carbone).
- Nuage public retenu pour certaines applications seulement, si le candidat traite la dépendance, le droit applicable et le sort des serveurs arrêtés.
- Grand modèle retenu pour une phase d'essai limitée, si le candidat fixe une date de bascule vers un modèle plus petit et protège les données des logements.

**Erreurs fréquentes**
- *Numérique responsable réduit à l'électricité* ou au seul PUE, sans la fabrication des serveurs, les volumes de données ni les usages (`ET-12` sobriété numérique confondue avec l'économie d'énergie ; `ET-38` empreinte carbone du SI limitée à l'électricité).
- *Hébergement dans l'Union européenne présenté comme souverain* sans examen du droit applicable au fournisseur (`ET-37` hébergement souverain confondu avec un hébergement en France).
- *Tension entre IA et sobriété ignorée* : le plus grand modèle retenu parce qu'il « répond à tout » (`ET-19` opportunités sans risques).
- *Durabilité traitée en ajout marginal* : trajectoire sans indicateurs ni lien avec les projets et les contrats du SI (`JUR-T11` approche intégrée du management des SI) ; *calcul d'émissions ou d'assujettissement* — non attendus (`JUR-T07` répondre à la seule question posée).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, sobriété, leviers | sobriété distincte de l'efficacité ; hébergement, IA, logiciels, usages | F14 § 3 | notion de cours |
| PUE et indicateurs | énergie totale / énergie informatique ; limites du PUE | F14 § 4 | notion de cours |
| Nuage et centres de données | mutualisation, localisation, électricité, chaleur, dépendance | F14 § 5 | notion de cours |
| RGESN | écoconception des services numériques, contenus adaptés, équipements anciens | `rgesn_2024` ; F14 § 2 | version 2 (2024) |
| Modèles d'IA frugaux | plus petit modèle suffisant, mesure de la consommation, hallucination | F13 § 3 ; F14 § 3 | notion de cours |
| AI Act | transparence envers les personnes qui interagissent avec un système d'IA, en principe | `ai_act` ; F13 § 5.2 | en vigueur, application échelonnée |
| RGPD | protection des données des particuliers dès la conception | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |
