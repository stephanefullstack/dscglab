# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 90 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.2, démarche et feuilles de constats ; § 2, contrôle interne du SI ; § 3.1 et § 3.2, habilitations, séparation des tâches et piste d'audit ; § 3.5, fiabilité des chaînes de données ; § 5, note de synthèse), F11 registres distribués (§ 1, principes ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 2, référentiels ; § 3, gestion des identités et des accès ; § 4, continuité ; § 5, notification ; § 7, Cyber Resilience Act), F14 numérique responsable (§ 0 et CSRD et ESRS côté SI), F15 RGPD opérationnel (§ 4, protection dès la conception et par défaut ; § 6, violation de données), `commun/fiches/CSRD_ESRS_omnibus.md` (§ 1, double matérialité ; § 2, architecture des ESRS ; § 5, position retenue pour la session 2027), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 63 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Le diagnostic d'audit des demandes de garantie | `3.2.d` Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse | 2,5 |
| 3.2 Le passeport numérique du bateau | `3.3.b` Fonctionnement des technologies de registres distribués (DLT) ; `3.3.e` Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain | 2 |
| 3.3 Le boîtier connecté et la plateforme au regard des textes et des normes | `4.1.d` Référentiels et cadres réglementaires : RGPD, ISO 27001, etc. | 3 |
| 3.4 Les accès et la continuité | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 3 |
| 3.5 La fiabilité des données de l'état de durabilité | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3,5 |
| **Dossier 3 – Auditer, sécuriser et fiabiliser le système d'information et les données de durabilité** |  | **14** |

Répartition indicative : connaissances (diagnostic d'audit, registre distribué, nature des textes et des normes, gestion des identités et des accès, PCA et PRA, exigences de la CSRD et des ESRS : items 3.1 a-1, 3.2 a-1, 3.3 a-1, 3.4 a-1 et b-1, 3.5 a-1, chacun en partie appliqué au cas) environ 3 points ; analyse des annexes et recommandations environ 11 points, soit environ 79 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes.

---

### 3.1 – Le diagnostic d'audit des demandes de garantie (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.d` « Techniques de rédaction d'un diagnostic d'audit et d'une note de synthèse ». Limites : ni la conduite de la mission (lettre de mission, étapes, calendrier) ni la méthodologie d'audit ne sont demandées, et la conclusion est bornée à huit lignes ; aucune écriture, aucune règle comptable, aucun audit légal ; les conditions de la garantie, fixées par les contrats, ne sont pas discutées.

**Annexes mobilisées** : annexe 3.1 (mission demandée par le comité de direction, rapport attendu par le président-directeur général, processus en six étapes, six constats bruts sur un échantillon de 200 demandes, entretiens), annexe 3.6 (repère sur le diagnostic d'audit) et annexe 1.1 (portail des concessionnaires et PGI, deuxième objectif de « VORTANEL 2031 »).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Diagnostic d'audit défini (constat établi par des faits, risque, cause, recommandation, priorité, responsable, échéance) et choix des quatre constats justifié par leurs enjeux (argent versé à tort, fiabilité du suivi de l'objectif de « VORTANEL 2031 ») | 0,5 |
| a-2 | Deux premiers constats analysés : risque, cause et recommandation tirés de l'annexe | 0,5 |
| a-3 | Deux autres constats analysés : risque, cause et recommandation tirés de l'annexe | 0,5 |
| a-4 | Priorités hiérarchisées et justifiées par les enjeux (argent versé à tort, fiabilité du suivi de l'objectif) ; responsable et échéance valorisés, non exigés | 0,5 |
| a-5 | Conclusion adressée au président-directeur général, en huit lignes au plus : appréciation d'ensemble, actions prioritaires, suite donnée | 0,5 |

**Réponse attendue**

Un **diagnostic d'audit** transforme chaque constat, établi par des faits vérifiés, en une analyse utile à la décision : le **risque** que le constat fait courir à l'organisation, sa **cause** (souvent l'absence ou la mauvaise conception d'un contrôle), la **recommandation** qui traite la cause et non le seul symptôme, la **priorité**, le **responsable** et l'**échéance** (annexe 3.6 ; F10 § 1.2). Il se termine par une conclusion adressée au destinataire du rapport, ici le président-directeur général, qui attend « ce qui ne va pas et par quoi commencer » (a-1).

Le processus présente deux enjeux : l'argent remboursé à tort aux concessionnaires (environ 6 M€ remboursés en 2027, contre 5 M€ en 2025) et la fiabilité des données qui serviront à suivre l'objectif de diviser par deux les retours sous garantie. Les quatre constats retenus en priorité sont donc ceux qui exposent le plus à ces deux risques : n° 2, 3, 4 et 6. Les constats n° 1 et n° 5 sont analysés plus bas, pour les copies qui les retiennent.

| Constat (annexe 3.1) | Risque | Cause | Recommandation | Priorité, responsable, échéance |
|---|---|---|---|---|
| **N° 2 — Acceptation au-dessus de 5 000 € par une seule personne** (22 demandes sur 30, environ trois sur quatre) | erreur ou fraude non détectée sur les demandes les plus coûteuses, y compris par entente entre un gestionnaire et un concessionnaire | la règle de la note de 2020 n'est pas traduite dans le PGI : aucun circuit de validation ne bloque l'acceptation ; séparation des tâches non appliquée | paramétrer dans le PGI un circuit de validation qui exige l'accord du responsable du service garantie au-dessus de 5 000 € ; en attendant, revue a posteriori par le responsable de toutes les demandes de plus de 5 000 € acceptées par une seule personne | **priorité 1** (contrôle clé absent, montants élevés) ; DSI et responsable du service garantie ; avant la fin de septembre 2028 |
| **N° 3 — Pièces non rapprochées des retours** (24 pièces sur 60, soit 40 %, jamais reçues, toutes remboursées) | remboursement de pièces qui n'ont peut-être pas été remplacées ; pièces défectueuses perdues pour l'expertise, donc pannes mal comprises | le PGI n'enregistre pas le retour attendu ; le magasin reçoit des colis sans référence ; aucune relance | créer dans le PGI, pour chaque demande sur une pièce de plus de 500 €, un retour attendu portant le numéro de la demande, enregistré à la réception ; rembourser seulement après réception (ou après un délai de relance, puis refus) ; liste mensuelle des pièces attendues non reçues | **priorité 1** ; service garantie, magasin de l'usine et DSI ; fin de 2028 |
| **N° 4 — Doublons de demandes** (12 doublons dans l'échantillon, dont 9 remboursés deux fois) | double remboursement ; données de pannes gonflées | absence de contrôle d'unicité à la saisie sur le portail et à l'acceptation dans le PGI | contrôle bloquant ou alerte, sur le portail et dans le PGI, pour toute demande portant sur le même numéro de coque, la même pièce et la même panne qu'une demande récente ; recherche des doublons de 2027 et 2028 pour récupérer les sommes versées deux fois | **priorité 1** pour la recherche des doublons passés et l'alerte dans le PGI (rapides, argent récupérable) ; DSI, KORALDIS Numérique pour le portail, service garantie ; fin de septembre 2028 |
| **N° 6 — Données ressaisies dans un tableur** (environ 400 demandes par mois recopiées, environ une ligne sur huit erronée) | analyse des pannes fausse ; suivi de l'objectif de réduction des retours sous garantie non fiable ; décisions de qualité mal orientées | absence de liaison entre le PGI et les outils des ingénieurs ; panne décrite en texte libre, sans code de panne à la source ; aucune piste d'audit du tableur | faire choisir la famille de panne par l'atelier dans une liste fermée lors de la saisie sur le portail, contrôlée par le gestionnaire ; extraire directement du PGI les données utiles au bureau d'études et à la qualité, sans ressaisie ; supprimer le tableur comme source du suivi de l'objectif | **priorité 2** (fiabilité de l'information, pas de perte d'argent directe) ; DSI, qualité, bureau d'études ; premier semestre 2029 |

Constats non retenus en priorité, mais acceptés s'ils sont analysés de la même façon :
- **N° 1 — Photos non obligatoires** (90 demandes sur 200, soit 45 %, sans photo) : risque de demande injustifiée ou de panne mal décrite ; cause : champ facultatif sur le portail et acceptation sur simple déclaration ; recommandation : photos obligatoires pour les pièces et les montants les plus élevés, contrôle par le gestionnaire ; priorité 2.
- **N° 5 — Délais non mesurés** (de deux jours à quatre mois) : risque d'insatisfaction et de départ des concessionnaires, retards non pilotés ; cause : la date de saisie sur le portail n'est pas conservée avec la demande dans le PGI ; recommandation : conserver les dates de saisie, de décision et de remboursement et suivre un indicateur (voir ci-dessous) ; priorité 2 ou 3.

**Priorités** (a-4) : la priorité 1 va aux contrôles dont l'absence fait perdre de l'argent aujourd'hui et que le PGI ou une revue simple peuvent rétablir rapidement (n° 2, 3, 4) ; la priorité 2 à la fiabilité des données et au service rendu (n° 6, n° 1, n° 5), qui demandent des évolutions du portail ou des outils. Chaque recommandation a un responsable métier, la DSI étant chargée des évolutions des applications ; l'auditrice suivra leur mise en œuvre.

Si la copie retient le constat n° 5, l'indicateur proposé est défini complètement : **délai moyen de traitement des demandes de garantie** = somme des délais entre la saisie de la demande sur le portail et le remboursement du concessionnaire / nombre de demandes remboursées dans le mois ; source : dates de saisie (portail) et de remboursement (PGI) ; fréquence : mensuelle ; cible : 30 jours au plus, aucune demande au-delà de 60 jours ; axe : client (les concessionnaires).

**Conclusion adressée au président-directeur général** (a-5), huit lignes au plus :

<!-- note -->
Monsieur le Président-Directeur général,
Le traitement des garanties repose sur la confiance plus que sur des contrôles : au-dessus de 5 000 €, trois demandes sur quatre sont acceptées par une seule personne ; 40 % des pièces à renvoyer ne reviennent jamais mais sont remboursées ; des demandes sont payées deux fois ; les données des ingénieurs, ressaisies, comptent une erreur sur huit lignes. Je recommande d'inscrire ces contrôles dans le PGI et le portail d'ici à la fin de 2028, de récupérer les doubles paiements, puis d'alimenter l'analyse des pannes depuis le PGI. Point d'avancement en décembre 2028.
<!-- /note -->

**Réponses tolérées**
- Quatre autres constats parmi les six, si chacun est analysé complètement (risque, cause, recommandation, priorité) et si le choix est justifié ; constat n° 1 en priorité 1, au motif du risque de fraude.
- Présentation rédigée plutôt qu'en tableau, si les rubriques sont distinctes.
- Échéances différentes, si elles sont cohérentes avec les priorités (rapides pour les contrôles qui font perdre de l'argent).
- Conclusion qui mentionne l'appréciation d'ensemble en termes de niveau de maîtrise (« maîtrise insuffisante »), si elle reste dans la borne des huit lignes.

**Erreurs fréquentes**
- *Constat recopié de l'annexe sans risque ni cause*, ou recommandation qui traite le symptôme (« relancer les concessionnaires ») au lieu de la cause (le contrôle absent du PGI) (`JUR-T01`, `JUR-T03`).
- *Conduite de la mission ou méthodologie d'audit développée* (lettre de mission, étapes, calendrier) au lieu du diagnostic (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes*, ou glissement vers les écritures et les règles comptables (`ET-34`).
- *Priorités non justifiées* ou toutes au même niveau ; conclusion qui dépasse huit lignes ou qui répète le tableau sans dire par quoi commencer (`JUR-S07`).
- *Discussion des conditions de la garantie* (durées, pièces couvertes) — hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Diagnostic d'audit | constat, cause, risque, recommandation, priorité, responsable, échéance | F10 § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles applicatifs à la saisie et au traitement (unicité, circuit de validation), préventifs et détectifs | F10 § 2 | notion de cours |
| Séparation des tâches et piste d'audit | validation par une seconde personne, données reconstituables jusqu'à la source | F10 § 3.1 et § 3.2 | notion de cours |
| Note de synthèse | appréciation globale, constats prioritaires, prochaine étape, borne de lignes | F10 § 5 | notion de cours |

---

### 3.2 – Le passeport numérique du bateau (2 points)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.b` « Fonctionnement des technologies de registres distribués (DLT) » ; `3.3.e` « Analyse de la valeur ajoutée, des coûts et des limites d'un projet blockchain ». Limites : aucun développement, aucun choix d'algorithme ; aucun cryptoactif ni jeton ; la typologie des applications n'est pas demandée ; aucune règle comptable ; aucun calcul.

**Annexes mobilisées** : annexe 3.2 (proposition de QUILLARIS, alternative de la DSI, réactions), annexe 3.6 (ISO 22739:2024) et annexe 1.1 (revente certifiée d'occasion dans « VORTANEL 2031 », 140 concessionnaires indépendants, trois filiales).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Registre distribué permissionné expliqué et appliqué : copies synchronisées tenues par des participants identifiés (constructeur, filiales, assureurs, experts, concessionnaires volontaires), écriture et validation réservées aux participants admis, consensus par accord d'une majorité de nœuds sans calcul intensif | 0,5 |
| a-2 | Horodatage, signature et chaînage par empreintes expliqués ; immuabilité pratique (modification détectable, non impossible) ; distinction avec la base centralisée de la DSI, où un administrateur unique peut modifier, la confiance reposant sur CHANTIERS VORTANEL et le journal d'audit | 0,5 |
| b-1 | Valeur ajoutée et coûts comparés : preuve partagée sans tiers de confiance, mais tiers de confiance déjà accepté (le constructeur qui certifie) ; environ 1,2 M€ contre environ 0,3 M€ sur cinq ans, soit environ quatre fois plus, et trois mois de plus | 0,5 |
| b-2 | Trois limites tirées de l'annexe et recommandation argumentée | 0,5 |

**Réponse attendue**

**a) Le fonctionnement du registre proposé** (a-1, a-2)

Un **registre distribué** est un registre dont plusieurs participants tiennent chacun une copie, synchronisée selon une règle commune de validation, sans administrateur unique ; la chaîne de blocs en est une forme, où les enregistrements sont regroupés en blocs chaînés (F11 § 1 ; vocabulaire normalisé par ISO 22739:2024, annexe 3.6).

- **Registre partagé et permissionné** : chaque participant admis, CHANTIERS VORTANEL, ses trois filiales, deux assureurs, un groupement d'experts maritimes et les concessionnaires volontaires, tient une copie du registre sur son nœud, ou passe par le nœud de QUILLARIS. Le registre est **permissionné** : seuls des participants identifiés et admis par le groupe écrivent et valident, à la différence d'une chaîne publique ouverte à tous.
- **Consensus** : les nouveaux enregistrements ne sont ajoutés que si une majorité des nœuds les valide ; entre participants identifiés, ce vote suffit, sans le calcul intensif et énergivore des chaînes publiques. Aucun participant ne peut à lui seul imposer ou effacer un événement.
- **Horodatage et signature** : chaque événement (entretien, réparation, sinistre, changement de propriétaire) est daté et signé par le participant qui l'a réalisé : on sait qui a écrit quoi et quand.
- **Immuabilité** : chaque bloc porte l'empreinte du bloc précédent ; modifier un événement passé changerait cette empreinte et serait détecté par les autres nœuds. Une erreur ne s'efface pas : elle se corrige par un nouvel enregistrement. L'immuabilité est pratique, non absolue : elle tient tant qu'aucune majorité de nœuds ne s'entend pour réécrire le registre.

**Distinction avec la base centralisée de la DSI** : le « carnet VORTANEL » est une seule base, administrée par CHANTIERS VORTANEL, qui peut techniquement tout modifier ; la confiance repose sur le constructeur et sur son journal d'audit, qui trace chaque saisie et chaque correction. Le registre distribué, lui, répartit la confiance entre les participants : aucun ne peut réécrire l'historique seul. Un registre distribué n'est donc pas une simple base de données répartie sur plusieurs serveurs.

**b) Valeur ajoutée, coûts, limites et recommandation** (b-1, b-2)

*Valeur ajoutée* : le registre apporterait une preuve partagée de l'historique, que chaque participant (assureur, expert, concessionnaire, acheteur) peut vérifier sans dépendre du constructeur. Cette valeur ne vaut que si les participants ne font pas confiance à un tiers. Or l'objectif de « VORTANEL 2031 » est une revente certifiée **par CHANTIERS VORTANEL** : le constructeur est le tiers de confiance naturel, et c'est sa marque qui rassure l'acheteur. Le besoin d'un registre sans intermédiaire est donc faible (grille d'opportunité, F11 § 2.2).

*Coûts* : environ 1,2 M€ sur cinq ans pour le registre, plus environ 5 k€ par an pour chaque concessionnaire qui veut son nœud, contre environ 0,3 M€ pour la base centralisée, soit environ quatre fois plus, et neuf mois de mise en place contre six. Les assureurs refusent de partager les coûts.

*Trois limites* :
1. **La qualité des données saisies** : le registre garantit qu'un enregistrement n'a pas été modifié, pas qu'il est vrai. « Une facture d'entretien inventée reste fausse, même bien datée » (l'expert maritime) ; sans contrôle à la saisie, le registre fige des erreurs.
2. **L'exhaustivité** : environ 40 % des entretiens des bateaux de plus de cinq ans sont faits hors du réseau ; ces entretiens n'entreront ni dans le registre ni dans la base, sauf procédure de saisie contrôlée (dépôt de factures vérifiées par un concessionnaire ou un expert).
3. **Le partage et la gouvernance** : 14 concessionnaires sur 20 refusent que d'autres voient leurs clients et leurs prix ; les petits ne peuvent pas tenir un nœud. Il faudrait décider qui admet les participants, qui voit quoi, qui paie et qui fait évoluer les règles.
4. **Les données personnelles** : les noms des propriétaires successifs sont des données personnelles ; un registre qu'on ne peut pas modifier se concilie mal avec l'effacement ou la limitation de leur durée de conservation. Il ne faudrait y inscrire aucune donnée personnelle en clair.

*Recommandation* : retenir la **base centralisée** de la DSI, le « carnet VORTANEL », avec son journal d'audit inaltérable, des droits limités (chaque concessionnaire ne voit que les données utiles au bateau concerné, l'acheteur l'historique technique sans les noms des anciens propriétaires) et une procédure de saisie contrôlée des entretiens faits hors du réseau. Elle répond au besoin à moindre coût et plus vite. Le registre distribué pourrait être réexaminé si les assureurs et les experts, au-delà du réseau, voulaient partager et financer une preuve commune ; on pourrait aussi, plus tard, inscrire dans un registre public ou partagé la seule empreinte des historiques certifiés, pour en prouver l'intégrité sans y mettre de données.

**Réponses tolérées**
- Registre distribué recommandé, à condition que la copie justifie le besoin (assureurs et experts prêts à participer et à financer), traite le refus des concessionnaires (droits de lecture limités) et ne mette aucune donnée personnelle en clair dans le registre.
- Solution mixte (base centralisée et empreintes ancrées dans un registre), si elle est justifiée par la preuve d'intégrité.
- Mention de la preuve de travail, très énergivore, pour montrer qu'elle n'est pas utilisée ici ; mention des clés publique et privée pour expliquer la signature.
- Toute combinaison de trois limites parmi les quatre.

**Erreurs fréquentes**
- *Registre distribué confondu avec une base de données distribuée*, ou immuabilité présentée comme absolue (`ET-08`).
- *Registre présenté comme garant de la vérité des données* : il garantit l'intégrité de l'enregistrement, pas l'exactitude de ce qui est saisi (`ET-19`).
- *Technologie retenue par effet de mode*, sans comparer à l'alternative centralisée ni aux coûts (`JUR-T03`).
- *Cryptoactifs, jetons ou règlement MiCA* mobilisés : aucun jeton n'est émis ici — hors de la question.
- *Typologie générale des usages des chaînes de blocs* au lieu de l'analyse du cas (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués | registre partagé, permissionné, consensus, horodatage, chaînage, immuabilité pratique, distinction avec une base distribuée | F11 § 1 | notion de cours |
| Valeur ajoutée et limites | grille d'opportunité, alternative centralisée, coûts, oracles, gouvernance, données personnelles | F11 § 2.2 et § 2.3 | notion de cours |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |

---

### 3.3 – Le boîtier connecté et la plateforme au regard des textes et des normes (3 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.d` « Référentiels et cadres réglementaires : RGPD, NEP, ISO 27001, etc. ». Limites : les textes et la norme sont présentés en principe, avec les seules dates et le seul contenu de l'annexe 3.6, sans analyse juridique ni numéro d'article ; aucune démarche de reconnaissance formelle d'une norme ; aucun essai technique de sécurité ; aucune analyse d'impact d'un scénario ; la directive NIS 2 n'est pas un thème du dossier.

**Annexes mobilisées** : annexe 3.3 (boîtier mis sur le marché sous la marque de CHANTIERS VORTANEL, mises à jour sans procédure, vulnérabilité signalée par un chercheur, outil d'installation qui affiche les positions, NIMBARELLE sans exigence de sécurité, absence d'analyse des risques, demande d'un grand loueur), annexe 3.6 (Cyber Resilience Act, RGPD, ISO/IEC 27001:2022) et annexe 1.1 (5 000 bateaux connectés, plateforme en nuage de NIMBARELLE, 30 pays).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Nature de chacun distinguée : deux règlements européens, obligatoires et d'application directe (Cyber Resilience Act, RGPD), et une norme internationale volontaire (ISO/IEC 27001:2022), qui organise la sécurité sans être un produit ni une obligation légale | 0,5 |
| a-2 | Cyber Resilience Act : obligations du fabricant appliquées au boîtier (sécurité dès la conception, gestion des vulnérabilités, mises à jour de sécurité, marquage CE ; signalement depuis le 11/09/2026, application générale le 11/12/2027, donc applicable en juin 2028 aux boîtiers mis sur le marché depuis cette date), reliées aux constats | 0,5 |
| a-3 | Action proposée pour le Cyber Resilience Act : politique de signalement et de traitement des vulnérabilités et procédure écrite des mises à jour | 0,5 |
| a-4 | RGPD : positions des bateaux rattachées aux propriétaires = données personnelles ; minimisation, accès limité, sécurité dès la conception et par défaut ; violation de données à évaluer et, en cas de risque, notification en 72 heures ; appliqué à l'outil d'installation et à la faille | 0,5 |
| a-5 | Action proposée pour le RGPD : restreindre l'outil d'installation (concessionnaire concerné seulement, sans position ou pendant l'installation seulement), journaliser les accès, documenter la faille | 0,5 |
| a-6 | ISO/IEC 27001:2022 appliquée (système de management fondé sur l'analyse des risques, amélioration continue, 93 mesures) et action : système de management de la sécurité couvrant le boîtier et la plateforme, en commençant par l'analyse des risques, avec des exigences de sécurité imposées à NIMBARELLE ; réponse au grand loueur | 0,5 |

**Réponse attendue**

**La nature des trois références** (a-1) : le **Cyber Resilience Act** (règlement (UE) 2024/2847) et le **RGPD** (règlement (UE) 2016/679) sont des **règlements européens** : ils s'appliquent directement et obligatoirement, dans tous les pays de l'Union où CHANTIERS VORTANEL vend ses bateaux, sans transposition. La norme **ISO/IEC 27001:2022** est une **norme internationale volontaire** : elle ne crée aucune obligation légale ; elle décrit comment organiser la sécurité de l'information par un système de management, et une organisation peut faire reconnaître sa conformité, ce qui n'est pas demandé ici. Aucune des trois n'est une solution technique : il ne s'agit ni d'un logiciel, ni d'un produit à acheter (annexe 3.6 ; F12 § 2).

**Le Cyber Resilience Act** (a-2, a-3) : il impose des exigences de cybersécurité aux produits comportant des éléments numériques mis sur le marché, à la charge des fabricants : sécurité dès la conception, gestion des vulnérabilités, mises à jour de sécurité, marquage CE. Le boîtier « VORTANEL Bord », qui comporte un logiciel et communique avec la plateforme, est mis sur le marché par CHANTIERS VORTANEL sous sa propre marque : en principe, c'est elle qui porte ces obligations, même si un sous-traitant le fabrique. Le signalement des vulnérabilités activement exploitées et des incidents graves s'applique depuis le 11 septembre 2026, et le règlement entier depuis le 11 décembre 2027 : en juin 2028, il s'applique aux boîtiers mis sur le marché depuis le 11 décembre 2027, c'est-à-dire à ceux des bateaux livrés en 2028 ; pour les boîtiers déjà en service, le signalement des vulnérabilités activement exploitées s'applique depuis le 11 septembre 2026. Or les constats en sont loin : mises à jour envoyées sans procédure (300 bateaux privés d'alarmes pendant quatre jours en octobre 2027), vulnérabilité découverte par un chercheur, arrivée à la DSI trois semaines plus tard et corrigée plus de trois mois après le signalement, aucune politique de signalement.
*Action* : adopter une **politique de gestion des vulnérabilités du boîtier** : une adresse et une page dédiées pour les signalements, un accusé de réception rapide, des délais de correction selon la gravité, un responsable (le responsable de la sécurité du SI), le signalement prévu par le règlement lorsqu'une vulnérabilité est activement exploitée ; et une **procédure écrite des mises à jour** : décision, vérification avant l'envoi, déploiement d'abord sur quelques bateaux, retour arrière possible, durée pendant laquelle les mises à jour de sécurité seront fournies (ce que demande aussi le grand loueur). La documentation de sécurité du boîtier est tenue à jour pour son marquage CE.

**Le RGPD** (a-4, a-5) : les positions des bateaux, rattachées à leurs propriétaires, disent où se trouvent des personnes : ce sont des données personnelles. Elles doivent être limitées à ce qui est nécessaire, accessibles aux seules personnes qui en ont besoin et protégées par des mesures de sécurité adaptées, dès la conception et par défaut (annexe 3.6 ; F15 § 4). L'outil d'installation, conçu pour vérifier qu'un boîtier émet, montre à 140 concessionnaires la position de n'importe quel bateau : c'est l'inverse de la protection par défaut. La faille du boîtier, si des messages ont été lus, constitue une violation de données : elle doit être documentée et, si elle présente un risque pour les propriétaires, notifiée à l'autorité de contrôle dans les 72 heures.
*Action* : **restreindre l'outil d'installation** : un atelier ne voit que les boîtiers qu'il pose ou remplace, et seulement l'information « le boîtier émet », sans la position, ou pendant la seule durée de l'installation ; accès nominatifs et journalisés. Le délégué à la protection des données, ou à défaut la personne chargée de la conformité au RGPD, est associé à la revue de l'outil et à l'évaluation de la faille, et le traitement est mis à jour dans le registre des traitements.

**ISO/IEC 27001:2022** (a-6) : la norme demande un **système de management de la sécurité de l'information** : définir le périmètre, apprécier les risques, choisir et appliquer les mesures (l'annexe A en propose 93, organisationnelles, liées aux personnes, physiques et technologiques), mesurer leur efficacité et s'améliorer en continu. Elle répond directement aux constats : aujourd'hui, la sécurité est traitée « au fil des incidents », sans analyse des risques ni politique couvrant les produits connectés, et la plateforme est confiée à NIMBARELLE sans aucune exigence.
*Action* : bâtir un **système de management de la sécurité couvrant le boîtier, la plateforme et l'application des propriétaires**, piloté par le responsable de la sécurité du SI et approuvé par la direction : d'abord l'analyse des risques, puis les mesures, dont des exigences de sécurité écrites pour NIMBARELLE (localisation des sauvegardes, notification des incidents, droit de vérification, preuve que sa propre sécurité est organisée selon la norme). Ce cadre fournit la « démarche de sécurité reconnue » que demande le grand loueur et sert de socle pour respecter le Cyber Resilience Act et le RGPD.

**Réponses tolérées**
- Autres actions justes : pour le Cyber Resilience Act, inventaire des composants logiciels du boîtier et suivi de leurs vulnérabilités, ou sécurité intégrée au cahier des charges du sous-traitant électronique ; pour le RGPD, analyse d'impact relative à la protection des données de l'outil de suivi des positions ; pour ISO/IEC 27001:2022, politique de sécurité couvrant les produits connectés.
- Mention prudente du statut de fabricant (« en principe », « sous réserve d'une analyse juridique »), sans qualification détaillée.
- Copie qui relève que les boîtiers vendus avant le 11/12/2027 ne sont pas, en principe, soumis à toutes les obligations du règlement.
- Mention de la notification de la faille comme une question à instruire avec le délégué à la protection des données, sans conclure.

**Erreurs fréquentes**
- *Norme, règlement et solution confondus* : ISO/IEC 27001 présentée comme obligatoire ou comme un logiciel, ou le RGPD comme une norme volontaire (`ET-01`, `JUR-S06`).
- *Démarche de reconnaissance formelle de la norme ou essais techniques de sécurité* proposés comme réponse — hors programme.
- *Analyse juridique* (articles, sanctions, qualification des traitements) au lieu du principe appliqué au cas (`JUR-T07`).
- *Cyber Resilience Act daté à tort* (présenté comme non encore applicable aux boîtiers vendus en 2028) ou *confondu avec NIS 2*, qui n'est pas un thème ici (`ET-10`).
- *Textes récités sans action reliée aux constats de l'annexe* (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cyber Resilience Act | règlement (UE) 2024/2847 du 23/10/2024 : obligations des fabricants, signalement depuis le 11/09/2026, application générale le 11/12/2027 | `cra` ; F12 § 7 | applicable le 11/12/2027 ; art. 14 depuis le 11/09/2026 |
| RGPD | règlement (UE) 2016/679, applicable depuis le 25/05/2018 : minimisation, sécurité, protection dès la conception et par défaut, notification en 72 heures | `rgpd` ; F15 § 4 et § 6 | en vigueur |
| ISO/IEC 27001:2022 | norme d'exigences d'un système de management de la sécurité de l'information, 93 mesures | `iso_27001_2022` ; F12 § 2 | en vigueur |

---

### 3.4 – Les accès et la continuité (3 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucune mise en œuvre technique, aucun réglage d'équipement ; aucun chiffrage ; aucun calcul ; la gestion des accès des salariés de CHANTIERS VORTANEL et la politique de sécurité d'ensemble ne sont pas demandées ; le contrat de KORALDIS Numérique n'est pas à analyser.

**Annexes mobilisées** : annexe 3.4 (160 identifiants pour 140 concessionnaires, identifiants partagés, 20 identifiants de concessionnaires partis, droits identiques, compte administrateur commun de KORALDIS Numérique, aucune revue ; panne du lundi 6 mars 2028, sauvegarde incomplète, saisies d'une journée perdues, 25 bateaux livrés en retard, attentes des directeurs), annexe 3.6 (ISO 22301:2019) et annexe 1.1 (PGI installé en 2012 dans la salle de Galmerande, deux usines, site intérieur à 60 km, portail maintenu par KORALDIS Numérique).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie et cycle de vie des comptes des concessionnaires appliqué : comptes nominatifs créés à l'arrivée, désactivés au départ d'un salarié ou à la sortie du réseau (les 20 identifiants), sur information du directeur du réseau et du gérant de la concession | 0,5 |
| a-2 | Droits par profil (vendeur, mécanicien, gérant), moindre privilège, accès limité aux commandes et aux demandes de la concession, authentification à deux facteurs, revue périodique des comptes et des droits | 0,5 |
| a-3 | Accès de KORALDIS Numérique : comptes nominatifs à privilèges, ouverts à la demande et pour une durée limitée, authentification à deux facteurs, actions tracées, revue | 0,5 |
| b-1 | PCA et PRA distingués ; durée maximale d'interruption (environ une demi-journée) et perte de données maximale admissible (environ une heure) justifiées par les témoignages | 0,5 |
| b-2 | Grandes lignes du PCA : activités critiques, mode dégradé des usines et du magasin, cellule de crise, communication aux concessionnaires | 0,5 |
| b-3 | Grandes lignes du PRA : sauvegardes hors de la salle et vérifiées, site de secours (par exemple au site intérieur), procédures de restauration écrites, exercices réguliers ; ISO 22301:2019 en principe | 0,5 |

**Réponse attendue**

**a) La gestion des identités et des accès** (a-1 à a-3)

La **gestion des identités et des accès** organise le cycle de vie de chaque identité (création, modification, suppression), les droits accordés selon le rôle, l'authentification et la revue périodique, pour que chaque accès soit nominatif, justifié, limité au nécessaire et traçable (F12 § 3). À CHANTIERS VORTANEL, les identifiants sont partagés, jamais retirés, tous dotés des mêmes droits, et personne ne les revoit : 20 identifiants de concessionnaires partis restent actifs, et l'un a servi à un concessionnaire passé chez un concurrent.

*Cycle de vie des comptes des concessionnaires* (a-1) :
- **Un compte par personne** pour les quelque 1 200 utilisateurs, à la place d'un identifiant par concession ; chaque concession désigne un gérant responsable de ses comptes.
- **Arrivée** : le gérant demande la création du compte d'un nouveau salarié, avec son profil ; le compte est créé par la DSI ou par le gérant dans un espace d'administration limité à sa concession.
- **Départ** : le gérant signale tout départ, et le compte est désactivé le jour même ; la **sortie d'un concessionnaire du réseau**, décidée par le directeur du réseau, déclenche la désactivation immédiate de tous ses comptes. Les 20 identifiants de concessionnaires partis sont désactivés tout de suite, et les deux usages de 2028 analysés.

*Droits, authentification et revue* (a-2) :
- **Profils** : vendeur (commandes, configurateur, suivi des livraisons), mécanicien (demandes de garantie, documentation technique), gérant (prix d'achat, administration des comptes de la concession) ; selon le **moindre privilège**, chacun n'a que les droits de son métier, et chaque concession ne voit que ses propres commandes et demandes.
- **Authentification à deux facteurs**, par exemple un mot de passe et un code reçu sur le téléphone, pour l'accès aux prix d'achat et aux demandes de garantie.
- **Revue** : chaque semestre, chaque gérant confirme la liste des comptes et des droits de sa concession ; la DSI rapproche la liste des concessions actives de celle du directeur du réseau, et les comptes inutilisés depuis trois mois sont suspendus.

*Accès de KORALDIS Numérique* (a-3) : le compte administrateur commun, permanent et sans trace est remplacé par des **comptes nominatifs à privilèges** pour chacun des cinq intervenants ; ils ne sont ouverts que **sur demande**, pour une intervention précise et une durée limitée, validée par la DSI ; ils exigent une authentification à deux facteurs ; leurs actions sur le portail et sur le serveur des échanges avec le PGI sont **enregistrées** et revues ; la liste des intervenants autorisés est revue à chaque départ d'un intervenant et au moins une fois par trimestre.

**b) Le PCA et le PRA du PGI** (b-1 à b-3)

Le **plan de continuité d'activité** (PCA) organise le **maintien** des activités critiques pendant la crise, au besoin en **mode dégradé** ; le **plan de reprise d'activité** (PRA) organise le **redémarrage** du système d'information et le **retour à la normale** après le sinistre. Deux objectifs les dimensionnent : la **durée maximale d'interruption admissible** (RTO) et la **perte de données maximale admissible** (RPO), mesurée par l'âge de la dernière copie utilisable (F12 § 4).

*Objectifs justifiés par l'annexe* (b-1) : le directeur de l'usine de Galmerande peut tenir « une demi-journée » sans le PGI avec des ordres de fabrication imprimés : la **durée maximale d'interruption** du PGI pour la production est d'environ **quatre heures**. La responsable du magasin peut ressaisir « une heure de mouvements de stock », pas une journée : la **perte de données maximale** est d'environ **une heure**. La comptabilité peut attendre quelques jours : elle n'est pas prioritaire dans la reprise. En mars 2028, la réalité a été de deux jours d'arrêt et d'une journée de saisies perdue, loin de ces objectifs.

*Grandes lignes du PCA* (b-2) :
- **Activités critiques** : lancement des ordres de fabrication, sorties de pièces du magasin et suivi des coques dans les deux usines, puis livraisons ; la comptabilité vient ensuite.
- **Mode dégradé** : ordres de fabrication et listes de pièces des jours suivants imprimés ou extraits chaque jour ; fiches de sortie de stock sur papier, ressaisies après la reprise ; consignes écrites pour chaque usine et pour le magasin.
- **Organisation de crise** : une cellule de crise (directrice des systèmes d'information, responsable de la sécurité du SI, directeurs des usines, directeur administratif et financier), qui décide du passage en mode dégradé et de la reprise ; liste de contacts, dont l'éditeur du PGI.
- **Communication** : information des concessionnaires sur les retards de livraison et des équipes sur les consignes.

*Grandes lignes du PRA* (b-3) :
- **Sauvegardes** : copies fréquentes, au moins toutes les heures pour les données des usines, conservées **hors de la salle de Galmerande**, dont une copie déconnectée ; vérification automatique que chaque copie est complète, alors que la copie incomplète du vendredi 3 mars n'avait pas été remarquée.
- **Site de secours** : un serveur de secours du PGI, par exemple dans le local technique du site intérieur, à 60 km, alimenté en continu par les données de Galmerande, sur lequel le PGI peut redémarrer en moins de quatre heures ; ou une solution équivalente en nuage.
- **Procédures** : ordre de redémarrage (PGI, liaisons avec le portail, postes des usines), rôles, contrôles de cohérence des données avant la reprise, ressaisie des fiches papier.
- **Exercices** : restauration et bascule essayées au moins chaque année, et non une seule fois depuis 2021, avec un compte rendu et des améliorations. La norme ISO 22301:2019 peut servir de cadre, en principe, pour organiser cette continuité : analyse des effets d'une interruption, plans, exercices.

**Réponses tolérées**
- Durée maximale d'interruption de quatre à huit heures, ou perte de données maximale de quelques heures au plus, si elles sont justifiées par les témoignages.
- Site de secours chez un hébergeur ou en nuage plutôt qu'au site intérieur, si la distance avec Galmerande et la reprise en moins d'une demi-journée sont respectées.
- Gestion des accès présentée par étapes (arrivée, mobilité, départ) ou en tableau ; mention d'un « coffre » des comptes à privilèges sans précision technique.
- Mention d'une refonte du portail comme occasion d'appliquer ces règles, si la réponse reste centrée sur les règles d'accès.

**Erreurs fréquentes**
- *PCA et PRA confondus*, ou PRA présenté comme la seule partie informatique du PCA (`ET-02`, `JUR-S02`).
- *Durée maximale d'interruption et perte de données maximale inversées*, ou fixées sans lien avec les témoignages (`ET-03`).
- *Identification, authentification et autorisation confondues* ; double authentification réduite à un mot de passe complexe (`ET-28`).
- *Réponse technique* (réglage des équipements) au lieu des règles et de l'organisation (`JUR-T12`).
- *Accès de l'ESN oubliés*, ou traités par l'analyse de son contrat — hors de la question (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, moindre privilège, comptes à privilèges, double authentification, revue | F12 § 3 ; F10 § 3.1 | notion de cours |
| PCA, PRA, RTO, RPO | maintien en mode dégradé, reprise, objectifs, sauvegardes, exercices | F12 § 4 | notion de cours |
| ISO 22301:2019 | norme d'exigences d'un système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |

---

### 3.5 – La fiabilité des données de l'état de durabilité (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) ». Limites : aucun assujettissement à déterminer, aucun seuil, aucun calcul d'indicateur ; les ESRS sont présentées par leur architecture, sans code d'exigence ni point de données ; la vérification n'est pas traitée comme un audit ; la gouvernance de la responsabilité sociétale, l'empreinte du numérique et la stratégie du SI responsable ne sont pas demandées.

**Annexes mobilisées** : annexe 3.5 (données collectées par tableurs envoyés par courriel, consolidation manuelle de dix semaines, formules modifiées, double comptage du gaz, définitions différentes entre filiales, rôle de la DSI jamais défini, format électronique souhaité par les banques, observations du vérificateur), annexe 3.6 (CSRD, ESRS révisées, format électronique) et annexe 1.1 (état de durabilité publié volontairement depuis l'exercice 2025, nombreux tableurs, PGI, troisième objectif de « VORTANEL 2031 »).

**Barème indicatif (3,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | CSRD et ESRS présentées en principe : état de durabilité fondé sur la double matérialité ; architecture des ESRS (deux normes transversales, normes thématiques environnementales, sociales et de gouvernance) ; vérification par un tiers indépendant | 0,5 |
| a-2 | Exigences sur les données : périmètre du groupe, définitions homogènes et écrites, données fiables, comparables et traçables jusqu'aux sources, contrôles, vérifiabilité ; format électronique non encore exigible | 0,5 |
| a-3 | Application à CHANTIERS VORTANEL : la publication volontaire selon les ESRS engage aux mêmes exigences de qualité ; écarts relevés dans l'annexe et par le vérificateur ; enjeu pour les banques, les loueurs et le troisième objectif de « VORTANEL 2031 » | 0,5 |
| b-1 | Mesure 1 : référentiel de reporting (dictionnaire des indicateurs : définition, périmètre, source, méthode, propriétaire, contrôles), commun au groupe et aux filiales | 0,5 |
| b-2 | Mesure 2 : collecte outillée et automatisée (extractions directes du PGI et de la paie, données des compteurs, saisie contrôlée des filiales dans un outil unique, circuit de validation) à la place des tableurs envoyés par courriel | 0,5 |
| b-3 | Mesure 3 : piste d'audit et contrôles (chaque chiffre relié à sa source, historique des modifications, droits d'accès, contrôles de cohérence et de variation, conservation des versions) | 0,5 |
| b-4 | Rôle de la DSI défini et distingué : architecte de la collecte et garante de la qualité et de la traçabilité des données, aux côtés de la responsable de la durabilité, propriétaire des indicateurs, et du vérificateur, qui reste indépendant | 0,5 |

**Réponse attendue**

**a) Les exigences de la CSRD et des ESRS** (a-1 à a-3)

La **CSRD** (directive (UE) 2022/2464, modifiée en 2025 et par la directive « Omnibus I » de 2026) organise la publication d'informations de durabilité dans un **état de durabilité**. Ces informations portent à la fois sur les impacts de l'entreprise sur l'environnement et les personnes et sur les effets des enjeux de durabilité sur l'entreprise : c'est la **double matérialité**. Elles sont vérifiées par un tiers indépendant. Les **ESRS** en fixent le contenu : deux normes transversales (exigences générales, informations générales) et des normes thématiques environnementales (dont le climat, et les ressources et l'économie circulaire), sociales (dont le personnel de l'entreprise) et de gouvernance (conduite des affaires) (annexe 3.6 ; fiche commune § 1 et § 2) (a-1).

Pour être publiées et vérifiées, ces informations doivent reposer sur des **données de qualité** (a-2) :
- un **périmètre** qui est celui du groupe : la société mère et ses trois filiales ;
- des **définitions écrites et homogènes** pour chaque indicateur, appliquées de la même façon par toutes les entités, pour des chiffres comparables d'une entité et d'une année à l'autre ;
- des données **exactes et complètes**, issues de sources identifiées et collectées selon une méthode décrite ;
- une **traçabilité** de chaque chiffre publié jusqu'aux documents sources (factures, bordereaux, extractions), avec des **contrôles** documentés, pour que le vérificateur puisse refaire le chemin ;
- une publication dans un format électronique lisible par une machine est attendue à terme, mais le balisage n'est pas exigible tant que les règles ne sont pas adoptées (annexe 3.6).

**Pour CHANTIERS VORTANEL** (a-3) : le groupe n'a pas à déterminer s'il est soumis à la CSRD ; mais en publiant volontairement selon les ESRS, à la demande de ses banques et de grands loueurs, il s'engage sur la même qualité de données, faute de quoi l'état perd sa crédibilité. Or l'annexe 3.5 en est loin : une quarantaine de tableurs envoyés par courriel en plusieurs versions, des formules modifiées sans trace (le gaz du site intérieur compté deux fois, soit environ 10 % d'énergie en trop), aucune piste d'audit entre les chiffres publiés et les sources, des définitions différentes entre filiales (effectifs en personnes ou en équivalents temps plein, accidents avec ou sans arrêt), des tableurs sans contrôle d'accès, dix semaines de consolidation à la main, et une DSI absente. Le vérificateur le relève point par point. Enfin, l'objectif de réduire de 30 % l'empreinte carbone par bateau ne pourra être suivi qu'avec des données d'énergie, de matières et de transport fiables d'une année à l'autre.

**b) Trois mesures et le rôle de la DSI** (b-1 à b-4)

1. **Un référentiel de reporting commun au groupe** (b-1) : un dictionnaire des indicateurs qui fixe, pour chacun, sa définition (par exemple, effectifs en personnes et en équivalents temps plein, accidents avec arrêt et sans arrêt distingués), son périmètre, sa source, sa méthode de calcul, sa fréquence, son propriétaire et ses contrôles ; validé par la responsable de la durabilité et la direction, appliqué par les trois filiales. C'est la réponse aux observations n° 1 et n° 4 du vérificateur.
2. **Une collecte outillée et automatisée** (b-2) : un outil unique de collecte des données de durabilité, à la place des tableurs envoyés par courriel ; alimenté **automatiquement** par les extractions du PGI (résines, fibres, livraisons) et du logiciel de paie, et par les relevés des compteurs d'énergie des deux usines ; avec une **saisie contrôlée** pour ce qui reste manuel (bordereaux de déchets, données des filiales) : champs obligatoires, unités imposées, contrôles de vraisemblance, pièce justificative jointe ; et un **circuit de validation** par le propriétaire de chaque indicateur. La consolidation devient un traitement, et non dix semaines de copier-coller.
3. **Une piste d'audit et des contrôles** (b-3) : chaque chiffre publié est relié à ses données sources et aux documents justificatifs ; toute modification est **historisée** (qui, quand, pourquoi) ; les droits d'accès sont limités (chaque usine et chaque filiale saisit ses seules données, le propriétaire valide) ; des contrôles de cohérence et de variation d'une période à l'autre signalent les écarts anormaux, comme le double comptage du gaz ; les versions publiées sont conservées. C'est la réponse aux observations n° 2, n° 3 et n° 5.

**Le rôle de la DSI** (b-4) est défini par écrit : elle est l'**architecte de la collecte** (choix ou adaptation de l'outil, liaisons avec le PGI, la paie et les compteurs, préparation du futur format électronique) et la **garante de la qualité et de la traçabilité des données** (contrôles automatiques, piste d'audit, droits d'accès, sauvegarde, conservation des versions). La responsable de la durabilité reste **propriétaire des indicateurs** et de leur contenu ; le vérificateur reste **indépendant** et ne construit pas le dispositif qu'il vérifie. Prolongement possible, valorisé mais non exigé, l'avancement peut être suivi par un indicateur : **taux d'indicateurs publiés traçables jusqu'à leur source** = indicateurs de l'état de durabilité dont chaque chiffre est relié à ses données et documents sources dans l'outil / indicateurs publiés ; source : outil de collecte et revue de la responsable de la durabilité ; fréquence : à chaque clôture annuelle ; cible : 100 % pour l'exercice 2029 ; axe : gouvernance.

**Réponses tolérées**
- Autres mesures justes : nommer un responsable des données de durabilité dans chaque usine et chaque filiale ; former les contributeurs ; outil de collecte fourni par un éditeur ou module du PGI, si la piste d'audit est assurée.
- Mention de la double matérialité comme point de départ des données à collecter, sans développement.
- Mesures présentées dans un autre ordre ou regroupées, si les trois apports (définitions, collecte, piste d'audit) sont présents.
- Indicateur de suivi, valorisé s'il est proposé ; indicateur différent accepté s'il porte les cinq caractéristiques (par exemple, nombre d'observations du vérificateur sur la qualité des données, cible : aucune).

**Erreurs fréquentes**
- *CSRD réduite à un rapport annuel* ou *rôle de la DSI confondu avec celui du vérificateur* (`ET-17`).
- *Assujettissement ou seuils calculés*, *codes d'exigences des ESRS* ou *assurance présentée comme bientôt plus exigeante* — non attendus et non conformes à la position retenue pour la session 2027.
- *Calcul de l'empreinte carbone* ou *empreinte du numérique* au lieu de la fiabilité des données — hors de la question (`JUR-T07`).
- *Mesures purement techniques* (« acheter un logiciel ») sans définitions, propriétaires ni contrôles (`JUR-T11`).
- *Mesures génériques*, sans les faits de l'annexe (double comptage, définitions des filiales, observations du vérificateur) (`JUR-T01`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | directive (UE) 2022/2464, modifiée par les directives (UE) 2025/794 et 2026/470 : état de durabilité, double matérialité, vérification ; assujettissement non déterminé | `csrd` ; fiche commune § 1 et § 5 | en vigueur |
| Omnibus I | directive (UE) 2026/470 : champ révisé, balisage non exigible tant que les règles ne sont pas adoptées | `csrd_omnibus` ; fiche commune § 3 | en vigueur ; non transposée en France |
| ESRS révisées | règlement délégué (UE) 2026/1563 du 3 juillet 2026 : architecture (transversales, thématiques E, S, G) | `esrs_2026` ; fiche commune § 2 | applicable aux exercices ouverts à compter du 01/01/2027, option pour 2026 |
| Données de durabilité et SI | collecte, traçabilité, fiabilité ; DSI architecte de la collecte et garante de la qualité | F14 § 0 ; F10 § 3.2 et § 3.5 | notion de cours |
