# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 114 — Dossier 3 (13 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 0 et § 1.1, audit du SI et critères de performance et de conformité ; § 3.1 et § 3.2, séparation des tâches, habilitations et piste d'audit ; § 4, impact des risques SI sur les états financiers), F11 blockchain et cryptoactifs (§ 1, registre distribué, consensus et typologie ; § 2.2, grille d'opportunité ; § 2.3, limites ; § 3.1 et § 3.2, ce que MiCA régit et ne régit pas ; § 3.4, ISO 22739), F12 sécurité et résilience (§ 1, CID et traçabilité, politique de sécurité, acteurs ; § 2, ISO/IEC 27001:2022 et EBIOS Risk Manager ; § 4, analyse d'impact sur l'activité, PCA, PRA, durée d'interruption et perte de données admissibles), F14 numérique responsable (§ 2, RGESN ; § 3, Green IT, sobriété et actions par domaine ; § 4, EcoIndex et durée de vie ; § 5, mutualisation et cloud), F15 RGPD opérationnel (§ 2, registre des traitements ; § 4, protection des données dès la conception ; § 5, prestataires qui traitent des données pour le compte de l'office), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 58 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1,5 point, environ 7 minutes), une copie peut traiter chaque item en quelques lignes.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 Les critères d'audit de la régularisation des charges | `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2,5 |
| 3.2 Le carnet numérique partagé et les jetons de PREUVALIS | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ; `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1,5 |
| 3.3 L'analyse d'impact d'une panne du progiciel en début de mois | `4.1.c` Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers | 3 |
| 3.4 Une politique de sécurité qui couvre les chaufferies et les ascenseurs | `4.2.a` Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques | 3 |
| 3.5 Les bonnes pratiques Green IT | `4.3.d` Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements | 3 |
| **Dossier 3 – Auditer, sécuriser et rendre durable le système d'information** |  | **13** |

Répartition indicative : connaissances (critère d'audit, registre distribué et consensus, MiCA et ISO 22739, analyse d'impact sur l'activité et durée maximale d'interruption admissible, politique de sécurité et résilience organisationnelle, Green IT) environ 2,5 points (les items 3.1-1, 3.3-1, 3.4-1 et 3.5-1, et la moitié de l'item 3.2-2) ; analyse des annexes et recommandations environ 10,5 points, soit environ 81 %. Durée conseillée : 13 points × 4,5 minutes = 58,5 minutes, arrondies à 58 minutes.

---

### 3.1 – Les critères d'audit de la régularisation des charges (2,5 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. » (critère d'audit, appréciation fondée sur un constat, recommandation ; conformité au RGPD : registre, délégué à la protection des données, prestataires ; piste d'audit en principe). Limites : ni démarche complète de la mission, ni facteurs de succès de l'audit, ni note de synthèse ; aucune règle de récupération des charges ; aucun audit légal ; aucune norme d'audit.

**Annexes mobilisées** : annexe 3.1 (processus, constats de l'auditrice interne, avis de la déléguée à la protection des données), annexe 3.6 (RGPD) et annexe 1.1 (progiciel de gestion locative en mode SaaS, PGI, deuxième et troisième objectifs de « Talmarène Habitat 2032 »).

**Barème indicatif (2,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critère d'audit défini (référence fixée avant les travaux, au regard de laquelle l'auditeur apprécie une situation : objectif, règle interne, norme, texte) ; l'appréciation naît de l'écart entre le constat et le critère, la recommandation traite la cause de l'écart | 0,5 |
| 2 | Fiabilité : appréciation (insuffisante) justifiée par un constat (3 % des relevés, environ 240 logements, rattachés à la main sans trace ou estimés ; total réparti jamais rapproché des factures du PGI ; un tiers des réclamations suivies d'un nouveau décompte) et recommandation (contrôle et rejet des relevés à l'import, identifiant commun du logement avec l'exploitant, rapprochement obligatoire des totaux avant envoi) | 0,5 |
| 3 | Efficacité : appréciation justifiée (décomptes de 2026 envoyés en septembre au lieu de juin, trois mois de retard ; réclamations passées d'environ 500 à environ 900 ; deux gestionnaires mobilisés tout l'été) et recommandation (calendrier à jalons suivi par le responsable du service, réception des relevés dans un format convenu, analyse des réclamations par cause) | 0,5 |
| 4 | Sécurité : appréciation justifiée (clés modifiables par six personnes, dont un développeur, sans validation ni trace : intégrité et traçabilité non assurées ; relevés nominatifs sur un espace ouvert à tous les salariés et envoyés par courriel : confidentialité non assurée) et recommandation (droits réduits au strict nécessaire, double validation et journal des modifications des clés, espace réservé au service, échange sécurisé avec l'exploitant) | 0,5 |
| 5 | Conformité au RGPD : appréciation justifiée (registre muet sur les relevés et sur leur échange avec l'exploitant ; aucune durée de conservation, fichiers gardés depuis 2016 ; aucun document écrit avec l'exploitant qui reçoit la liste des locataires) et recommandation (registre complété, durée de conservation fixée et anciens fichiers purgés, contrat écrit avec l'exploitant sur l'usage, la protection et la suppression des données, données transmises limitées au nécessaire, déléguée associée) | 0,5 |

Les items 2 à 5 rémunèrent chacun un critère appliqué : appréciation, constat de l'annexe et recommandation. Un critère sans constat ou sans recommandation vaut au plus la moitié de l'item.

**Réponse attendue**

Un **critère d'audit** est la référence, fixée avant les travaux, au regard de laquelle l'auditeur apprécie une situation : un objectif (le calendrier interne de juin), une règle interne, une norme ou un texte (le RGPD). L'auditeur rapproche ses **constats**, fondés sur des faits vérifiables, de ce critère : l'**écart** fonde son appréciation, et sa **recommandation** traite la cause de l'écart, et non le seul symptôme (F10 § 0 et § 1.1) (item 1).

| Critère | Ce que le critère exige du processus | Appréciation et constat tiré de l'annexe 3.1 | Recommandation |
|---|---|---|---|
| **Fiabilité** (item 2) | des décomptes exacts, complets et vérifiables | **insuffisante** : environ **3 % des relevés**, soit environ 240 logements, ne se rapprochent d'aucun logement du progiciel ; ils sont rattachés à la main sans trace ou remplacés par une **estimation** ; le **total réparti** n'est jamais rapproché du total des factures du PGI, si bien qu'un oubli ou un doublon de facture passerait inaperçu ; environ un tiers des 900 réclamations, soit environ 300, ont donné lieu à un **nouveau décompte** : les erreurs sortent jusqu'aux locataires | **contrôle à l'import** : tout relevé qui ne se rattache à aucun logement est rejeté et traité, avec trace, avant le calcul ; **identifiant commun** du logement et du compteur dans le fichier de l'exploitant, mis à jour après chaque remplacement de compteur ou renumérotation ; **rapprochement obligatoire**, résidence par résidence, du total réparti et du total des factures du PGI, signé par le responsable du service avant tout envoi |
| **Efficacité** (item 3) | des décomptes envoyés à la date prévue, qui atteignent leur objectif sans réclamations évitables | **insuffisante** : les décomptes de la régularisation de 2026 sont partis en **septembre 2027 au lieu de juin**, avec trois mois de retard ; les **réclamations** sont passées d'environ 500 à environ 900, soit presque deux fois plus ; deux gestionnaires ont passé l'été à corriger des rapprochements : le processus consomme beaucoup de travail pour un résultat contesté, ce qui contredit le deuxième objectif (service rendu) et le troisième (coûts de gestion) | **calendrier à jalons** (réception des relevés, contrôles, validation, envoi en juin), suivi par le responsable du service et présenté au comité de direction ; **réception des relevés dans un format convenu** avec l'exploitant et intégré sans ressaisie ; **analyse des réclamations par cause** (relevé, clé, estimation) pour corriger la source des erreurs avant la campagne suivante |
| **Sécurité** (item 4) | l'intégrité, la confidentialité et la traçabilité des données et des paramètres de calcul | **insuffisante** : **six personnes**, dont un **développeur de la DSI**, peuvent modifier les **clés de répartition** sans validation par une autre personne et **sans trace** : une clé a été modifiée en 2027 pendant le calcul sans que l'on sache par qui (intégrité et traçabilité, séparation des tâches) ; les **fichiers des relevés**, nominatifs, sont rangés depuis 2016 sur un **espace ouvert à tous les salariés** du siège et des agences et circulent par **courriel** (confidentialité) | **moindre privilège** : modification des clés réservée à deux personnes du service, retrait des droits du développeur sur les données de production ; **double validation** de toute modification de clé et **journal des modifications** (piste d'audit : qui, quand, quoi) (F10 § 3.1 et § 3.2) ; **espace réservé** au service des charges ; **échange sécurisé** des fichiers avec l'exploitant plutôt que le courriel |
| **Conformité au RGPD** (item 5) | des traitements inscrits au registre, limités à leur finalité et au nécessaire, conservés pour une durée définie et confiés à des prestataires encadrés par un contrat écrit (annexe 3.6) | **non conforme** : le **registre** ne décrit ni les relevés des compteurs ni leur **échange avec l'exploitant** ; **aucune durée de conservation** n'est fixée et les relevés sont gardés depuis 2016 ; l'exploitant reçoit chaque année la **liste des locataires** (nom, adresse, logement, téléphone) **sans aucun document écrit** sur l'usage, la protection et la suppression de ces données ; leur exposition à tous les salariés aggrave le défaut de sécurité | **compléter le registre** (finalité, données, personnes concernées, destinataires dont l'exploitant, durée de conservation, mesures de sécurité) avec la déléguée à la protection des données ; **fixer une durée de conservation** des relevés et **purger** les fichiers anciens ; **contrat écrit** avec l'exploitant, qui traite ces données pour le compte de l'office : usage limité aux relevés, sécurité, suppression en fin de campagne ; **limiter** les données transmises à ce qui est nécessaire pour organiser les relevés (F15 § 2 et § 5) |

Les critères se renforcent : les droits trop larges sur les clés sont à la fois un défaut de sécurité et une cause possible d'erreurs ; la fiabilité conditionne l'efficacité, puisque chaque erreur produit une réclamation et un nouveau décompte. Les recommandations sur la fiabilité et sur les droits relatifs aux clés sont prioritaires : elles doivent être en place avant la campagne de juin 2028.

**Réponses tolérées**
- Efficience mentionnée en plus des quatre critères (travail consommé au regard du résultat), sans être exigée.
- Autres constats correctement rattachés : consommation estimée à défaut de rattachement (fiabilité) ; courriel non protégé (sécurité ou RGPD) ; téléphone des locataires transmis à l'exploitant sans nécessité démontrée (RGPD, minimisation).
- Recommandations présentées en plan d'action avec un responsable et une échéance, ou rattachées à un référentiel (mesures relatives aux accès et aux fournisseurs d'ISO/IEC 27001:2022), si chacune répond à un constat.
- Appréciation graduée (« partiellement satisfaisant ») si elle est justifiée.

**Erreurs fréquentes**
- *Critères récités sans application* au processus des charges, ou appréciation sans constat de l'annexe (`JUR-T01`, `ET-39`).
- *Démarche complète de la mission* ou facteurs de succès de l'audit à la place de l'évaluation demandée (`JUR-T07`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Analyse des règles de récupération des charges* ou du droit des locataires — hors sujet.
- *Dérive vers le droit des données personnelles* (base légale, droits des personnes, pouvoirs de l'autorité de contrôle) ; *déléguée à la protection des données présentée comme responsable du traitement* (`ET-29`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, critères de performance et de conformité | critère, constat, appréciation, recommandation ; fiabilité, efficacité, sécurité, conformité | F10 § 0 et § 1.1 | notion de cours |
| Séparation des tâches et piste d'audit | moindre privilège, double validation, journal des modifications | F10 § 3.1 et § 3.2 | notion de cours |
| RGPD | registre des traitements, durée de conservation, minimisation, prestataire encadré par un contrat écrit | `rgpd` ; F15 § 2 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.2 – Le carnet numérique partagé et les jetons de PREUVALIS (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations » ; `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO ». Limites : aucun développement ; aucun jeton à classer dans une catégorie juridique ; aucune analyse juridique ; ni typologie des applications, ni chiffrage.

**Annexes mobilisées** : annexe 3.2 (proposition de PREUVALIS, situation actuelle, réactions), annexe 3.6 (MiCA, ISO 22739:2024, RGPD) et annexe 1.1 (logiciel de gestion des interventions, premier, deuxième et quatrième objectifs de « Talmarène Habitat 2032 »).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Opportunités et risques appréciés à partir de l'annexe, pour le carnet (preuve horodatée partagée entre acteurs multiples, environ 400 contestations par an ; mais la chaîne garantit l'inscription et non la réalité de l'intervention, gouvernance du consortium, dépendance envers une jeune pousse, inaltérabilité face aux durées de conservation, besoin réel au regard d'une base de données partagée) et pour les jetons (incitation aux économies de charges ; mais locataires modestes exposés à des cryptoactifs, plateforme au statut inconnu, suivi des consommations), y compris l'énergie (validation entre participants identifiés, sobre ; cryptoactifs d'échange non précisés) | 0,5 |
| 2 | MiCA en principe (offre au public, prestataires agréés ; conversion des jetons en cryptoactifs : plateforme à vérifier, office qui ne doit pas devenir offreur de cryptoactifs ; le règlement ne garantit aucune valeur) et ISO 22739 (vocabulaire commun pour spécifier le projet entre bailleurs, non norme d'exigences : aucune « conformité » à revendiquer) | 0,5 |
| 3 | Recommandation motivée (par exemple : essai limité du carnet avec les autres bailleurs, sous conditions de gouvernance, de validation des interventions et d'absence de données personnelles en clair, comparé à une base partagée ; refus de la conversion des jetons en cryptoactifs) | 0,5 |

**Réponse attendue**

*Opportunités et risques* (item 1)

Un **registre distribué** est un registre répliqué entre plusieurs nœuds, mis à jour selon une règle de consensus ; dans une chaîne de blocs, chaque inscription est horodatée et chaînée aux précédentes, ce qui la rend pratiquement inaltérable. Il se justifie quand **plusieurs acteurs qui ne se font pas spontanément confiance** écrivent dans un même registre sans tiers de confiance accepté ; sinon, une **base de données partagée**, administrée par un acteur de confiance, suffit (F11 § 1 et § 2.2).

| | Opportunités | Risques et limites |
|---|---|---|
| **Carnet numérique partagé** | preuve **horodatée et partagée** des interventions entre l'office, les entreprises et les locataires, susceptible de réduire une partie des **400 contestations** annuelles ; historique du logement qui suit le patrimoine d'un bailleur à l'autre ; transparence pour les locataires (deuxième objectif) ; registre de **consortium** dont les participants sont identifiés : validation sans calcul intensif, **consommation d'énergie faible**, compatible avec le quatrième objectif | la chaîne garantit l'**intégrité de l'inscription, pas la réalité de l'intervention** : si l'entreprise inscrit elle-même qu'elle est venue, la contestation demeure (question de M. CALMONTEIL ; « la preuve est inviolable » est excessif) ; **gouvernance** du consortium à construire (qui admet les participants, qui paie, comment en sortir) ; **dépendance** envers une jeune pousse créée en 2025 ; **double saisie** avec le logiciel des interventions ; l'inaltérabilité se heurte aux **durées de conservation** des données des ménages (question de la déléguée) ; **besoin réel incertain** : les autres bailleurs n'échangent aujourd'hui aucune donnée avec l'office, et un portail des entreprises adossé au logiciel des interventions, ou une base partagée entre bailleurs, pourrait suffire |
| **Jetons de récompense** | incitation aux économies d'eau et de chauffage, donc à la baisse des charges des locataires (premier objectif) ; avantages chez les commerçants du quartier | locataires aux **revenus modestes** poussés vers des **cryptoactifs** volatils, sur une plateforme dont le **statut n'est pas précisé** (position de Mme ORDANCHE) : risque de pertes et risque d'image pour un office public ; mesure des consommations de chaque ménage, qui touche à sa **vie privée** ; récompense injuste quand la baisse vient d'une rénovation et non des gestes du ménage ; **énergie** des cryptoactifs de la plateforme inconnue : une validation par preuve de travail serait très consommatrice |

*MiCA et ISO 22739, en principe* (item 2)

- Le **règlement MiCA**, applicable depuis le 30 décembre 2024, encadre l'offre au public de cryptoactifs, l'émission de jetons stables et les **prestataires de services sur cryptoactifs**, qui doivent être **agréés** ; depuis le 2 juillet 2026, seuls les prestataires agréés selon ce règlement peuvent exercer en France (annexe 3.6 ; F11 § 3.1). Appliqué au cas, sans classer les jetons :
  - tant que les jetons ne servent qu'à obtenir des réductions chez des commerçants, le projet reste un programme de récompense ;
  - leur **conversion en cryptoactifs** sur une plateforme fait entrer le projet dans le champ des services sur cryptoactifs : il faudrait au minimum vérifier que la plateforme est un **prestataire agréé**, et l'office ne doit pas se retrouver à offrir lui-même des cryptoactifs au public ;
  - le règlement protège contre les prestataires non autorisés, pas contre la **volatilité** : il ne garantit aucune valeur aux locataires.
- La **norme ISO 22739:2024** fixe le **vocabulaire** commun des chaînes de blocs et des registres distribués (nœud, consensus, jeton) ; elle aide les quatre bailleurs à décrire le même projet et à rédiger leurs exigences ; ce n'est **pas une norme d'exigences** : PREUVALIS ne peut s'en prévaloir comme d'une garantie (F11 § 3.4).

*Recommandation* (item 3)

Je recommande de **ne pas adopter la proposition en l'état** :
- **carnet** : un **essai limité** avec les bailleurs intéressés, par exemple sur les interventions d'une agence ou sur les diagnostics des logements rénovés, à quatre conditions : une **charte de gouvernance** du consortium (admission, coûts, sortie, réversibilité des données) ; une **validation de l'intervention** par le locataire ou le gardien avant inscription, pour répondre au risque des données inexactes ; **aucune donnée personnelle en clair** dans le registre (identifiant du logement et empreinte des documents seulement), avec l'avis de la déléguée ; une **comparaison** avec une base partagée, la décision de généraliser n'étant prise qu'au vu des contestations évitées ;
- **jetons** : **refus de la conversion en cryptoactifs**, incompatible avec la protection de locataires modestes ; si une incitation est conservée, des avantages locaux non convertibles, ou mieux une information sur les consommations et des conseils d'économie.

**Réponses tolérées**
- Refus complet du carnet, si le candidat justifie qu'aucun besoin de confiance entre acteurs multiples n'existe aujourd'hui et qu'une base partagée ou un portail des entreprises suffit.
- Distinction des registres publics, privés et de consortium, ou mention de la preuve d'enjeu comme alternative sobre à la preuve de travail, sans être exigée.
- Mention du contrat intelligent (déclenchement automatique de la récompense) en principe, sans développement.

**Erreurs fréquentes**
- *Chaîne de blocs confondue avec une base de données distribuée*, ou présentée comme garantissant la vérité des données saisies (`ET-08`).
- *Opportunités sans risques* ou l'inverse ; énergie oubliée (`ET-19`).
- *Attribuer au règlement sur les cryptoactifs des questions qu'il ne traite pas* ou le présenter comme une garantie de valeur (`ET-35`).
- *ISO 22739 présentée comme une norme d'exigences* ou comme une garantie de qualité : c'est un vocabulaire.
- *Classement des jetons dans une catégorie juridique*, *analyse juridique* ou *fonctionnement technique développé* — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registre distribué, chaîne de blocs | registre répliqué, consensus, horodatage, consortium, alternative d'une base partagée, limites (données saisies, gouvernance, énergie, RGPD) | F11 § 1, § 2.2 et § 2.3 | notion de cours |
| MiCA | offre au public, jetons stables, prestataires agréés, fin de la période transitoire des anciens prestataires français | `mica` ; F11 § 3.1 et § 3.2 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, non norme d'exigences | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | durée de conservation, données des ménages | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.3 – L'analyse d'impact d'une panne du progiciel en début de mois (3 points)

**Référence au programme**
- §4.1 – Identifier et analyser les risques liés aux systèmes d'information : `4.1.c` « Méthodes d'analyse d'impact sur les processus, la continuité de service et les états financiers » (analyse d'impact sur l'activité, processus critiques, périodes critiques ; EBIOS Risk Manager cité comme démarche). Limites : aucune écriture, aucune règle comptable, aucune quantification des effets sur les comptes au-delà d'additions simples ; aucun plan de continuité complet ; ni gouvernance de la relation avec l'éditeur.

**Annexes mobilisées** : annexe 3.3 (calendrier, chiffres d'un mois ordinaire, scénario, remarque de la directrice administrative et financière) et annexe 1.1 (progiciel de gestion locative en mode SaaS édité par BAILORNE, extranet et application, PGI, 58 M€ de loyers quittancés, deuxième et troisième objectifs de « Talmarène Habitat 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Analyse d'impact sur l'activité définie (identifier les processus critiques, évaluer les conséquences de leur interruption selon sa durée et sa date, en déduire une durée maximale d'interruption et une perte de données admissibles, base des plans de continuité et de reprise) | 0,5 |
| 2 | Impact sur les processus, en distinguant un jour (avis d'échéance et paiements par carte décalés d'un jour, fichier des prélèvements encore remis le 3) et six jours (fichier non remis le 3 : environ 2,6 M€ de prélèvements non présentés le 5 ; paiements non rapprochés ; relances du 15 faussées ; contrats non édités) ; durée maximale d'interruption admissible en début de mois déduite du 3 à midi (moins de deux jours), plus longue en milieu de mois | 0,5 |
| 3 | Continuité du service rendu aux locataires : avis et paiement en ligne inaccessibles, environ 1 500 appels par jour contre 500, agences et gardiens sans accès aux comptes, réclamations non enregistrées, une vingtaine de nouveaux locataires sans contrat ; un jour reste supportable, six jours dégradent fortement le service | 0,5 |
| 4 | États financiers : postes exposés identifiés (loyers et charges quittancés du mois ; créances sur les locataires faussées ; trésorerie : environ 3,6 M€ d'encaissements retardés face à 1,5 M€ d'échéances d'emprunts le 10 ; montants non transmis au PGI ; en janvier, créances au 31 décembre à arrêter sur des données incomplètes), sans écriture ni quantification | 0,5 |
| 5 | Trois mesures organisationnelles ou contractuelles justifiées par l'analyse (par exemple : fichier des prélèvements produit plus tôt et copie quotidienne des données essentielles conservée par l'office ; engagements de BAILORNE sur la durée de rétablissement, la perte de données et la restitution d'une copie ; procédure de mode dégradé et de communication de crise) ; deux mesures justifiées valent 0,5 | 1 |

**Réponse attendue**

*L'analyse d'impact sur l'activité* (item 1)

L'**analyse d'impact sur l'activité** identifie les processus critiques, évalue les conséquences de leur interruption (sur les opérations, le service rendu, la situation financière, l'image) selon la **durée** de l'interruption et le **moment** où elle survient, et en déduit pour chacun une **durée maximale d'interruption admissible** et une **perte de données maximale admissible**. Elle fonde les plans de continuité (maintenir l'activité, au besoin en mode dégradé) et de reprise (rétablir le système) (F12 § 4). Une méthode d'appréciation des risques comme EBIOS Risk Manager (annexe 3.6) dit **ce qui peut arriver** ; l'analyse d'impact dit **ce que coûte l'interruption** et combien de temps l'office peut la supporter.

*Les processus, une journée et six jours* (item 2)

| Processus (annexe 3.3) | Indisponibilité d'une journée (le 1er) | Indisponibilité de six jours (du 1er au 6) |
|---|---|---|
| Avis d'échéance | mis en ligne et transmis à l'imprimeur le 2 : un jour de retard | indisponibles en ligne, avis papier envoyés après le 7 |
| Prélèvements (55 %, environ 5 800 ménages, environ 2,6 M€) | fichier produit le 2 et remis le 3 avant midi : **aucun effet** | fichier **non remis le 3** : prélèvements **non présentés le 5** ; nouvelle date à fixer après le 7 et à annoncer aux ménages, avec un risque de rejet ou de double prélèvement si la reprise est mal préparée |
| Paiements par carte (20 %, environ 1,0 M€) | décalés d'un jour | impossibles six jours, extranet et application étant indisponibles |
| Chèques, espèces et virements | reçus, rapprochés le lendemain | reçus sans pouvoir être rattachés aux comptes : reçus manuels, ressaisie au retour, risque d'erreurs |
| Rapprochement nocturne et envoi au PGI | une nuit à rattraper | six nuits à rattraper |
| Relances du 15 (environ 1 200 ménages) | aucun effet | comptes faux au moment des relances : des ménages qui ont payé, ou dont le prélèvement n'a pas été présenté, seraient relancés à tort, sauf suspension |
| Nouveaux contrats (une vingtaine du 1er au 6) | quelques signatures reportées | une vingtaine de contrats non édités : entrées dans les lieux retardées |

**Durée maximale d'interruption admissible en début de mois** : le seuil est fixé par la remise du fichier des prélèvements le **3 avant midi**, puisque le fichier ne peut être produit que par le progiciel ; compte tenu du temps de production et de contrôle, l'interruption admissible est d'**environ un jour, et en tout cas moins de deux jours**, entre le 1er et le 3. En milieu de mois, plusieurs jours seraient supportables : la criticité du progiciel dépend de la période, comme une période fiscale pour un cabinet. La perte de données admissible peut être d'une journée, les paiements du jour pouvant être repris à partir des relevés de la banque.

*La continuité du service rendu aux locataires* (item 3)

- Les locataires ne peuvent ni consulter leur avis ni payer en ligne pendant six jours ; ceux qui viennent à l'agence n'obtiennent pas de réponse sur leur solde.
- Le centre d'appels recevrait environ **1 500 appels par jour**, trois fois plus que les quelque 500 appels habituels du début de mois, sans pouvoir consulter les comptes : saturation, attente, mécontentement, réclamations notées sur papier.
- Les agences et les gardiens perdent l'accès aux comptes ; une vingtaine de **nouveaux locataires** attendent leur contrat.
- Une journée de panne reste supportable (un afflux d'appels d'un jour, un léger retard) ; six jours dégradent fortement le service promis par le deuxième objectif et l'image de l'office auprès des représentants des locataires au conseil d'administration.

*Les états financiers* (item 4)

L'analyse identifie les postes exposés, sans écriture ni calcul d'incidence :
- **loyers et charges quittancés du mois** (environ 4,8 M€) : le quittancement reprend après le 7, avec un risque d'oubli ou de doublon à la reprise ; les montants doivent être rattachés au bon mois ;
- **créances sur les locataires** : pendant six jours, les comptes ne reflètent pas les paiements ; les impayés apparents sont gonflés par les 2,6 M€ de prélèvements non présentés, et l'ancienneté des impayés est faussée ;
- **trésorerie** : environ 2,6 + 1,0 = **3,6 M€** d'encaissements retardés, alors que l'office paie environ **1,5 M€** d'échéances d'emprunts le 10 ;
- **information de gestion** : six nuits de montants quittancés et encaissés manquent au PGI, ce qui retarde le suivi mensuel ;
- **en début janvier** (remarque de Mme VALPRÉAU) : les créances sur les locataires au 31 décembre doivent être arrêtées à partir de données de décembre complètes et rattachées au bon exercice ; une panne à ce moment fragilise l'arrêté des comptes annuels et oblige à reconstituer les données.

Avec une journée de panne, aucun de ces effets ne dure : le fichier des prélèvements part à temps et les rapprochements sont rattrapés en une nuit.

*Trois mesures de réduction de l'impact* (item 5)

| Mesure | Nature | Ce qu'elle réduit |
|---|---|---|
| **Desserrer le calendrier et garder une copie** : produire le fichier des prélèvements dès la fin du mois précédent, par exemple le 28, ce qui donne plusieurs jours de marge avant le 3 ; conserver chaque nuit, à l'office, une copie des données essentielles (comptes des locataires, échéancier, mandats de prélèvement) consultable sans le progiciel | organisationnelle | l'effet le plus coûteux, les prélèvements non présentés ; l'absence de réponse aux locataires |
| **Engagements de BAILORNE** : une durée maximale de rétablissement compatible avec le début du mois (moins d'une journée), une perte de données maximale, la restitution régulière d'une copie exploitable des données, l'information de l'office dans un délai fixé, l'absence de changement de version du 1er au 6, et un essai de reprise mené avec l'office | contractuelle | la durée de la panne et la perte de données ; la dépendance envers un seul hébergement |
| **Mode dégradé et communication de crise** : procédure écrite (paiements notés sur un registre provisoire, reçus manuels, relances du 15 suspendues tant que les comptes ne sont pas à jour, nouvelle date de prélèvement annoncée) ; cellule de crise réunissant la direction administrative et financière, la direction de la clientèle et la DSI ; message d'attente téléphonique, SMS aux locataires, consignes aux agences et aux gardiens | organisationnelle | la saturation du centre d'appels, les relances à tort, l'atteinte à l'image |

**Réponses tolérées**
- Durée maximale d'interruption exprimée autrement (« moins de 48 heures du 1er au 3 », « une demi-journée en début de mois »), si elle est déduite de la remise du fichier des prélèvements.
- Analyse présentée par catégorie d'impact (opérationnel, client, financier, image) plutôt que par processus, si les deux durées sont distinguées.
- Autres mesures justifiées : saisie des paiements reçus pendant la panne à partir des relevés de la banque ; plan de continuité et plan de reprise à formaliser et à exercer chaque année (en principe) ; deuxième circuit de production du fichier des prélèvements.
- Mention d'EBIOS Risk Manager ou de l'analyse d'impact d'un plan de continuité, sans développement de leurs étapes.

**Erreurs fréquentes**
- *Analyse sans distinction des deux durées* ou sans repérer que la date du 3 fait basculer l'impact (`JUR-T03`).
- *Plan de continuité et plan de reprise confondus* ; durée d'interruption et perte de données admissibles inversées (`ET-02`, `ET-03`).
- *Impact sur les comptes traité par des écritures ou des calculs d'incidence* — hors programme (UE 4) ; ou impact réduit à la perte d'un chiffre d'affaires, alors que les loyers restent dus et que le risque porte sur les créances, la trésorerie et l'arrêté des comptes.
- *Mesures purement techniques* (second hébergement, architecture), sans les mesures organisationnelles et contractuelles demandées (`JUR-T12`).
- *Retour sur la gouvernance de la relation avec l'éditeur* (instances, revues) à la place des mesures de réduction de l'impact (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Analyse d'impact sur l'activité, PCA, PRA | processus critiques, période critique, durée maximale d'interruption et perte de données admissibles, mode dégradé | F12 § 4 | notion de cours |
| Impact des risques SI sur les états financiers | postes exposés, calendrier de clôture, sans écriture | F10 § 4 | notion de cours |
| EBIOS Risk Manager | méthode d'appréciation des risques, distincte de l'analyse d'impact | `ebios_rm_1_5` ; F12 § 2 | en vigueur (version 1.5, 2024) |

---

### 3.4 – Une politique de sécurité qui couvre les chaufferies et les ascenseurs (3 points)

**Référence au programme**
- §4.2 – Définir et piloter la politique de cybersécurité : `4.2.a` « Définir et piloter une politique de sécurité du SI, en intégrant les enjeux de cybersécurité, de résilience organisationnelle et de gouvernance des systèmes critiques ». Limites : aucune mise en œuvre technique, aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de reconnaissance formelle d'une norme ; aucun assujettissement à déterminer ; aucune architecture du réseau.

**Annexes mobilisées** : annexe 3.4 (systèmes connectés, incident de la nuit du 15 au 16 janvier 2027, constats, position de la directrice générale), annexe 3.6 (ISO/IEC 27001:2022, EBIOS Risk Manager, RGPD) et annexe 1.1 (chaufferies et ascenseurs suivis par les plateformes des exploitants, TRÉVANSYS, quatre agences, troisième objectif de « Talmarène Habitat 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Politique de sécurité du SI définie (document approuvé par la direction qui fixe les objectifs de confidentialité, d'intégrité, de disponibilité et de traçabilité, le périmètre, les principes, les rôles, les règles et le contrôle) et résilience organisationnelle définie (capacité de l'organisation à maintenir ses missions essentielles pendant un incident et à s'en rétablir, par ses rôles, ses procédures et ses exercices) ; application : pour les chaufferies et les ascenseurs, la disponibilité touche la sécurité des personnes | 0,5 |
| 2 | Principes appliqués au cas : approche par les risques étendue aux exploitants, comptes nominatifs et moindre privilège (fin du compte unique et du code commun), séparation des systèmes techniques et des postes des agences (en principe), changements annoncés et réversibles, traçabilité des accès, protection des données dès la conception pour les capteurs | 0,5 |
| 3 | Périmètre : SI de gestion et systèmes techniques connectés (120 chaufferies, plus de 200 ascenseurs, équipements raccordés dans les agences des Rives et des Forges, capteurs envisagés), données des locataires, acteurs internes et prestataires (exploitants, TRÉVANSYS, BAILORNE, jeune pousse) ; liste des systèmes critiques avec leur propriétaire | 0,5 |
| 4 | Résilience organisationnelle : classement des systèmes critiques et durées d'arrêt admissibles (chauffage en hiver, téléalarme), retour arrière et intervention sur place prévus avant toute mise à jour, alerte de l'astreinte par l'exploitant, gestion de crise, retour d'expérience commun, exercices annuels avec les exploitants | 0,5 |
| 5 | Gouvernance des systèmes critiques avec les exploitants : rôles (direction générale, responsable de la sécurité à désigner, directeur du patrimoine propriétaire des systèmes techniques, DSI, TRÉVANSYS, déléguée à la protection des données), engagements attendus des exploitants (accès nominatifs et tracés, mots de passe changés, mises à jour annoncées et réversibles, information sur les incidents, exercices, clause d'audit) et instances (comité de sécurité des systèmes techniques, revue en comité de direction) | 0,5 |
| 6 | Pilotage : revue périodique et amélioration continue, contrôles, et un indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

*Définitions* (item 1)

La **politique de sécurité du système d'information** est le document de référence, approuvé par la direction générale, qui fixe les **objectifs** de sécurité (confidentialité, intégrité, disponibilité et traçabilité de l'information et des systèmes), le **périmètre**, les **principes**, l'**organisation** et les rôles, les **règles** et le **dispositif de contrôle** ; elle se décline en charte des utilisateurs et en procédures (F12 § 1). La **résilience organisationnelle** est la capacité de l'organisation à continuer d'assurer ses missions essentielles pendant un incident, puis à s'en rétablir et à en tirer les leçons ; elle repose sur des rôles, des procédures de fonctionnement dégradé, une gestion de crise et des exercices, et pas seulement sur la technique. Chez TALMARÈNE Habitat, la sécurité ne se limite pas aux données : une chaufferie arrêtée une nuit d'hiver ou une téléalarme d'ascenseur muette touchent la **sécurité des personnes**, comme le dit la directrice générale.

*Principes* (item 2)

- **Approche par les risques** : appréciation des risques avec une méthode comme EBIOS Risk Manager, qui prend en compte l'écosystème (annexe 3.6), donc les deux exploitants et la jeune pousse ; les mesures sont choisies au regard de ces risques, en s'appuyant sur les mesures de l'annexe A d'ISO/IEC 27001:2022 (accès, fournisseurs, incidents).
- **Comptes nominatifs et moindre privilège** : fin du compte unique des quarante techniciens et du code commun des boîtiers d'ascenseurs ; chacun n'accède qu'à ce dont il a besoin.
- **Séparation** des systèmes techniques et des postes de travail : dans les agences des Rives et des Forges, les automates et les boîtiers ne doivent plus partager le réseau des postes (principe posé par la politique ; sa réalisation relève de TRÉVANSYS et des exploitants).
- **Maîtrise des changements** : aucune mise à jour sans annonce à l'office, sans retour arrière prévu et hors des périodes critiques (une nuit d'hiver, un vendredi soir).
- **Traçabilité** des accès à distance et des interventions.
- **Protection des données dès la conception** pour les capteurs installés dans les logements, avec la déléguée à la protection des données : leurs mesures renseignent sur la vie des ménages (annexe 3.6).
- **Responsabilité de l'office** : confier l'exploitation à des tiers ne transfère pas le risque.

*Périmètre* (item 3)

- Le **système d'information de gestion** : progiciel de gestion locative en SaaS, PGI, extranet et application, tablettes, messagerie et bureautique en nuage.
- Les **systèmes techniques connectés** : télégestion des **120 chaufferies**, télésurveillance de **plus de 200 ascenseurs**, équipements raccordés au réseau des **agences des Rives et des Forges**, **capteurs** envisagés dans les logements.
- Les **données** des locataires et des salariés.
- Les **acteurs** : salariés et gardiens, les deux exploitants, TRÉVANSYS, BAILORNE, la jeune pousse.
- Première mesure : **dresser la liste des systèmes critiques**, ceux dont l'arrêt met en cause le service aux locataires ou leur sécurité, avec pour chacun un **propriétaire** désigné ; elle n'existe pas aujourd'hui.

*Résilience organisationnelle* (item 4)

- **Durées d'arrêt admissibles** par système critique : quelques heures au plus pour le chauffage en hiver, aucune interruption admissible pour la téléalarme des cabines d'ascenseurs.
- **Toute mise à jour à distance** est planifiée en heures ouvrées, annoncée à l'office, assortie d'un **retour arrière** testé et d'une possibilité d'**intervention sur place** ; en janvier 2027, l'exploitant n'a pas su revenir à la version précédente.
- **Alerte** : l'exploitant prévient l'astreinte de l'office dès qu'un système critique s'arrête ; l'office ne doit plus l'apprendre par les locataires, trois heures après les faits.
- **Gestion de crise** : rôles, information des locataires, moyens d'appoint pour une résidence privée de chauffage.
- **Retour d'expérience** commun après chaque incident, qui n'a pas eu lieu après janvier 2027, et **exercice annuel** avec les exploitants (scénario d'une chaufferie arrêtée une nuit d'hiver).

*Gouvernance des systèmes critiques avec les exploitants* (item 5)

| Acteur | Rôle |
|---|---|
| Directrice générale et comité de direction | approuvent la politique, acceptent les risques résiduels, arbitrent entre DSI et patrimoine ; compte rendu annuel au conseil d'administration |
| Responsable de la sécurité du SI, **à désigner** | pilote la politique, sur le SI de gestion comme sur les systèmes techniques ; rattaché à la directrice générale pour arbitrer entre DSI et patrimoine |
| Directeur du patrimoine | **propriétaire** des systèmes techniques : définit leur criticité et suit les exploitants |
| DSI et TRÉVANSYS | réseau de l'office, inventaire de ce qui y est raccordé, séparation des systèmes techniques |
| Déléguée à la protection des données | conseille sur les capteurs et les données des locataires |
| Exploitants | appliquent les exigences de sécurité de l'office |

**Engagements attendus des exploitants**, inscrits par avenant aux contrats : comptes nominatifs et accès à distance tracés ; changement des mots de passe et des codes ; liste des techniciens habilités ; mises à jour annoncées, planifiées et réversibles ; information de l'office sur tout incident dans un délai fixé ; participation aux exercices et aux retours d'expérience ; clause d'audit. **Instances** : un comité de sécurité des systèmes techniques, chaque trimestre, réunissant le responsable de la sécurité, le directeur du patrimoine, la DSI et les deux exploitants ; une revue annuelle en comité de direction.

*Pilotage* (item 6)

La politique est revue chaque année et après tout incident grave (amélioration continue), contrôlée par des revues des accès et par l'audit interne, et suivie par un tableau de bord présenté au comité de direction. Indicateur proposé :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux d'accès à distance nominatifs des exploitants | nombre de comptes d'accès à distance des exploitants nominatifs et revus au cours du trimestre / nombre total de comptes d'accès à distance des exploitants | inventaire des accès tenu par le responsable de la sécurité, listes fournies par les exploitants | trimestrielle | 100 % à la fin de 2028 | processus |

Autre indicateur possible : part des mises à jour des systèmes techniques annoncées et validées par l'office avant leur installation (nombre de mises à jour annoncées et validées avant installation / nombre de mises à jour installées ; source : registre des changements tenu avec les exploitants ; mensuelle ; cible 100 % ; axe processus).

**Réponses tolérées**
- Politique présentée selon une autre trame (objectifs, organisation, règles, contrôle), si les principes, le périmètre, la résilience, la gouvernance avec les exploitants et le pilotage y figurent.
- Responsable de la sécurité rattaché autrement (DSI), si le candidat justifie comment il arbitre avec le patrimoine et contrôle la DSI.
- Autre indicateur complet et relié au cas : délai d'alerte de l'astreinte après l'arrêt d'une chaufferie, part des systèmes critiques ayant fait l'objet d'un exercice dans l'année, part des avenants de sécurité signés.
- Mention du modèle Zero Trust comme cadre d'architecture pour les accès à distance, sans développement.

**Erreurs fréquentes**
- *Politique de sécurité réduite à une charte ou à une liste d'outils* (`ET-27`, `ET-01`).
- *Systèmes techniques laissés hors du périmètre* au motif qu'ils sont exploités par des tiers ; disponibilité ignorée au profit de la seule confidentialité (`JUR-S01`).
- *Mesures purement techniques* (paramétrage, architecture détaillée, test technique de sécurité) — hors programme (`JUR-T12`).
- *Responsable de la sécurité présenté comme un technicien* ou placé sous la seule autorité de la DSI sans pouvoir d'arbitrage (`ET-15`).
- *Indicateur incomplet* (sans formule, source, fréquence, cible ou axe) ou générique (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI, résilience | objectifs (CID et traçabilité), périmètre, principes, rôles, contrôle ; acteurs et responsable de la sécurité | F12 § 1 et § 4 | notion de cours |
| ISO/IEC 27001:2022 | système de management de la sécurité de l'information, annexe A de 93 mesures (fournisseurs, accès, incidents), en principe | `iso_27001_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | appréciation des risques en cinq ateliers, écosystème des prestataires | `ebios_rm_1_5` ; F12 § 2 | en vigueur (version 1.5, 2024) |
| RGPD | protection des données dès la conception pour les capteurs | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – Les bonnes pratiques Green IT (3 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.d` « Bonnes pratiques Green IT : éco-conception, mutualisation, cycle de vie des équipements ». Limites : aucun calcul d'empreinte, aucun chiffre d'étude nationale, aucune analyse de coûts, aucun assujettissement.

**Annexes mobilisées** : annexe 3.5 (constats de la DSI, témoignages), annexe 3.6 (RGESN, EcoIndex) et annexe 1.1 (extranet, application, tablettes des gardiens, TRÉVANSYS, deuxième et quatrième objectifs de « Talmarène Habitat 2032 »).

**Barème indicatif (3 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Green IT défini (réduire l'empreinte environnementale du système d'information lui-même sur tout le cycle de vie : concevoir, acheter, utiliser, faire durer, recycler), distingué de la seule économie d'énergie ; fabrication des équipements souvent prépondérante | 0,5 |
| 2 | Écoconception de l'extranet et de l'application (RGESN) : pages allégées, vidéo et carrousel supprimés, compatibilité avec les téléphones anciens ; effet (moins de données, locataires qui gardent leur téléphone, inclusion) et limite (refonte longue, note EcoIndex relative) | 0,5 |
| 3 | Mutualisation des serveurs : serveurs des agences sous-utilisés regroupés, applications peu utilisées retirées, serveurs du siège consolidés ; effet (moins de machines à fabriquer et à alimenter) et limite (dépendance des agences au lien avec le siège, travaux de TRÉVANSYS, empreinte déplacée si hébergement en nuage) | 0,5 |
| 4 | Cycle de vie des tablettes et des postes : durée portée à cinq ans pour les tablettes (14 achats par an au lieu d'environ 23) et à six ans pour les postes (50 au lieu de 75), réparation des écrans, renouvellement selon l'état, réemploi ; effet (moins d'équipements fabriqués) et limite (fin des mises à jour de sécurité et compatibilité des logiciels, contrat de TRÉVANSYS à revoir) | 0,5 |
| 5 | Impressions : recto verso et noir et blanc par défaut, impression libérée au copieur, retrait des imprimantes individuelles, documents versés directement dans la gestion électronique des documents ; effet et limite (habitudes, documents papier nécessaires aux locataires éloignés du numérique) | 0,5 |
| 6 | Pratique prioritaire désignée et justifiée (par exemple le cycle de vie des tablettes, décision immédiate avant le renouvellement de juin 2028 ; ou l'écoconception, qui sert aussi l'inclusion) | 0,5 |

Les items 2 à 5 rémunèrent chacun une pratique appliquée à l'annexe, avec son effet attendu et une limite ; une pratique sans limite ou sans effet vaut au plus la moitié de l'item.

**Réponse attendue**

*Le Green IT* (item 1)

Le **Green IT** regroupe les pratiques qui réduisent l'empreinte environnementale du **système d'information lui-même** sur tout son **cycle de vie** : concevoir des services sobres, acheter des équipements durables, les utiliser au juste besoin, les faire durer, puis les réemployer ou les recycler. Il se distingue de l'IT for green (le numérique au service de la réduction de l'empreinte de l'organisation, comme les capteurs de chauffage) et ne se réduit pas à une économie d'énergie : pour les terminaux, c'est souvent la **fabrication** qui pèse le plus, d'où l'importance de leur durée de vie (F14 § 3). Il sert directement le quatrième objectif de « Talmarène Habitat 2032 ».

*Quatre bonnes pratiques* (items 2 à 5)

| Domaine | Bonne pratique appliquée à l'annexe 3.5 | Effet attendu | Limite |
|---|---|---|---|
| **Écoconception de l'extranet et de l'application** (item 2) | appliquer le RGESN (annexe 3.6) : supprimer la vidéo en lecture automatique et le carrousel, alléger la page d'accueil de 6 Mo, limiter les fonctions aux usages réels (avis, solde, paiement, réclamation), rendre le service utilisable sur des téléphones de plus de cinq ans, espacer les mises à jour, proposer une version web légère sans application ; suivre la note EcoIndex (F aujourd'hui) | moins de données transférées et traitées ; surtout, les locataires n'ont plus à changer de téléphone pour accéder au service, alors qu'un tiers ont un appareil de plus de cinq ans ; **inclusion** des locataires éloignés du numérique (deuxième objectif) et moins de visites en agence pour un simple avis | refonte d'un service de 2016 longue et coûteuse en compétences ; l'EcoIndex est un indicateur **relatif** d'une page, qui ne mesure pas l'empreinte du service ; un service plus simple peut susciter plus d'usages (effet rebond) |
| **Mutualisation des serveurs** (item 3) | regrouper au siège les serveurs de fichiers et d'impression des agences, en commençant par ceux des Rives et des Forges, utilisés à environ 10 % de leur capacité ; retirer ou regrouper la dizaine de serveurs du siège qui n'hébergent qu'une application ancienne ou peu utilisée (virtualisation) ; ajuster la climatisation de la salle | moins de serveurs à fabriquer, à renouveler et à alimenter ; moins de climatisation | les agences dépendent alors de leur liaison avec le siège : une coupure les prive de leurs fichiers ; travaux à confier à TRÉVANSYS dans le cadre de son contrat ; un transfert vers un hébergement en nuage déplacerait l'empreinte chez le fournisseur sans la supprimer (F14 § 5) |
| **Cycle de vie des tablettes et des postes** (item 4) | porter la durée d'usage des tablettes de trois à cinq ans (environ 70 / 3 ≈ 23 tablettes achetées par an, contre 70 / 5 = 14) et celle des postes de quatre à six ans (300 / 4 = 75 postes par an, contre 300 / 6 = 50, soit un tiers de moins) ; renouveler selon l'état et non par lots ; prévoir la **réparation** des écrans cassés et des coques de protection ; confier les appareils repris à une filière de **réemploi** après effacement des données ; introduire des critères de durabilité, de réparabilité et de reconditionnement dans les achats | environ 40 % de tablettes et un tiers de postes achetés en moins, donc moins d'équipements fabriqués, ce qui agit sur le premier poste de l'empreinte des terminaux | fin des mises à jour de sécurité et compatibilité avec le module mobile des interventions à vérifier ; contrat de TRÉVANSYS à adapter ; satisfaction des utilisateurs à préserver (écran, rapidité) |
| **Impressions** (item 5) | impression recto verso et en noir et blanc par défaut ; impression libérée au copieur par le badge de l'utilisateur, qui supprime les documents jamais retirés ; retrait progressif de la plupart des 110 imprimantes individuelles au profit des 12 copieurs partagés ; versement direct dans la gestion électronique des documents des dossiers qui y finissent déjà | moins de papier, d'encre et d'appareils à fabriquer et à entretenir ; confidentialité améliorée par l'impression libérée | habitudes des agences ; certains documents restent nécessaires sur papier pour les locataires éloignés du numérique : la dématérialisation ne doit pas les exclure |

*La pratique par laquelle commencer* (item 6)

Je commencerais par le **cycle de vie des tablettes et des postes** : le renouvellement complet des 70 tablettes est prévu en juin 2028, alors qu'elles fonctionnent (témoignage du gardien) ; le suspendre et prévoir la réparation est une **décision immédiate**, qui agit sur la fabrication des équipements, souvent le premier poste de l'empreinte des terminaux ; l'avenant au contrat de TRÉVANSYS sur la durée des postes peut suivre. L'**écoconception** de l'extranet et de l'application est lancée en parallèle, car elle demande plus de temps et sert aussi l'inclusion des locataires.

**Réponses tolérées**
- Écoconception désignée comme prioritaire, si le choix est justifié par son double effet, environnemental et social (un tiers des locataires, témoignage de Mme PELLEVRAT, deuxième objectif), et par le renouvellement de téléphones évité chez les locataires.
- Durées cibles différentes (quatre ou six ans pour les tablettes, cinq ans pour les postes) si elles sont justifiées ; ordres de grandeur exprimés qualitativement.
- Autres pratiques en complément : sensibilisation des salariés et des gardiens ; extinction des postes la nuit, présentée comme un geste d'efficacité et non comme toute la démarche ; purge des fichiers inutiles ; un seul écran au siège quand deux ne sont pas nécessaires.
- Distinction avec la sobriété numérique (interroger le besoin avant l'efficacité), sans être exigée.

**Erreurs fréquentes**
- *Green IT ou sobriété confondus avec la seule économie d'énergie* (`ET-12`).
- *Empreinte réduite à l'électricité*, fabrication des équipements oubliée (`ET-38`).
- *Pratiques génériques* sans lien avec l'annexe, ou sans effet ni limite (`JUR-T01`).
- *Chiffre d'étude nationale, calcul d'empreinte ou analyse de coûts introduits* — non attendus.
- *Dématérialisation imposée à tous les locataires*, sans égard pour ceux qui sont éloignés du numérique (deuxième objectif).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Green IT, sobriété, IT for green | définition, actions par domaine (matériel, hébergement, logiciels, usages, achats), fabrication souvent prépondérante pour les terminaux | F14 § 1 et § 3 | notion de cours |
| RGESN | écoconception, juste besoin, compatibilité avec des équipements anciens | `rgesn_2024` ; F14 § 2 | en vigueur (version 2, 17/05/2024) |
| EcoIndex | note de A à G d'une page web, indicateur relatif | `ecoindex` ; F14 § 4 | en vigueur |
| Durée de vie des équipements, mutualisation | achats évités par l'allongement de la durée de vie ; virtualisation ; empreinte déplacée vers le fournisseur en nuage | F14 § 4 et § 5 | notion de cours |
