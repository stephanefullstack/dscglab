# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 98 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire : données de référence, métadonnées, entrepôt ; § 7, interopérabilité et ses niveaux, API, formats ouverts ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie et archivage ; § 8.5, dépendance et réversibilité ; § 8.6, monétisation, valeur et donnée comme actif), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, tableau de bord ; § 4, qualité d'un extrait ; § 5, corrélation et causalité), F09 performance du SI (§ 2, contrôle de gestion appliqué aux SI, structure des dépenses, ratio de cadrage ; § 4, tableau de bord SI et indicateurs à cinq champs ; § 7, benchmark fictif), F15 RGPD opérationnel (§ 2, registre des traitements ; § 4, protection des données dès la conception), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, référentiels datés, indicateurs, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les données du dossier de crédit immobilier | `2.1.a` Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes ; `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 4 |
| 2.2 Les départs de clients | `2.2.b` Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution | 3 |
| 2.3 Le patrimoine de données d'ESCAVELLE | `2.3.f` Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques | 2,5 |
| 2.4 Le pilotage de la performance du canal numérique | `3.1.a` Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord | 2,5 |
| **Dossier 2 – Organiser et analyser les données des clients et piloter la performance du système d'information** |  | **12** |

Répartition indicative : connaissances (cohérence, qualité et circulation des données, interopérabilité et ses niveaux, identifiant et données de référence, API et formats ouverts, propriétaire et intendant des données, chaîne de traitement des données, nettoyage, entrepôt, méthodes d'analyse, patrimoine de données, valeur d'usage et valeur d'échange, anonymisation et pseudonymisation, ratio de cadrage, tableau de bord et indicateur à cinq champs) environ 3,5 points (la moitié des items 2.1-2 à 2.1-6, l'item 2.2-1, la moitié des items 2.2-4 et 2.2-5, la moitié des items 2.3-1 et 2.3-2, la moitié de l'item 2.4-1 et le tiers de l'item 2.4-3, qui mêlent définition et application) ; analyse des annexes et recommandations environ 8,5 points, soit 71 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les données du dossier de crédit immobilier (4 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.a` « Structurer et organiser les données dans le système d'information afin d'en garantir la cohérence, la qualité, la circulation fluide et l'interopérabilité avec d'autres systèmes », et `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », appliqués aux données d'un dossier de crédit immobilier saisies dans quatre outils et échangées avec des courtiers, un assureur et des notaires ; l'interopérabilité est traitée sur le plan technique et sur le plan organisationnel, comme le veut le programme. Limites : aucun modèle de données (ni modèle conceptuel, ni modèle relationnel), aucune requête, aucun dictionnaire de données à construire ; aucun détail technique des échanges ; aucune réglementation du crédit, aucun droit bancaire ; l'architecture du poste de travail des conseillers n'est pas en cause (dossier 1).

**Annexes mobilisées** : annexe 2.1 (9 000 dossiers par an, 40 % apportés par une quinzaine de courtiers en PDF d'une quarantaine de pages ; trois ou quatre saisies ; quatre numéros sans identifiant commun ; 50 dossiers sur 200 avec une différence de montant, de durée ou de garantie ; environ 600 courriels de notaires par mois ; six semaines contre trois chez d'autres banques ; outil d'instruction isolé, maintenu par deux développeurs ; schéma du parcours) ; annexe 1.1 (outil d'instruction de 2012, gestion électronique des documents, socle et poste de travail fournis par NOVELLAN, plan « Proches et engagés 2032 ») ; annexe 2.5 (RGPD, ISO/IEC 25012, DAMA-DMBOK).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois défauts de l'organisation des données, tirés de l'annexe 2.1, chacun avec sa conséquence (saisies multiples et ressaisie des PDF ; aucun identifiant commun ni source qui fasse foi ; un dossier sur quatre incohérent ; échanges non structurés avec les courtiers, l'assureur et les notaires ; outil d'instruction isolé) ; 0,5 pt par défaut | 1,5 |
| 2 | Identifiant unique du dossier, attribué dès la demande et porté par tous les outils et les partenaires ; données de référence du dossier tenues en un seul point qui fait foi, les autres outils les recevant sans ressaisie | 0,5 |
| 3 | Règles de cohérence et de qualité : contrôles à la saisie, contrôle automatique avant la mise en place du prêt, dimensions de la qualité (ISO/IEC 25012) suivies par un indicateur, propriétaire et intendant des données du dossier | 0,5 |
| 4 | Circulation interne : saisie unique, alimentation automatique de l'outil d'instruction, de l'assureur et du socle, pièces rangées sous le numéro du dossier, état d'avancement partagé avec le conseiller, le client et le courtier | 0,5 |
| 5 | Interopérabilité technique et syntaxique : rôle des API et des formats ouverts présenté et appliqué aux courtiers, à l'assureur et aux notaires (données structurées au lieu du PDF et du courriel) | 0,5 |
| 6 | Interopérabilité sémantique et organisationnelle : vocabulaire et listes de valeurs communs, conventions d'échange (qui transmet quoi, quand, avec quel délai, qui corrige), responsable et suivi des échanges, processus internes revus | 0,5 |

**Réponse attendue**

**Trois défauts** (1,5 pt, 0,5 par défaut appliqué avec sa conséquence) parmi :
1. **Des saisies multiples** : les mêmes données (emprunteurs, projet, montant, durée, taux, garanties) sont saisies trois fois, quatre avec l'assurance emprunteur, par trois équipes différentes ; les 40 % de dossiers apportés par les courtiers (environ 3 600 par an) arrivent en PDF et sont ressaisis en plus. *Conséquence* : du temps perdu, des erreurs de saisie, un délai de six semaines quand d'autres banques répondent en trois.
2. **Aucun identifiant commun ni source qui fasse foi** : numéro de demande, numéro d'instruction, numéro d'adhésion, numéro de prêt et référence du courtier coexistent ; on retrouve un dossier par le nom de l'emprunteur. *Conséquence* : impossible de suivre un dossier de bout en bout, de rapprocher les outils ou de dire au client, au courtier et au notaire où il en est ; « personne ne sait laquelle fait foi » (M. FARANDEL).
3. **Des données incohérentes** : un dossier contrôlé sur quatre (50 sur 200) présente une différence de montant, de durée ou de garantie entre l'outil d'instruction et le socle, le plus souvent parce qu'une modification du plan de financement n'a été reportée que dans un outil. *Conséquence* : un prêt mis en place qui ne correspond pas à l'accord, une assurance ou une garantie erronée, une information fausse donnée au notaire ; l'exactitude et la cohérence des données ne sont pas assurées.
4. **Des échanges non structurés avec l'extérieur** : PDF des courtiers, extranet de l'assureur rempli à la main, environ 600 courriels de notaires par mois en texte libre. *Conséquence* : aucune interopérabilité, chaque échange passe par une personne.
5. **Un outil d'instruction isolé** : développé en 2012, maintenu par deux développeurs, il n'échange aucune donnée. *Conséquence* : un silo qui impose la ressaisie, et une dépendance à deux personnes.

**Les notions** (intégrées aux items 2 à 6) : la **cohérence** veut qu'une même donnée ait la même valeur dans tous les outils ; la **qualité** se mesure selon les caractéristiques d'ISO/IEC 25012 (exactitude, complétude, cohérence, actualité, accessibilité : annexe 2.5) ; la **circulation** veut qu'une donnée saisie une fois parvienne sans ressaisie à tous ceux qui en ont besoin ; l'**interopérabilité** est la capacité de systèmes différents à échanger des données et à les utiliser sans intervention manuelle ; elle se joue à quatre niveaux, **technique** (moyens d'échange), **syntaxique** (formats), **sémantique** (même sens des données) et **organisationnel** (processus, responsabilités, engagements) (F07 § 7).

**L'organisation proposée**

- **Un identifiant unique et des données de référence** (0,5 pt) : un **numéro de dossier unique** est attribué dès la première saisie, en agence ou à la réception de la demande d'un courtier ; tous les outils le portent (poste des conseillers, outil d'instruction, gestion électronique des documents, socle) et il est communiqué au client, au courtier, à l'assureur et au notaire ; la correspondance avec les anciens numéros est conservée. Les **données de référence du dossier** (emprunteurs, repérés par leur numéro de client du socle ; projet ; plan de financement ; montant, durée, taux ; garanties ; assurance ; étape du dossier) sont tenues **en un seul point qui fait foi** pendant l'instruction ; toute modification du plan de financement s'y fait, datée, et se diffuse aux autres outils, qui reçoivent les données sans les ressaisir. Après l'accord, le socle de NOVELLAN est alimenté à partir de ce point.
- **Des règles de cohérence et de qualité** (0,5 pt) : des **contrôles à la saisie** (champs obligatoires, type de garantie choisi dans une liste fermée, montant égal au besoin du plan de financement) ; un **contrôle automatique avant la mise en place du prêt**, qui bloque toute différence de montant, de durée ou de garantie entre l'accord et le socle ; un **indicateur de qualité** suivi chaque mois, par exemple la part des dossiers sans aucune différence entre l'accord et le prêt mis en place (trois sur quatre aujourd'hui, cible : tous) ; des **responsables** : le directeur des crédits comme propriétaire des données du dossier (définitions, règles, qualité attendue) et un intendant au service des crédits, qui veille aux contrôles et aux corrections, rôles que décrit le DAMA-DMBOK (annexe 2.5 ; F07 § 8.1 à 8.3).
- **La circulation interne** (0,5 pt) : saisie unique, au plus près de la source (le conseiller, ou les données transmises par le courtier) ; alimentation automatique de l'outil d'instruction, de la demande d'adhésion à l'assureur et du socle ; pièces justificatives rangées dans la gestion électronique des documents sous le numéro du dossier ; **état d'avancement** du dossier (étape, pièces manquantes, date prévue de l'accord et du versement des fonds) mis à jour automatiquement et visible par le conseiller, par le client dans l'application et par le courtier. Les appels « où en est mon dossier ? » diminuent et le délai se raccourcit.
- **L'interopérabilité technique et syntaxique : API et formats ouverts** (0,5 pt) : une **interface de programmation (API)** est un point d'accès publié par une application, qui permet à une autre application de lui transmettre ou de lui demander des données de façon automatisée, selon un contrat stable (données échangées, versions, droits d'accès) ; un **format ouvert** a une spécification publique, utilisable sans dépendre d'un éditeur (XML, JSON, CSV), et porte des **données structurées**, lisibles par une machine, là où un PDF n'est lisible que par une personne (F07 § 7). Appliqué au cas :
  - *courtiers* : ils transmettent les données de la demande dans un format structuré commun, par une API ou un dépôt de fichier, avec les pièces jointes et le numéro de dossier ; ils reçoivent par la même voie l'état d'avancement et la décision ; la ressaisie de 3 600 dossiers par an disparaît ;
  - *assureur* : la demande d'adhésion lui est transmise automatiquement et il renvoie sa décision et son numéro d'adhésion ; l'extranet n'est plus rempli à la main ;
  - *notaires* : un accès sécurisé à l'état des fonds d'un dossier (montant, date prévue du versement), ou un message structuré envoyé automatiquement à chaque étape, remplace les 600 courriels mensuels.
- **L'interopérabilité sémantique et organisationnelle** (0,5 pt) : sans elle, la technique ne suffit pas. Sur le plan **sémantique**, les données échangées doivent avoir le même sens pour tous : définitions communes (montant du prêt, type de garantie, date de versement des fonds) et listes de valeurs partagées avec les courtiers et l'assureur. Sur le plan **organisationnel** : des **conventions d'échange** avec chaque catégorie de partenaires (données transmises, moment, délai de réponse, traitement d'une erreur, interlocuteur en cas d'incident) ; un **responsable des échanges** au service des crédits et un suivi des échanges en cours ; un point régulier avec les courtiers ; et, en interne, des processus revus : qui saisit, qui valide, qui modifie le plan de financement.
- **Les priorités et les conditions** (non exigées par la question, valorisées dans les items 2 à 6) : 1) d'abord l'identifiant unique et le contrôle de cohérence avant la mise en place, qui réduisent vite le risque d'erreur ; 2) ensuite les échanges structurés avec les courtiers (40 % des dossiers) et l'assureur ; 3) enfin l'accès des notaires et l'état d'avancement pour les clients. Conditions : l'outil de 2012 doit être ouvert par des API ou remplacé, décision à prendre avec la DSI au vu de sa fragilité ; le socle de NOVELLAN doit accepter d'être alimenté automatiquement, demande à porter auprès du groupement (objectif 3 de « Proches et engagés 2032 ») ; les données des emprunteurs sont des données personnelles protégées par le RGPD (annexe 2.5) : on ne transmet à l'assureur et au notaire que les données nécessaires (minimisation), par des échanges sécurisés, et la protection des données est prise en compte dès la conception (F15 § 4). Résultats à mesurer : délai de réponse (six semaines, objectif trois), part des dossiers sans différence, courriels des notaires.

**Réponses tolérées**
- Point de référence du dossier situé dans un outil d'instruction rénové, dans un module de crédit proposé par NOVELLAN ou dans un « dossier de crédit de référence » distinct, si l'identifiant et les règles restent maîtrisés par la banque et si les autres outils ne ressaisissent plus.
- Plateforme d'échanges unique avec les partenaires, échange de données informatisé (EDI) ou portail des courtiers, s'ils sont reliés au numéro de dossier et à des données structurées.
- Défaut « dépendance à deux développeurs » ou « délai de six semaines » retenu comme l'un des trois défauts, s'il est relié à l'organisation des données.
- Signature électronique ou dépôt des pièces depuis l'application, cités en complément, sans remplacer l'organisation des données.

**Erreurs fréquentes**
- *Interopérabilité réduite à la technique* (`ET-36`) — des API sans vocabulaire commun ni conventions d'échange laissent les divergences intactes.
- *Modèle conceptuel ou relationnel construit* (`ET-23`, `JUR-T07`) — non demandé : l'organisation se décrit et se justifie.
- *Solution réduite à un outil à acheter* (`JUR-S06`) — sans identifiant, sans règles de cohérence ni responsables.
- *Référentiel de données maîtres évoqué sous son sigle sans le développer* (`ET-13`) — il se confond avec la gestion des terminaux mobiles.
- *Détail technique des échanges* (formats de messages, sécurité des API) ou *analyse de la réglementation du crédit* — exclus par l'énoncé.
- *Défauts cités sans conséquence ni chiffre de l'annexe* (`JUR-T03`, `JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | caractéristiques de la qualité : exactitude, complétude, cohérence, actualité, accessibilité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | référentiel de gestion des données ; rôles de propriétaire et d'intendant ; domaine de l'intégration et de l'interopérabilité | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.5 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | minimisation et sécurité des données transmises, protection dès la conception, en principe | `rgpd` ; F15 § 4 ; annexe 2.5 | en vigueur |
| Interopérabilité, niveaux, API, formats ouverts | définitions | F07 § 7 | notion de cours |

---

### 2.2 – Les départs de clients (3 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.b` « Chaîne de traitement des données : collecte, nettoyage, structuration, analyse, restitution », appliquée à l'analyse des départs de clients particuliers à partir de cinq sources ; le nettoyage traite trois défauts nommés par l'énoncé. Limites : aucun calcul statistique, aucun développement d'apprentissage automatique, aucun choix ni aucune manipulation d'outil ; RGPD en principe, sans fondement des traitements ni droits des personnes ; aucune donnée de santé ; l'audit du centre de relation client n'est pas en cause (dossier 3) : ses demandes ne sont qu'une source.

**Annexes mobilisées** : annexe 2.2 (clôtures de 4 % à 6 % des clients actifs ; cinq sources, leurs outils, leurs identifiants et leurs accès ; comptes joints comptés deux fois, environ un tiers des clôtures ; motif vide dans 60 % des clôtures ; trois définitions du client actif, de 230 000 à 280 000 clients ; rapport PDF d'une quarantaine de pages, sans nom de client, lu par une dizaine de directeurs ; souhait de Mme VARSOLIER ; motifs renseignés) ; annexe 1.1 (58 agences, socle, poste de travail et application fournis par NOVELLAN, outil de suivi des demandes loué en ligne, tableurs, objectif de proximité) ; annexe 2.5 (RGPD, ISO/IEC 25012).

**Barème indicatif (3 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Chaîne de traitement présentée comme une démarche (collecte, nettoyage, structuration, analyse, restitution) au service d'une décision : retenir les clients à temps | 0,5 |
| 2 | Collecte : les cinq sources, l'identifiant de rapprochement (numéro de client du socle, correspondance pour le centre de relation client et les enquêtes), des extractions automatiques et régulières, finalité et minimisation (RGPD en principe) | 0,5 |
| 3 | Nettoyage traitant les trois défauts : un départ compté par client et non par compte ; motif obligatoire dans une liste fermée et historique marqué « inconnu » ; une seule définition du client actif, validée, documentée et appliquée à tout l'historique | 1 |
| 4 | Structuration : données historisées dans un entrepôt (ou un magasin de données de la relation client), une ligne par client et par mois, axes d'analyse (agence, segment, ancienneté, motif, canal) ; règles documentées et journal des rejets | 0,5 |
| 5 | Analyse et restitution : analyse descriptive puis exploratoire des signaux de départ, prudence (corrélation et causalité) ; tableau de bord par agence avec les clients à contacter, accès limité, actions suivies, accompagnement des directeurs | 0,5 |

**Réponse attendue**

**La chaîne de traitement** (0,5 pt) est une démarche, pas un outil : elle **collecte** les données utiles, les **nettoie**, les **structure** dans une base conçue pour l'analyse, les **analyse** et les **restitue** à ceux qui décident, puis suit les décisions (F08 § 1 ; jury 2025 : collecte, ETL, entrepôt, restitution). Ici, la décision est concrète : savoir combien de clients chaque agence perd, pourquoi, et lesquels appeler avant qu'ils partent (souhait de Mme VARSOLIER), pour « rester la banque de proximité » (objectif 1).

**La collecte** (0,5 pt) :
- Les cinq sources de l'annexe : clôtures (socle), contacts (poste des conseillers), connexions (application), demandes et réclamations (outil du centre de relation client), satisfaction (tableur).
- Un **identifiant pivot** : le numéro de client du socle. Le centre de relation client repère les clients par leur nom et leur date de naissance, les enquêtes par leur adresse électronique : il faut une table de correspondance, puis faire saisir le numéro de client à la source dans ces deux outils.
- Des **extractions automatiques et régulières** (mensuelles, hebdomadaires pour les signaux), à obtenir de NOVELLAN à la place des extractions à la demande ; l'export manuel du centre et le tableur des enquêtes sont remplacés par des transferts planifiés.
- Le **RGPD** en principe (annexe 2.5) : une finalité déterminée (prévenir les départs et améliorer le service), les seules données nécessaires (minimisation : pas de notes libres des conseillers si elles ne servent pas), une durée de conservation fixée, l'inscription du traitement au registre et l'avis du délégué à la protection des données (F15 § 2).

**Le nettoyage des trois défauts** (1 pt) :
1. **Les comptes joints** : on compte des **clients** et non des comptes. Un départ est un client qui n'a plus aucun compte actif à la banque ; la clôture d'un compte joint, rattachée à ses deux titulaires par leur numéro de client, n'est un départ que pour le titulaire qui n'a plus d'autre compte ; la règle est écrite et appliquée à tout l'historique, sinon le taux reste surestimé (environ un tiers des clôtures concernent un compte joint).
2. **Le motif absent** : il se corrige **à la source**. À la clôture, le motif devient obligatoire et se choisit dans une **liste fermée** (déménagement, frais, offre d'une banque en ligne, crédit accordé ailleurs, insatisfaction du service, autre à préciser), saisie par le conseiller ou demandée au client. Pour l'historique, on complète ce qui peut l'être par rapprochement (demande de clôture ou réclamation enregistrée au centre de relation client, réponse à une enquête) et on marque le reste « inconnu », sans l'inventer ni supprimer les lignes. Un indicateur de complétude du motif est suivi (40 % aujourd'hui).
3. **Le « client actif »** : **une seule définition**, proposée par la directrice du marché des particuliers, qui en est propriétaire, validée par le comité de direction et **documentée** (définition, règle, source), puis appliquée par la direction du marché, le contrôle de gestion et NOVELLAN. Selon la définition, la base va de 230 000 à 280 000 clients : le taux de départ change avec elle. La série du rapport rapporte en outre des comptes clôturés à des clients actifs, et, avec la définition « au moins un mouvement par mois », un client qui délaisse son compte courant sort du dénominateur. Il faut donc **recalculer 2026 à 2028 en clients, avec la définition unique retenue**, avant de conclure que les départs passent de 4 % à 6 % : la hausse peut être en partie un effet de mesure (prudence d'interprétation).

**La structuration** (0,5 pt) : les données nettoyées sont chargées dans un **entrepôt de données** (ou un magasin de données consacré à la relation client), base orientée sujet, intégrée, historisée et non volatile (F07 § 1 et 6) : une ligne par client et par mois, avec ses produits, ses contacts, ses connexions, ses demandes, sa note de satisfaction, et, le cas échéant, son départ et son motif ; axes d'analyse : agence, conseiller, segment, ancienneté, canal utilisé. Les règles de nettoyage et les définitions sont documentées (métadonnées) ; les lignes rejetées sont tracées dans un journal des rejets ; le chargement est automatique.

**L'analyse et la restitution** (0,5 pt) :
- **Analyse descriptive** : départs nets par agence, par segment et par motif, et leur évolution, avec une définition stable ; **analyse exploratoire** : les signaux qui précèdent un départ dans les données disponibles (baisse des connexions, réclamation non résolue, note de satisfaction faible, absence de contact depuis longtemps, crédit immobilier pris ailleurs). Une **analyse prédictive** (score de risque de départ) pourra venir ensuite, interprétée et non construite par la direction, et toujours soumise au jugement du conseiller. Une corrélation n'est pas une causalité : un client qui se connecte moins n'est pas forcément sur le départ (F08 § 2 et 5).
- **Restitution** : le PDF de quarante pages laisse la place à un **tableau de bord par agence**, mis à jour chaque mois, qui montre en une page les départs nets, leurs motifs et la tendance, avec la **liste des clients qui présentent des signes de départ**, visible par la seule agence du client (confidentialité). Les directeurs sont accompagnés (présentation en réunion d'agence, formation à la lecture) et les **actions menées** (appel, rendez-vous) et leur résultat sont enregistrées, ce qui permet de mesurer l'efficacité des actions et d'améliorer les signaux.

**Réponses tolérées**
- Lac de données proposé pour les commentaires des enquêtes et les notes, en complément de l'entrepôt et sous gouvernance.
- Foyer retenu comme unité de comptage à la place du client, si la règle est écrite et appliquée à tout l'historique.
- Autre définition du client actif (par exemple, détenir un compte courant avec au moins un mouvement par mois), si elle est unique, justifiée et documentée.
- Outils cités en exemple (tableur avancé, logiciel de visualisation), s'ils ne remplacent pas la démarche.

**Erreurs fréquentes**
- *Chaîne réduite à un outil de visualisation* (`ET-05`, `JUR-D02`) — sans nettoyage, ni entrepôt, ni accompagnement des directeurs.
- *Étape de nettoyage oubliée* (`JUR-D01`) — les trois défauts restent et le taux de départ reste faux.
- *Lignes sans motif supprimées* ou *motifs inventés* — on marque « inconnu » et on corrige à la source.
- *Corrélation présentée comme causalité* (`ET-26`) ; *hausse de 4 % à 6 % prise pour acquise* sans recalcul en clients avec une définition unique (`JUR-D06`).
- *Modèle d'apprentissage automatique construit ou calcul statistique* — non demandés.
- *Liste nominative diffusée à tous les directeurs*, ou collecte de données sans lien avec la finalité — contraire aux principes du RGPD (annexe 2.5).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Chaîne décisionnelle, entrepôt de données, méthodes d'analyse, corrélation et causalité | définitions et méthode | F08 § 1, 2, 4 et 5 ; F07 § 1 et 6 | notion de cours |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalité, minimisation, conservation limitée, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 2 ; annexe 2.5 | en vigueur |
| ISO/IEC 25012 (2008), modèle de qualité des données | complétude, cohérence, exactitude des données nettoyées | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.5 | en vigueur |

---

### 2.3 – Le patrimoine de données d'ESCAVELLE (2,5 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.f` « Notions de valeur, de patrimoine immatériel et de risque lié aux actifs numériques », appliquées aux données de cinquante ans de relation client, détenues en grande partie par le groupement, et à une proposition de mise en commun de données rendues anonymes. Limites : aucun traitement comptable, aucune valorisation financière des données ; aucune analyse juridique du partage des données ni de l'anonymisation ; aucune souveraineté de l'hébergement à apprécier ; aucune mesure technique de sécurité détaillée (dossier 3).

**Annexes mobilisées** : annexe 2.3 (données depuis 1978 ; reprise de 2000 à 2015 par NOVELLAN ; aucun accès direct, 40 extractions en 2027, quatre semaines, 200 k€ ; archives de 1978 à 1999 sur cartouches illisibles, lecteur en panne depuis 2026 ; plus de 2 000 tableurs de données de clients ; fuite chez une banque voisine ; observatoire proposé par NOVELLAN, agrégation par commune, au moins dix commerces par case, résultats conservés par NOVELLAN, environ 1 M€ par an pour les cinq banques ; positions des administrateurs) ; annexe 1.1 (produit net bancaire de 190 M€, 140 000 sociétaires, valeurs coopératives, objectif 3 du plan) ; annexe 2.5 (RGPD, anonymisation, DAMA-DMBOK).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Patrimoine de données défini (actif immatériel) ; valeur d'usage appréciée : connaissance des clients, crédit, départs, proximité ; une valeur amoindrie par l'accès lent et payant et l'absence d'inventaire | 0,5 |
| 2 | Valeur d'échange appréciée de façon critique à partir de l'observatoire : recettes modestes, intérêt pour le territoire, conditions (anonymisation effective, maîtrise des résultats, confiance des sociétaires) | 0,5 |
| 3 | Quatre risques appliqués aux faits : perte, fuite, obsolescence, dépendance | 0,5 |
| 4 | Trois mesures de protection appliquées au cas (inventaire et responsables, accès et copie de ses données obtenus du groupement, sauvetage et tri des archives, réduction des copies, conditions mises à l'observatoire) | 1 |

**Réponse attendue**

**Le patrimoine de données et sa valeur d'usage** (0,5 pt) : le **patrimoine de données** est l'ensemble des données qu'une organisation détient et exploite, considérées comme un **actif immatériel** : elles ont une valeur, un coût d'entretien et des risques, et doivent être inventoriées, classées, protégées et gouvernées (F07 § 8.6 ; programme 2.3, sans traitement comptable). La **valeur d'usage** est celle que la banque tire de l'exploitation de ses données pour ses propres décisions et services. Pour ESCAVELLE, elle est élevée : cinquante ans d'historique des comptes, des crédits et des contacts permettent de connaître les clients et leurs projets, d'instruire un crédit, de repérer les départs (question 2.2), de conseiller au bon moment ; c'est un avantage de la banque de proximité face aux banques en ligne (objectif 1). Mais cette valeur est **amoindrie** : la banque n'a pas d'accès direct à ses données, chaque extraction prend quatre semaines et coûte en moyenne 5 k€ (200 k€ pour 40 extractions), et faute d'inventaire elle ne sait pas exactement ce qu'elle possède.

**La valeur d'échange** (0,5 pt) est ce que des tiers seraient prêts à payer pour les données ou pour un service qui en est tiré. L'observatoire en donne la mesure : environ 1 M€ par an **pour les cinq banques réunies**, soit moins de 1 % du produit net bancaire d'ESCAVELLE même si elle en recevait la totalité. La valeur d'échange est donc modeste, et elle a une contrepartie (F07 § 8.6, monétisation abordée de façon critique) :
- un **intérêt réel pour le territoire**, conforme à la vocation coopérative (position de l'administratrice) ;
- des **conditions** : des données **rendues anonymes de façon effective** : une agrégation par commune avec au moins dix commerces par case est un bon principe, mais elle ne suffit pas, car un commerce dominant peut faire l'essentiel des montants d'une case, et le seuil ne couvre ni les ouvertures et fermetures de comptes professionnels ni les dépôts des entreprises, qui, dans une petite commune, peuvent ne concerner qu'une ou deux entreprises reconnaissables ; des données seulement pseudonymisées resteraient des données personnelles (annexe 2.5) ; la **maîtrise des résultats**, que NOVELLAN conserverait, ce qui accroîtrait la dépendance ; la **confiance des sociétaires**, qui peuvent voir dans la vente de « leurs affaires » une rupture avec les valeurs coopératives (position de l'administrateur) ;
- une **recommandation** possible : ne pas trancher avant d'avoir inventorié et protégé le patrimoine (position de la présidente) ; envisager ensuite l'observatoire si l'anonymisation est vérifiée, si les cinq banques gardent la maîtrise des résultats, si le délégué à la protection des données est consulté et si les sociétaires sont informés.

**Les quatre risques** (0,5 pt) :
- **Perte** : les archives de 1978 à 1999 ne peuvent plus être lues depuis la panne du dernier lecteur, en 2026 ; si les cartouches se dégradent, plus de vingt ans d'historique disparaissent.
- **Fuite** : plus de 2 000 tableurs de données de clients, tirés d'extractions et conservés sur les postes et les espaces partagés, reproduisent exactement la situation de la banque voisine (un fichier d'extraction oublié, 60 000 clients exposés) ; les données d'une banque sont des données personnelles et financières, et la confiance des sociétaires en dépend.
- **Obsolescence** : un format que plus aucun logiciel ne lit ; des tableurs qui vieillissent sans mise à jour ; un outil d'instruction de 2012 maintenu par deux personnes.
- **Dépendance** : les données des comptes, des paiements et des crédits sont détenues par NOVELLAN, sans accès direct, avec une extraction lente et facturée ; la proposition d'observatoire, dont NOVELLAN conserverait les résultats, accentuerait cette dépendance, à rebours de l'objectif 3 (« reprendre la maîtrise » du SI face au groupement).

**Trois mesures pour protéger le patrimoine** (1 pt) parmi :
1. **Inventorier, classer et confier** : établir un inventaire (catalogue) des données, à partir du registre des traitements : sources, contenu, sensibilité, criticité, durée de conservation, propriétaire dans chaque direction métier ; organiser la gouvernance des données selon le DAMA-DMBOK (propriétaires, intendants, éventuellement un responsable des données) (annexe 2.5 ; F07 § 8.1 et 8.2 ; F15 § 2).
2. **Reprendre l'accès à ses données détenues par NOVELLAN** : obtenir, au conseil du groupement dont la banque est membre fondateur, un accès direct ou une copie régulière et automatique de ses données dans un format ouvert et documenté, alimentant l'entrepôt de la banque (question 2.2), et des conditions de restitution complète si elle quittait le groupement (F07 § 8.5) ; l'extraction cesse d'être lente et payante à chaque demande.
3. **Sauver puis trier les archives** : faire relire les cartouches tant qu'elles sont lisibles (par un spécialiste de la reprise de données), convertir leur contenu dans un format ouvert et pérenne, puis décider pour chaque catégorie de données ce qui doit être conservé et ce qui doit être détruit, une donnée personnelle n'étant conservée que le temps nécessaire (RGPD, annexe 2.5 ; cycle de vie : F07 § 8.4).
4. **Réduire les copies et contrôler les accès** : supprimer les tableurs d'extraction qui ne servent plus, remplacer les extractions par un accès contrôlé à l'entrepôt, limiter les droits aux personnes qui en ont besoin et tracer les accès, sensibiliser les salariés à partir de l'exemple de la banque voisine.
5. **Conditionner l'observatoire** : anonymisation vérifiée, maîtrise des résultats par les cinq banques, consultation du délégué à la protection des données, information des sociétaires.

**Réponses tolérées**
- Observatoire accepté avec conditions, ou refusé, si la décision est argumentée par la valeur, les risques et les valeurs coopératives.
- Responsable des données de la banque (Chief Data Officer) proposé pour porter l'inventaire et la gouvernance, si le rôle est défini.
- Valeur d'usage illustrée par d'autres usages tirés des annexes (pilotage, crédit, conseil).
- Mesure de sécurité organisationnelle (sauvegardes des données propres de la banque, classification des documents), si elle est appliquée aux faits.

**Erreurs fréquentes**
- *Données chiffrées comme un actif au bilan* ou *valeur financière estimée* — aucun traitement comptable ni aucune valorisation financière ne sont demandés.
- *Monétisation présentée sans regard critique* — 1 M€ par an présenté comme une recette importante, sans les risques ni la dépendance.
- *Pseudonymisation présentée comme une anonymisation* — des données pseudonymisées restent des données personnelles (annexe 2.5).
- *Risques énumérés sans les faits de l'annexe* (`JUR-T01`) — la perte, la fuite, l'obsolescence et la dépendance ont chacune un fait précis.
- *Analyse juridique du partage des données ou de l'anonymisation* — exclue par l'énoncé.
- *Mesures purement techniques* sans inventaire ni responsables — la protection du patrimoine passe d'abord par sa gouvernance.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Donnée comme actif, valeur d'usage, valeur d'échange, monétisation critique | définitions | F07 § 8.6 | notion de cours |
| Autorité de contrôle française, « L'anonymisation de données personnelles », 19/05/2020 | anonymisation irréversible ; données pseudonymisées = données personnelles | `cnil_anonymisation_2020` ; F07 § 8.6 ; annexe 2.5 | publié |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | conservation limitée, sécurité, registre, délégué à la protection des données, en principe | `rgpd` ; F15 § 2 ; annexe 2.5 | en vigueur |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance des données, rôles | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.5 | en vigueur |
| Cycle de vie, dépendance et réversibilité | notions | F07 § 8.4 et 8.5 | notion de cours |

---

### 2.4 – Le pilotage de la performance du canal numérique (2,5 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance : `3.1.a` « Mettre en œuvre des dispositifs de pilotage de la performance SI, en intégrant une analyse fine des coûts, des indicateurs et des leviers d'optimisation via des tableaux de bord », appliqué au canal numérique d'une banque dont les deux tiers des dépenses du SI sont facturés par un groupement. Limites : aucune analyse d'écarts, aucun coût complet d'un produit bancaire (UE 3), aucune refacturation interne, aucun calcul actualisé, aucune règle comptable ; les niveaux de service et la relation contractuelle avec NOVELLAN ne sont pas en cause (dossier 1) ; la disponibilité se lit sans analyse d'incident (dossier 3).

**Annexes mobilisées** : annexe 2.4 (dépenses de 38 M€ par nature, dont 24 M€ facturés par NOVELLAN ; indicateurs de 2026 et 2027 ; ratio de 20 % contre un repère fictif de 15 % ; clé fixée par le groupement, facture de la banque en ligne indépendante de l'usage ; un dixième en projets ; tableau de bord limité aux factures ; abandons à l'étape des pièces ; gains non mesurés ; positions) ; annexe 1.1 (produit net bancaire de 190 M€, 65 % des clients particuliers actifs sur l'application, 80 % des opérations en ligne, fréquentation des agences en baisse de 30 %, centre de relation client de 60 conseillers, objectifs du plan) ; annexe 2.2 (offre d'une banque en ligne, 20 % des motifs de départ renseignés).

**Barème indicatif (2,5 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Trois constats sur les coûts et les indicateurs (ratio à interpréter avec prudence et structure peu pilotable ; un canal de consultation plus que de souscription ; une qualité de service qui se dégrade et reporte des coûts sur le centre de relation client ; un tableau de bord limité aux factures) | 0,5 |
| 2 | Trois leviers d'optimisation appliqués (réduire les abandons à l'étape des pièces ; réduire les appels liés à l'application ; rendre la facture de NOVELLAN lisible par service et par usage ; rationaliser les outils loués ; mesurer les gains), coupe uniforme écartée | 0,5 |
| 3 | Tableau de bord défini et trois indicateurs complets (formule, source, fréquence, cible, axe), un par dimension : coût, performance, qualité de service ; 0,5 pt par indicateur complet et relié à un fait de l'annexe | 1,5 |

**Réponse attendue**

**Trois constats** (0,5 pt) parmi :
1. **Un ratio à interpréter, une structure peu pilotable** : les dépenses du SI représentent 20 % du produit net bancaire, contre un repère fictif de 15 % (F09 § 2 et 7). Un ratio se lit avec prudence : il dépend du périmètre compté, de la taille et du modèle (un réseau de 58 agences et un canal numérique à la fois) ; un niveau élevé n'est pas mauvais en soi s'il produit des résultats. Plus préoccupante est la **structure** : près des deux tiers des dépenses (24 M€ sur 38) sont facturés par NOVELLAN selon une clé fixée par le groupement, la facture de la banque en ligne ne dépend pas de son usage, et un dixième seulement des dépenses va aux projets : la banque pilote mal l'essentiel de ses coûts et finance surtout le fonctionnement de l'existant.
2. **Un canal de consultation plus que de souscription** : 80 % des opérations courantes sont faites en ligne, mais 12 % seulement des souscriptions de produits simples ; 65 % des parcours de souscription sont abandonnés (60 % en 2026), la moitié à l'étape des pièces justificatives. L'objectif de « parcours numériques complets » n'est pas atteint, et un client qui abandonne appelle ou part (20 % des motifs de départ renseignés citent l'offre d'une banque en ligne, annexe 2.2).
3. **Une qualité de service qui se dégrade et reporte des coûts ailleurs** : les appels au centre de relation client à propos de l'application passent de 6 000 à 8 000 par mois (un tiers de plus), la note de l'application de 3,9 à 3,5, la disponibilité de 99,7 % à 99,5 % : le canal numérique crée des coûts cachés au centre de relation client et dans les agences.
4. **Un pilotage par les factures** : le tableau de bord actuel suit les factures de NOVELLAN ligne par ligne, sans indicateur d'usage, de qualité ni de résultat ; les indicateurs sont dispersés et les gains (temps de conseiller libéré, baisse de la fréquentation) ne sont pas mesurés. D'où l'aveu de Mme ORSEMBAUT : on ne sait dire ni ce que coûte un parcours, ni ce qu'il rapporte.

**Trois leviers d'optimisation** (0,5 pt) parmi, en écartant la coupe uniforme de cinq points que suggère M. CORLÉVAN, qui contredirait l'objectif de parcours numériques complets :
1. **Réduire les abandons de parcours** : simplifier l'étape des pièces justificatives (dépôt depuis le téléphone, réutilisation des pièces déjà détenues dans la gestion électronique des documents, reprise du parcours par un conseiller) ; comme la facture de la banque en ligne ne dépend pas de l'usage, chaque souscription menée en ligne fait baisser son coût unitaire.
2. **Réduire les appels liés à l'application** : analyser leurs motifs dans l'outil du centre de relation client, corriger les irritants les plus fréquents, ajouter une aide dans l'application et porter auprès de NOVELLAN des demandes d'évolution priorisées par ces données ; le temps des 60 conseillers du centre est libéré pour le conseil.
3. **Rendre la facture de NOVELLAN lisible et pilotable** : obtenir du groupement une décomposition de la facture par service, avec des indicateurs d'usage, pour rapprocher chaque coût de ce qu'il produit et défendre au conseil de NOVELLAN les projets qui servent le plan.
4. **Rationaliser les dépenses propres à la banque** : outils loués en ligne (3 M€) en double, tableurs, maintenance de l'outil de 2012, pour réorienter une part du fonctionnement vers les projets.
5. **Mesurer les gains du canal** : temps de conseiller libéré, souscriptions en ligne, pour que le ratio se lise au regard de ce qu'il rapporte.

**Le tableau de bord** (1,5 pt) : un **tableau de bord** réunit un petit nombre d'indicateurs reliés aux objectifs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe, pour décider et non pour décrire ; celui du canal numérique, inspiré du tableau de bord équilibré adapté au SI, met en regard les coûts, la performance et la qualité de service (F09 § 4 ; F08 § 3). Trois indicateurs (0,5 pt chacun) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| **Coût de la banque en ligne par client actif en ligne** (coût) | facture annuelle de NOVELLAN pour la banque en ligne et l'application / nombre moyen de clients particuliers actifs sur l'application chaque mois (définition unique du client actif, question 2.2) | factures de NOVELLAN (direction financière) ; statistiques de l'application | trimestrielle, en cumul annuel | en baisse chaque année : baisse d'au moins 10 % d'ici fin 2030 par rapport à la mesure de 2028, à facture constante, par la hausse de l'usage | financier |
| **Taux d'abandon des parcours de souscription en ligne** (performance) | parcours de souscription commencés et non terminés / parcours commencés × 100, détaillé par étape du parcours | statistiques des parcours de l'application (NOVELLAN) | mensuelle | au plus 45 % fin 2029 (65 % en 2027), en commençant par l'étape des pièces justificatives | processus |
| **Appels liés à l'application pour 1 000 clients actifs en ligne** (qualité de service) | appels reçus par le centre de relation client classés « application » / nombre de clients particuliers actifs sur l'application × 1 000 | outil de suivi des demandes du centre de relation client (catégorie « application » à fiabiliser) ; statistiques de l'application | mensuelle | baisse d'un quart d'ici fin 2029 par rapport à 2027 (8 000 appels par mois), soit un retour au niveau de 2026 (6 000) à usage constant | client |

Ces trois indicateurs se lisent ensemble : un coût par client en baisse n'est un progrès que si les abandons et les appels baissent aussi. Le tableau de bord est présenté chaque trimestre au comité de direction, avec un responsable par indicateur (direction financière, direction du marché des particuliers, responsable du centre de relation client), un seuil d'alerte et l'action prévue en cas d'écart à la cible ; il complète le suivi des factures sans le remplacer.

**Réponses tolérées**
- Part des souscriptions de produits simples faites entièrement en ligne (12 % en 2027) comme indicateur de performance, avec une cible justifiée.
- Note de l'application (au moins 4 sur 5) ou disponibilité de la banque en ligne (au moins 99,7 %) comme indicateur de qualité de service, s'il porte ses cinq champs.
- Ratio des dépenses du SI rapportées au produit net bancaire comme indicateur de coût, s'il est accompagné d'un indicateur rapporté à l'usage ou au résultat.
- Axe « client » pour le taux d'abandon, ou axe « processus » pour les appels, s'il est justifié.
- Indicateur ESG intégré en complément (par exemple, part des clients accompagnés dans l'usage de l'application), s'il est relié au plan.

**Erreurs fréquentes**
- *Indicateurs génériques, sans cible ni source* (`ET-18`, `JUR-A02`) — « satisfaction » ou « performance du site » sans formule.
- *Pilotage réduit au ratio et à une coupe uniforme* (`JUR-T03`) — le ratio se lit avec prudence et se rapproche de ce que le canal produit.
- *Repère sectoriel lu comme une norme* — il est fictif et dépend du périmètre (F09 § 7).
- *Tableau de bord limité aux coûts ou aux indicateurs techniques* (`ET-18`) — il doit équilibrer coûts, performance et qualité de service.
- *Analyse d'écarts, coût complet d'un produit bancaire ou calcul actualisé* — exclus par l'énoncé.
- *Niveaux de service contractuels de NOVELLAN discutés* — objet du dossier 1, hors de la question.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Contrôle de gestion appliqué aux SI : structure des dépenses, fonctionnement et projets, ratio de cadrage, benchmark fictif | méthode | F09 § 2 et 7 | notion de cours |
| Tableau de bord SI, tableau de bord équilibré, indicateur à cinq champs | définitions et méthode | F09 § 4 ; F08 § 3 | notion de cours |
