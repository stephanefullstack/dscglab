# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 144 — Dossier 3 (14 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1, audit du SI et critères de performance et de conformité ; § 3.1 et § 3.2, habilitations, séparation des tâches et piste d'audit fiable), F11 blockchain et cryptoactifs (§ 1, clés et conservation ; § 3.1, ce que MiCA régit ; § 3.2, ce qu'il ne régit pas ; § 3.4, ISO 22739) et `commun/fiches/sapin2_lcbft_mica.md` (§ 3.2 à § 3.4, catégories de jetons, livre blanc, prestataires agréés, passeport, fin de la période transitoire), F12 sécurité et résilience (§ 1, CID et traçabilité, politique de sécurité, acteurs ; § 2, ISO/IEC 27001:2022, ISO/IEC 27002:2022 et EBIOS Risk Manager ; § 3, gestion des identités et double authentification ; § 4, sauvegardes et restauration ; § 5, hameçonnage et usurpation), F13 intelligence artificielle (§ 1, apprentissage automatique et IA générative ; § 2, détection et analyse comportementale ; § 3, biais, dépendance, confidentialité ; § 4, gouvernance de l'IA ; § 5, AI Act et calendrier après le règlement (UE) 2026/1744), F14 numérique responsable (§ 2, rôle de la DSI dans la collecte et la traçabilité des données de durabilité) et `commun/fiches/CSRD_ESRS_omnibus.md` (§ 1, double matérialité et chaîne de valeur ; § 2, architecture des ESRS et norme volontaire ; § 5, formulation retenue pour les groupes clients), F15 RGPD opérationnel (§ 2, registre des traitements ; § 3, analyse d'impact ; § 4, protection des données dès la conception ; § 5, prestataires qui traitent des données pour le compte de la chambre), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 1 h 03 : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas. À la question 3.2 notamment (1,5 point, environ 7 minutes), une copie peut traiter chaque question des commerçants et des PME en deux ou trois lignes.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 La délivrance des documents pour l'export | `3.2.c` Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. | 2 |
| 3.2 Les cryptoactifs expliqués aux commerçants et aux PME | `3.3.d` Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO | 1,5 |
| 3.3 L'intelligence artificielle au service de la détection | `4.1.f` Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques | 3,5 |
| 3.4 La politique de sécurité commune de la chambre | `4.2.b` Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques | 3,5 |
| 3.5 La plateforme de données de durabilité des PME | `4.3.b` Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) | 3,5 |
| **Dossier 3 – Évaluer, sécuriser et rendre durable le système d'information** |  | **14** |

Répartition indicative : connaissances (critères de performance et de conformité, cadre de MiCA et d'ISO 22739, apports et limites de l'IA de détection, démarche d'élaboration d'une politique de sécurité, exigences sur les données de durabilité et rôle de la DSI) environ 2,5 points (le premier item de chaque question) ; analyse des annexes et recommandations environ 11,5 points, soit environ 82 %. Durée conseillée : 14 points × 4,5 minutes = 63 minutes, soit 1 h 03.

---

### 3.1 – La délivrance des documents pour l'export (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.c` « Critères de performance et de conformité : fiabilité, efficacité, sécurité, conformité RGPD, etc. » (critères définis, constat tiré de l'annexe, recommandation ; conformité au RGPD : registre, durée de conservation, prestataires ; piste d'audit fiable des traitements, en principe). Limites : ni démarche complète d'une mission, ni facteurs de succès d'un audit ; aucune norme d'audit ; aucun audit légal ; aucun droit douanier ni aucune règle sur l'origine des marchandises.

**Annexes mobilisées** : annexe 3.1 (processus, volumes et délais de 2028, constats de la revue de Mme CARVENNEC), annexe 3.6 (RGPD) et annexe 1.1 (portail et service en ligne des documents pour l'export, deux sites, premier et quatrième objectifs d'« Entreprendre 2031 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Critères présentés : l'évaluation rapproche des constats d'un critère fixé à l'avance ; critères de performance (efficacité : atteinte de l'objectif dans les délais ; efficience ; fiabilité : données et traitements exacts, complets, vérifiables) et de conformité (sécurité : confidentialité, intégrité, disponibilité, traçabilité ; conformité au RGPD : registre, durée de conservation, prestataires encadrés) ; la recommandation traite la cause de l'écart | 0,5 |
| 2 | Fiabilité et efficacité appliquées : contrôles approfondis sans trace et pratiques divergentes entre sites, trois documents délivrés sur des factures falsifiées → sélection et résultat du contrôle enregistrés dans le service, règle commune ; délai de trois jours à Tréfanges contre un à Arvelonne pour une même charge de 4 000 demandes par agent, engagement d'un jour non tenu, attente liée au poste et à la carte de signature uniques → signature personnelle par agent, file de traitement commune aux deux sites | 0,5 |
| 3 | Sécurité et conformité au RGPD appliquées : comptes partagés dans 480 entreprises sur 1 200, demande déposée par un ancien salarié, carte de signature partagée → comptes nominatifs gérés par un référent de chaque entreprise, double authentification, carte personnelle ; 900 000 fichiers depuis 2015 sans durée, contrat d'archivage de 2019 muet, registre non mis à jour → durée fixée et purge, contrat écrit avec la société d'archivage, registre unique complété | 0,5 |
| 4 | Piste d'audit fiable : reconstituer pour chaque document le chemin de la demande à la délivrance (déposant nominatif, horodatage de chaque étape, pièces non modifiables après dépôt, agent qui contrôle et résultat du contrôle, agent qui signe, numéro du document relié à la demande, journaux protégés et conservés pendant une durée définie), qui permettrait de dire si les trois demandes falsifiées avaient été contrôlées | 0,5 |

Les items 2 et 3 rémunèrent chacun deux critères appliqués : constat de l'annexe et recommandation. Un seul critère traité, ou des critères sans constat ou sans recommandation, valent au plus la moitié de l'item.

**Réponse attendue**

*Les critères de performance et de conformité* (item 1)

L'audit du système d'information est un examen indépendant et méthodique qui apprécie un processus ou un système au regard d'un **référentiel** ; évaluer, c'est rapprocher des **constats**, fondés sur des faits vérifiables, d'un **critère** fixé à l'avance ; l'écart fonde l'appréciation, et la **recommandation** traite la cause de l'écart (F10 § 1.1) :
- critères de **performance** : l'**efficacité** (le processus atteint son objectif, ici délivrer un document juste dans le délai annoncé d'un jour ouvré), l'**efficience** (au prix de moyens raisonnables) et la **fiabilité** (données et traitements exacts, complets et vérifiables : un document délivré à la bonne entreprise, sur des pièces authentiques et contrôlées) ;
- critères de **conformité** : la **sécurité** (confidentialité, intégrité, disponibilité et traçabilité des données et des opérations), la **conformité au RGPD** (traitement inscrit au registre, données limitées au nécessaire, durée de conservation définie, prestataires encadrés par un contrat écrit : annexe 3.6), ainsi que la conformité aux procédures internes.

| Critère | Constat tiré de l'annexe 3.1 | Recommandation |
|---|---|---|
| **Fiabilité** (item 2) | **insuffisante** : la procédure prévoit un contrôle approfondi d'une demande sur dix, soit environ 2 400 par an, mais **aucune trace** ne dit lesquelles ni avec quel résultat ; Arvelonne choisit « au hasard », Tréfanges contrôle « toutes celles des nouveaux clients » : deux pratiques pour une même procédure ; **trois documents** ont été délivrés sur la base de **factures falsifiées**, sans que l'on puisse dire s'ils avaient été contrôlés | **contrôle approfondi tracé dans le service en ligne** : demandes à contrôler désignées par le système (tirage aléatoire complété de critères de risque : nouvelle entreprise, montant inhabituel), résultat enregistré (agent, date, pièces demandées, décision) ; règle unique pour les deux sites ; revue mensuelle des contrôles par un responsable |
| **Efficacité** (item 2) | **insuffisante à Tréfanges** : délai moyen de **3 jours ouvrés**, contre **1 jour** à Arvelonne et un engagement affiché d'**un jour**, alors que la charge est la même (**4 000 demandes par agent** sur chaque site : 16 000 pour 4, 8 000 pour 2) ; la cause est organisationnelle : un seul poste et la carte de signature de la responsable, absente ou occupée, font attendre les documents | **carte de signature personnelle** pour chaque agent ; **file de traitement commune** aux deux sites, qui permet à tout agent de traiter toute demande, en cohérence avec le guichet unique d'« Entreprendre 2031 » ; suivi mensuel du délai par site au regard de l'engagement d'un jour |
| **Sécurité** (item 3) | **insuffisante** : dans **480 des 1 200 entreprises** (40 %), jusqu'à huit salariés partagent un identifiant : on ignore qui dépose, et un **ancien salarié** a déposé une demande trois mois après son départ ; à Tréfanges, deux agents signent avec la **carte d'une autre personne** : la signature n'identifie plus le signataire (traçabilité, intégrité, authenticité des documents délivrés) | **comptes nominatifs** pour chaque salarié habilité, rattachés au compte de l'entreprise et gérés par un **référent désigné par l'entreprise**, qui ajoute et retire ses utilisateurs ; **double authentification** au dépôt ; **une carte de signature par agent**, jamais prêtée |
| **Conformité au RGPD** (item 3) | **non conforme** : environ **900 000 fichiers** conservés depuis **2015** sans durée fixée, avec les noms et coordonnées de dirigeants, de salariés et de clients étrangers ; les archives de Tréfanges sont confiées à une société d'archivage par un **contrat de 2019** qui ne dit rien de la sécurité, de la confidentialité, du lieu de stockage, de la restitution ni de la suppression ; **registres** des anciennes chambres non fusionnés ni mis à jour, **service en ligne absent** | **durée de conservation** fixée avec la direction de l'appui aux entreprises selon le besoin réel, puis **purge** de l'existant ; **contrat écrit** avec la société d'archivage (sécurité, confidentialité, lieu de stockage, restitution ou suppression en fin de contrat) ; **registre unique** de la chambre, complété du service en ligne (finalité, données, personnes concernées, destinataires, durée, mesures de sécurité) (F15 § 2 et § 5) |

*La piste d'audit fiable* (item 4)

Une **piste d'audit fiable** permet de reconstituer, pour chaque document délivré, le chemin complet de la demande au document, et inversement (F10 § 3.2). Elle exigerait ici :
- l'**identité nominative** du salarié qui dépose la demande ;
- l'**horodatage** de chaque étape (dépôt, contrôle, signature, téléchargement) ;
- des **pièces non modifiables** après le dépôt, toute pièce ajoutée étant versionnée ;
- l'**agent qui contrôle**, la nature du contrôle (simple ou approfondi) et son **résultat** ;
- l'**agent qui signe**, avec sa propre carte ;
- un **numéro unique** du document relié à la demande ;
- des **journaux** protégés contre la modification et conservés pendant une durée définie.

Avec elle, la chambre pourrait répondre à la question qu'elle ne peut trancher aujourd'hui : les trois demandes appuyées sur des factures falsifiées avaient-elles été contrôlées, et par qui ?

Les critères se renforcent : les comptes partagés sont à la fois une faiblesse de sécurité et la raison pour laquelle aucune piste d'audit n'est possible ; la carte de signature unique nuit à la fois à la sécurité et à l'efficacité. Je commencerais par les comptes nominatifs et la traçabilité du contrôle, qui fondent la confiance dans les documents de la chambre, puis par le registre et la durée de conservation.

**Réponses tolérées**
- Critères présentés autrement (efficacité, efficience, fiabilité, sécurité, conformité), si chacun est défini et appliqué ; efficience mentionnée sans être exigée.
- Constats rattachés à un autre critère s'ils sont justifiés : la carte de signature unique classée en efficacité, les factures falsifiées en sécurité.
- Recommandations présentées en plan d'action avec un responsable et une échéance, ou rattachées à ISO/IEC 27001:2022 (mesures relatives aux accès et aux fournisseurs), si chacune répond à un constat.
- Durée de conservation proposée par le candidat (par exemple quelques années après la délivrance), si elle est justifiée par le besoin et présentée comme une hypothèse.
- Délai de Tréfanges expliqué aussi par le contrôle approfondi de toutes les demandes des nouveaux clients, si la recommandation en tient compte (règle de sélection commune aux deux sites).

**Erreurs fréquentes**
- *Critères récités sans application* aux documents pour l'export, ou recommandation sans constat de l'annexe (`JUR-T01`, `ET-39`).
- *Démarche complète d'une mission d'audit* ou facteurs de succès à la place de l'évaluation demandée (`JUR-T07`).
- *Évaluation confondue avec l'audit légal des comptes* (`ET-34`).
- *Dérive vers le droit douanier* (règles d'origine, contrôle des marchandises) ou vers le droit des données personnelles (bases légales, droits des personnes, pouvoirs de l'autorité de contrôle), qui ne sont pas demandés.
- *Piste d'audit réduite à « garder des journaux »*, sans identité nominative ni lien entre la demande et le document.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI, critères de performance et de conformité | critère, constat, appréciation, recommandation ; efficacité, efficience, fiabilité, sécurité, conformité | F10 § 1.1 | notion de cours |
| Habilitations et piste d'audit fiable | comptes nominatifs, traçabilité des contrôles, chemin de la pièce au résultat | F10 § 3.1 et § 3.2 ; F12 § 3 | notion de cours |
| RGPD | registre des traitements, durée de conservation, minimisation, prestataire encadré par un contrat écrit | `rgpd` ; F15 § 2 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.2 – Les cryptoactifs expliqués aux commerçants et aux PME (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.d` « Cadres réglementaires émergents : règlement MiCA (Markets in Crypto-Assets), NEP, normes ISO » (catégories de jetons et émetteurs, offre au public et livre blanc, prestataires agréés, passeport, fin des enregistrements nationaux ; ISO 22739, norme de vocabulaire). Limites : aucune analyse juridique ; aucune fiscalité ; aucune écriture ; aucun développement de chaîne de blocs.

**Annexes mobilisées** : annexe 3.2 (trois questions, deux prestataires, projet de fiche de M. DORLANGE), annexe 3.6 (MiCA, ISO 22739:2024) et annexe 1.1 (appui aux entreprises, transition numérique des PME, troisième objectif d'« Entreprendre 2031 »).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Cadre présenté en principe : MiCA, règlement européen applicable depuis le 30 décembre 2024 (jetons stables depuis le 30 juin 2024), qui encadre l'offre au public, l'émission des jetons stables (jetons de monnaie électronique émis par des établissements de crédit ou de monnaie électronique) et les prestataires agréés ; cadre récent et évolutif, qui appelle une veille ; il ne traite pas de la fiscalité ; ISO 22739:2024, norme de vocabulaire, ni d'exigences ni certifiable | 0,5 |
| 2 | Réponses aux trois questions : boutique (le prestataire qui échange les cryptoactifs contre des euros doit être agréé ou régulé ; risques : prestataire non autorisé, délai d'un jour, volatilité si le commerçant gardait des cryptoactifs) ; PME (jetons de monnaie électronique dont l'émetteur doit être un établissement de crédit ou de monnaie électronique, émetteur inconnu, intermédiaire à vérifier, virement bancaire à défaut) ; jeune entreprise (offre au public de 2 M€, au-delà des exemptions : livre blanc rédigé, notifié et publié par la société ; des jetons donnant des droits financiers relèveraient d'un autre régime) ; deux réponses justes et justifiées valent 0,25 | 0,5 |
| 3 | Prestataires et fiche : prestataire 1, enregistrement national sans agrément, ne peut plus exercer en France depuis le 2 juillet 2026 ; prestataire 2, agréé dans un autre État membre, peut exercer en France grâce à la validité de l'agrément dans toute l'Union, à vérifier sur la liste officielle ; fiche corrigée : ISO 22739 n'est ni certifiable ni une garantie, le bon critère est l'agrément MiCA vérifié | 0,5 |

**Réponse attendue**

*Le cadre réglementaire émergent, en principe* (item 1)

- Le **règlement MiCA** (règlement (UE) 2023/1114, applicable depuis le 30 décembre 2024, et depuis le 30 juin 2024 pour les jetons stables) est le premier cadre européen d'ensemble des cryptoactifs. Il encadre trois choses (annexe 3.6 ; F11 § 3.1) :
  - l'**offre au public** de cryptoactifs, qui suppose en principe un document d'information, le **livre blanc** ;
  - l'**émission des jetons stables** : les **jetons de monnaie électronique**, qui se réfèrent à une seule monnaie officielle, ne peuvent être émis que par un **établissement de crédit** ou un **établissement de monnaie électronique** ;
  - les **prestataires de services sur cryptoactifs** (conservation, échange contre des euros, transfert…), qui doivent être **agréés**, l'agrément obtenu dans un État membre valant dans toute l'Union ; depuis le **2 juillet 2026**, seuls les prestataires agréés peuvent exercer en France.
- Le règlement **ne traite pas** de la fiscalité (F11 § 3.2), et il exclut les cryptoactifs qui sont des instruments financiers. Il protège contre les acteurs non autorisés, sans supprimer le risque de l'émetteur ni celui du prestataire.
- La norme **ISO 22739:2024** fixe le **vocabulaire** des chaînes de blocs et des registres distribués (bloc, nœud, consensus, portefeuille, jeton) : elle aide à rédiger une fiche claire, mais ce n'est **ni une norme d'exigences ni une norme certifiable** (F11 § 3.4).
- Ce cadre est **émergent** : récent et appelé à évoluer, il impose à la chambre une **veille** datée de ce qu'elle dit aux entreprises.

*Les trois questions* (item 2)

| Question | Réponse en principe |
|---|---|
| **Boutique de cycles** | Le prestataire reçoit les cryptoactifs, les **échange contre des euros** et les **transfère** : ce sont des services sur cryptoactifs, réservés aux prestataires **agréés** selon MiCA ou aux établissements déjà régulés qui l'ont notifié. Le commerçant, qui ne reçoit que des euros, n'a pas en principe d'agrément à demander, sans analyse juridique plus poussée. Ses risques : un **prestataire non autorisé** ; un **délai d'un jour** pendant lequel il dépend de la solidité du prestataire ; la **commission de 1,5 %** ; et la **volatilité** s'il gardait des cryptoactifs, ce qu'il doit éviter. Conseil : vérifier l'agrément sur la liste officielle et lire les conditions du contrat avant de s'engager |
| **PME importatrice** | Des jetons adossés à l'euro sont en principe des **jetons de monnaie électronique** : seuls un établissement de crédit ou un établissement de monnaie électronique peuvent les émettre. « Aussi sûrs que des euros » ne vaut que si l'**émetteur** est autorisé et solide : or l'intermédiaire **ne dit pas qui les émet**, ce qui doit alerter. L'intermédiaire qui détient ou transfère les jetons pour la PME doit lui-même être **agréé**. Conseil : ne rien accepter tant que l'émetteur et l'intermédiaire ne sont pas identifiés et autorisés ; à défaut, s'en tenir au **virement bancaire** |
| **Jeune entreprise** | Des jetons qui donnent accès à la future plateforme à prix réduit sont d'**autres cryptoactifs** au sens de MiCA (ni jetons de monnaie électronique, ni jetons se référant à des actifs). Une **offre au public de 2 M€** partout en France dépasse le seuil d'exemption d'un million d'euros sur douze mois et ne vise ni moins de 150 personnes par État membre ni les seuls investisseurs qualifiés. La société, personne morale, doit donc **rédiger, notifier et publier un livre blanc**. Si les jetons donnaient droit à une part des bénéfices ou du capital, ce seraient des **instruments financiers**, exclus de MiCA et soumis à d'autres règles. Conseil : se faire accompagner et s'informer auprès de l'autorité compétente avant toute offre ; la chambre informe et oriente, sans analyse juridique |

*Les deux prestataires et la fiche de l'atelier* (item 3)

- **Prestataire 1** : un **enregistrement national de 2021**, sans agrément depuis, ne suffit plus. Depuis le **2 juillet 2026**, seuls les prestataires agréés selon MiCA peuvent exercer en France : il **n'est pas autorisé**, et les commerçants doivent le refuser.
- **Prestataire 2** : un **agrément obtenu en 2025** auprès de l'autorité d'un autre État membre **vaut dans toute l'Union** : il peut proposer ses services en France, à condition que l'agrément soit **vérifié sur la liste officielle** des prestataires agréés et couvre les services proposés.
- **Fiche de M. DORLANGE** : la phrase est fausse. ISO 22739 est un **vocabulaire** ; on ne peut s'y « conformer » au sens d'exigences, aucun organisme ne la contrôle, et elle ne garantit rien de la sécurité d'une plateforme. Version corrigée : « Vérifiez que votre prestataire est agréé selon le règlement MiCA, ou qu'il est un établissement déjà régulé qui a notifié ce service, sur la liste officielle des prestataires agréés. Sans cela, ne signez pas. »

**Réponses tolérées**
- Conseil de refus pur et simple à la boutique ou à la PME, s'il est justifié par l'incertitude sur le prestataire, l'émetteur et l'absence de besoin.
- Mention de la vigilance sur l'origine des fonds d'un paiement inhabituel, sans analyse juridique.
- Mention de la conservation des clés : perdre la clé privée, c'est perdre les jetons (F11 § 1), pour déconseiller à la boutique ou à la PME de détenir elles-mêmes des jetons.
- Pour la jeune entreprise, copie qui pose l'hypothèse explicite d'une offre faite à plus de 150 personnes : réponse complète ; copie qui discute cette exemption : non pénalisée.
- Pour la jeune entreprise, rappel qu'un projet non encore ouvert fait porter un risque aux acheteurs de jetons, sans analyse juridique.

**Erreurs fréquentes**
- *Attribuer au règlement sur les cryptoactifs des questions qu'il ne traite pas*, comme la fiscalité, ou le présenter comme une garantie de valeur (`ET-35`).
- *ISO 22739 présentée comme une norme certifiable* ou comme une garantie de sécurité : c'est un vocabulaire.
- *Enregistrement national présenté comme suffisant* après le 2 juillet 2026, ou agrément d'un autre État membre jugé sans valeur en France.
- *Jetons adossés à l'euro présentés comme sans risque* parce qu'« un jeton vaut un euro », sans examen de l'émetteur (`ET-19`).
- *Analyse juridique développée* des jetons ou détail technique de la chaîne de blocs — non attendus (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| MiCA | offre au public et livre blanc, exemptions, jetons de monnaie électronique et émetteurs autorisés, prestataires agréés, notification des établissements régulés, validité de l'agrément dans l'Union, fin des enregistrements nationaux au 2 juillet 2026, exclusion des instruments financiers | `mica` ; F11 § 3.1 et § 3.2 ; fiche commune § 3.2 à § 3.4 | applicable depuis le 30/12/2024 |
| ISO 22739:2024 | vocabulaire des chaînes de blocs et des registres distribués, ni norme d'exigences ni norme certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| Clés et conservation | perte de la clé privée = perte des jetons | F11 § 1 | notion de cours |

---

### 3.3 – L'intelligence artificielle au service de la détection (3,5 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.f` « Apports potentiels de l'intelligence artificielle dans la détection et la prévention des risques » (filtrage, analyse comportementale, corrélation des journaux ; limites : fausses alertes, menaces manquées, données, opacité, dépendance ; conditions de mise en œuvre). Limites : aucun développement d'algorithme ; aucun test technique de sécurité ; aucune qualification pénale ; aucun classement juridique d'un outil au regard de l'AI Act ; aucune analyse des coûts.

**Annexes mobilisées** : annexe 3.3 (incidents de janvier et de février 2029, proposition de l'ESN infogérante, résultats du pilote, positions), annexe 3.6 (AI Act, RGPD) et annexe 1.1 (ESN infogérante, 480 collaborateurs et 260 vacataires, plateforme de formation à distance, quatrième objectif d'« Entreprendre 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Apports et limites de l'IA présentés : apprentissage automatique qui classe les courriels à partir d'exemples, apprend le comportement habituel des comptes pour en signaler les écarts et relie des événements de plusieurs journaux ; il produit un score ou une alerte, une probabilité et non une certitude ; détection plus rapide et plus large, prévention quand l'alerte précède le dommage ; limites : fausses alertes et menaces manquées, dépendance aux données, opacité, dépendance au fournisseur, attaquants qui utilisent aussi l'IA générative | 0,5 |
| 2 | Deux apports tirés du pilote, chiffrés : trois comptes compromis détectés et suspendus en moins d'une heure, contre 36 heures et 4 000 courriels piégés en février ; 36 000 courriels malveillants bloqués, dont 2 000 qui imitaient la chambre ; incident reconstitué en deux heures au lieu de trois jours | 0,5 |
| 3 | Trois limites chiffrées ou argumentées : 90 % de fausses alertes (1 350 sur 1 500, environ 500 alertes par mois, deux jours par semaine d'un ingénieur) et 300 courriels légitimes bloqués, dont 40 demandes de documents, que le blocage automatique aurait supprimés ; menace manquée sur un compte de vacataire hors du pilote (400 apprenants) ; faux courriels envoyés aux entreprises invisibles pour le service (vague d'avril, 60 appels) ; données copiées chez un sous-traitant sans localisation ni durée, modèle entraîné pour tous les clients, rien de restitué ; deux limites justifiées valent 0,5 | 1 |
| 4 | Supervision humaine et données : aucune suppression ni blocage sans examen, sauf suspension conservatoire d'un compte au score le plus élevé revue aussitôt par une personne ; destinataires des alertes, procédure et astreinte définis ; seuils ajustés pour réduire les fausses alertes ; périmètre étendu aux vacataires et aux comptes de la plateforme de formation à distance ; données limitées, localisation et durée fixées, aucune réutilisation sans accord | 0,5 |
| 5 | Réversibilité et cadres en principe : restitution des journaux, de l'historique des alertes et des règles propres à la chambre en fin de contrat ; RGPD (données des collaborateurs, des vacataires et des correspondants : registre, finalité limitée à la sécurité, information des personnes, contrat écrit avec l'ESN et accord sur son sous-traitant, analyse d'impact avant déploiement) ; AI Act (maîtrise de l'IA du personnel qui examine les alertes, documentation demandée à l'ESN, usage limité à la sécurité sans évaluation des personnes, classement non établi) | 0,5 |
| 6 | Recommandation motivée, en réponse à l'ESN et au DSI : adopter le service comme aide à la détection, sans blocage automatique, aux conditions posées ; compléter par des mesures sans IA (double authentification pour tous, sensibilisation, information des entreprises sur les faux courriels) | 0,5 |

**Réponse attendue**

*Les apports et les limites de l'IA dans la détection* (item 1)

Les services de détection reposent sur l'**apprentissage automatique** : un modèle apprend à partir de données, sans que toutes les règles soient écrites à la main (F13 § 1 et § 2). Il intervient de trois façons :
- le **filtrage des courriels** : le modèle a appris à **classer** les messages à partir d'exemples de courriels malveillants et légitimes ;
- l'**analyse comportementale** : il apprend le **comportement habituel** de chaque compte (horaires, lieux, volumes) et signale les **écarts** ;
- la **corrélation des journaux** : il relie des événements isolés de plusieurs sources (messagerie, portail, postes), ce qui accélère la détection et la reconstitution d'un incident.

Il produit un **score** ou une **alerte**, c'est-à-dire une probabilité, et non une certitude. Il sert à la **détection** et à la **prévention** quand l'alerte précède le dommage, par exemple en suspendant un compte avant qu'il n'envoie des milliers de courriels.

Ses **limites** tiennent à sa nature statistique :
- des **fausses alertes** et des **menaces manquées** ;
- une dépendance à la **qualité et à la complétude des données** qu'on lui fournit ;
- une **explicabilité** limitée et une **dépendance** au fournisseur du modèle ;
- une **course aux armements** : les attaquants utilisent aussi l'**IA générative** pour rédiger des courriels frauduleux crédibles (F13 § 2 et § 3).

L'IA n'est pas infaillible : elle oriente l'examen humain, elle ne le remplace pas.

*Deux apports au vu du pilote* (item 2)

| Apport | Ce que montre le pilote |
|---|---|
| **Une détection rapide des comptes compromis** | trois comptes compromis ont été **détectés et suspendus en moins d'une heure** chacun ; en février, le compte du conseiller de Tréfanges avait envoyé environ **4 000 courriels piégés** et l'incident n'avait été découvert qu'**environ 36 heures** plus tard, par les appels des entreprises |
| **Un filtrage efficace sur les imitations de la chambre et une enquête plus rapide** | **2 000** courriels qui imitaient la chambre bloqués avant d'atteindre les collaborateurs, parmi **36 000 courriels malveillants** sur 1 200 000 reçus ; un incident est **reconstitué en deux heures** grâce aux journaux corrélés, contre **trois jours** en février, avec des journaux que personne ne consultait en dehors des incidents |

*Trois limites* (item 3)

1. **Des fausses alertes en masse et des courriels légitimes bloqués** : **1 350 alertes sur 1 500** sont fausses, soit **90 %** et neuf fausses alertes pour une vraie menace. Elles représentent environ **500 alertes par mois** et **deux jours par semaine** d'un ingénieur, alors que personne n'est chargé de la sécurité à plein temps. **300 courriels légitimes** ont été bloqués, dont **40 demandes de documents pour l'export**. Avec le **blocage automatique et la suppression** que propose l'ESN, ces demandes auraient été perdues et des conseillers en déplacement privés de leur compte.
2. **Un périmètre et des données incomplets** : le service ne voit que ce qu'on lui donne. Les comptes des **260 vacataires** et ceux de la plateforme de formation à distance étaient hors du pilote ; la **seule menace manquée** est justement le compte d'un vacataire dont la mission était terminée, qui a servi à télécharger les coordonnées de **400 apprenants**, découvert par hasard **trois semaines** plus tard. L'IA ne corrige pas une mauvaise gestion des comptes.
3. **L'usurpation de l'identité de la chambre auprès des entreprises lui échappe** : le service n'analyse que les courriels **reçus par la chambre**. Or les faux courriels de janvier (290 € réclamés, 180 appels, au moins 30 entreprises qui ont payé) et la vague d'**avril** (**60 appels**) sont envoyés **aux entreprises**. Le premier risque pour la confiance des entreprises n'est donc pas traité.

D'autres limites sont acceptées :
- les **données** copiées chez un sous-traitant de l'ESN, **sans localisation ni durée de conservation** ;
- un modèle **entraîné sur les données de tous les clients** de l'ESN ;
- **rien n'est restitué** en fin de contrat, ce qui crée une dépendance forte ;
- un **score** de 0 à 100 qui ne suffit pas, seul, à justifier une décision ;
- la promesse de l'ESN (« l'intelligence artificielle s'en charge ») qui présente l'IA comme infaillible.

*Quatre conditions de mise en œuvre* (items 4 et 5)

| Condition | Contenu appliqué au cas |
|---|---|
| **Supervision humaine** (item 4) | aucune **suppression** de courriel ni aucun **blocage** sans examen : les courriels douteux sont mis en **quarantaine**, récupérables ; une **suspension conservatoire** d'un compte n'est admise que pour les scores les plus élevés, revue aussitôt par une personne désignée, avec une procédure de rétablissement rapide ; un **circuit des alertes** écrit (premier tri par le centre de surveillance de l'ESN, examen des alertes graves par un référent de la chambre, astreinte la nuit et le week-end, pendant lesquels ont eu lieu les incidents) ; **seuils ajustés** au vu du pilote pour réduire la part des fausses alertes |
| **Données** (item 4) | **périmètre étendu** aux vacataires, aux comptes de la plateforme de formation à distance et au portail ; **données limitées** au nécessaire (les éléments de connexion et l'en-tête des courriels plutôt que leur contenu quand ils suffisent) ; **localisation** connue et **durée de conservation** fixée par écrit ; **aucune réutilisation** des données de la chambre pour entraîner le modèle des autres clients sans son accord |
| **Réversibilité** (item 5) | **restitution**, en fin de contrat, des journaux, de l'historique des alertes et des règles propres à la chambre, dans un format exploitable, puis suppression des copies ; durée d'engagement et conditions de sortie connues avant la signature, sans analyse juridique |
| **RGPD et AI Act, en principe** (item 5) | **RGPD** : les journaux et les courriels contiennent des données personnelles des collaborateurs, des vacataires et des correspondants des entreprises ; le traitement est inscrit au **registre**, limité à la **finalité** de sécurité, les personnes en sont **informées** ; un **contrat écrit** encadre l'ESN, et la chambre donne son accord écrit sur le sous-traitant de l'ESN ; une **analyse d'impact** est conduite avant le déploiement, car il s'agit d'une surveillance systématique, innovante et à grande échelle (annexe 3.6 ; F15 § 3 et § 5). **AI Act** : approche par les risques ; la chambre, qui **utilise** le système, assure depuis le 2 février 2025 la **maîtrise de l'IA** des personnes qui examinent les alertes ; elle demande à l'ESN la **documentation** du service, sans établir elle-même son classement ; elle **limite l'usage à la sécurité** et s'interdit d'en tirer une évaluation des collaborateurs ou des vacataires, l'emploi et la gestion des personnes au travail figurant parmi les domaines à haut risque, dont les obligations ont été reportées au 2 décembre 2027 (F13 § 5) |

*Recommandation* (item 6)

Je recommande d'adopter le service comme une **aide à la détection, non comme un décideur**, et de répondre à l'ESN que l'intelligence artificielle ne « s'en charge » pas : avec 90 % de fausses alertes, un blocage automatique aurait supprimé 40 demandes d'entreprises et suspendu des comptes légitimes.
- **Avant la signature** : refus du blocage automatique et de la suppression ; conditions écrites sur les données, la localisation, la durée, la non-réutilisation et la restitution ; périmètre étendu aux vacataires et à la plateforme de formation à distance ; analyse d'impact.
- **Organisation** : premier tri des alertes par l'ESN et référent désigné à la chambre, pour que la DSI ne consacre plus deux jours par semaine aux alertes, comme le redoute M. ORDALIER ; seuils revus après trois mois.
- **Mesures sans IA, immédiates** : **double authentification** pour tous les comptes (20 % aujourd'hui), qui aurait neutralisé le mot de passe volé en février ; **sensibilisation** des collaborateurs et des vacataires ; fermeture des comptes des vacataires à la fin de leur mission ; contre l'usurpation, **information des entreprises** (alerte sur le portail, rappel que la chambre ne réclame jamais de paiement par un lien) et protection, en principe, de l'adresse d'expédition de la chambre contre l'imitation, avec un canal de signalement des faux courriels.

**Réponses tolérées**
- Corrélation des journaux rapprochée d'un service de supervision de la sécurité, ou analyse comportementale désignée par son sigle anglais, en principe, sans détail technique.
- Autres apports chiffrés : courriels imitant la chambre bloqués avant d'atteindre les collaborateurs, journaux enfin exploités.
- Recommandation de ne pas souscrire tant que les conditions sur les données et la réversibilité ne sont pas acceptées, si les mesures sans IA sont posées.
- Mention de la gouvernance de l'IA (inventaire des usages, référent, charte), sans développement.

**Erreurs fréquentes**
- *IA présentée comme infaillible*, ou blocage automatique accepté sans contrôle humain (`ET-19`).
- *IA de détection confondue avec l'IA générative* (`ET-09`), alors que l'IA générative sert ici aux fraudeurs.
- *Apports et limites récités sans les chiffres du pilote* (90 % de fausses alertes, 40 demandes bloquées, menace manquée, 36 heures contre moins d'une heure) (`JUR-T01`, `JUR-T03`).
- *Limite de périmètre oubliée* : croire que l'outil protège les entreprises contre les faux courriels envoyés en dehors de la chambre.
- *Classement détaillé du service au regard de l'AI Act* ou calendrier daté faux ; dérive vers la qualification pénale de l'usurpation ou vers le droit du travail — hors programme.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| IA de détection | apprentissage automatique, classement, analyse comportementale, corrélation, score, fausses alertes, biais, dépendance, distinction avec l'IA générative, validation humaine | F13 § 1 à § 4 ; F12 § 5 | notion de cours |
| AI Act | approche par les risques, maîtrise de l'IA, documentation, domaines à haut risque dont l'emploi, contrôle humain | `ai_act` ; `omnibus_numerique_ia` ; F13 § 5 | en vigueur, application échelonnée ; haut risque de l'annexe III au 02/12/2027 |
| RGPD | registre, finalité, minimisation, information, contrat avec les prestataires et accord sur leurs sous-traitants, analyse d'impact | `rgpd` ; F15 § 2, § 3 et § 5 | applicable depuis le 25/05/2018 |

---

### 3.4 – La politique de sécurité commune de la chambre (3,5 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.b` « Élaboration d'une politique de cybersécurité fondée sur l'analyse des risques » (démarche ; CID et traçabilité ; objectifs, périmètre, principes, organisation, mesures ; charte et sensibilisation ; mesures suivies par des indicateurs d'efficacité). Limites : aucune mise en œuvre technique ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; aucun atelier détaillé d'EBIOS Risk Manager ; aucun assujettissement à un cadre.

**Annexes mobilisées** : annexe 3.4 (documents hérités, publics non couverts, organisation, analyse des risques de novembre 2028, positions), annexe 3.6 (ISO/IEC 27001:2022, ISO/IEC 27002:2022, EBIOS Risk Manager, RGPD) et annexe 1.1 (deux sites, trois métiers, applications, ESN infogérante, publics, quatrième objectif d'« Entreprendre 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Démarche présentée : politique de sécurité du SI = document approuvé par la direction qui fixe objectifs (confidentialité, intégrité, disponibilité, traçabilité), périmètre, principes, organisation, règles et contrôle, décliné en charte et en procédures ; fondée sur l'analyse des risques : cadrage, appréciation des risques (scénarios, vraisemblance, gravité), choix et hiérarchisation des mesures, acceptation des risques résiduels par la direction, validation, diffusion, suivi et revue ; ni charte seule, ni liste d'outils | 0,5 |
| 2 | Objectifs et périmètre appliqués : disponibilité (formation, billetterie les jours de manifestation, portail), intégrité et authenticité des documents pour l'export, confidentialité des données des entreprises, des apprenants et des exposants, traçabilité ; une politique unique pour les deux sites et les trois métiers, toutes les applications, réseaux et données, et tous les publics : collaborateurs, vacataires, étudiants, apprentis, stagiaires, exposants et congressistes, entreprises utilisatrices des services en ligne, prestataires | 0,5 |
| 3 | Principes et organisation : approche par les risques, comptes nominatifs et moindre privilège, cycle de vie des comptes, cloisonnement des publics, sauvegardes protégées, exigences écrites pour les prestataires, gestion des incidents, sensibilisation, sécurité dès la conception ; directrice générale qui signe et accepte les risques résiduels, bureau informé, responsable de la sécurité à désigner et indépendant de l'exploitation, DSI, personne chargée de la protection des données distincte, directions métiers, ESN engagée par écrit, utilisateurs | 0,5 |
| 4 | Quatre mesures rattachées aux risques et assorties chacune d'un indicateur d'efficacité (par exemple : double authentification et sensibilisation pour R1 ; sauvegardes isolées et restauration essayée pour R2 ; comptes nominatifs des entreprises et carte de signature personnelle pour R3 ; fermeture des comptes en fin de mission ou séparation des réseaux des publics pour R5 ou R4) ; trois mesures justifiées valent 0,5 | 1 |
| 5 | Un indicateur précisé par sa formule, sa source, sa fréquence, sa cible et son axe | 0,5 |
| 6 | Charte et sensibilisation adaptées aux publics externes : charte unique déclinée en versions courtes (vacataires à chaque mission, apprenants à la première connexion, conditions d'usage du réseau sans fil pour les exposants et congressistes), sensibilisation adaptée à chaque public, information des entreprises sur les faux courriels ; cible de sensibilisation au lieu de 30 % | 0,5 |

**Réponse attendue**

*La démarche* (item 1)

La **politique de sécurité du système d'information** est le document de référence, **approuvé par la direction**, qui fixe :
- les **objectifs** de sécurité : confidentialité, intégrité, disponibilité et traçabilité de l'information ;
- le **périmètre**, les **principes** et l'**organisation** ;
- les **règles** et le **dispositif de contrôle**.

Elle se décline en **charte** pour les utilisateurs et en **procédures** (F12 § 1). Elle est **fondée sur l'analyse des risques** quand elle suit une démarche en cinq temps :
1. **cadrer** : missions, données et services essentiels de la chambre, publics, prestataires ;
2. **apprécier les risques** : scénarios notés en vraisemblance et en gravité, comme l'analyse de novembre 2028 inspirée de la méthode EBIOS Risk Manager ;
3. **traiter** les risques : choisir des mesures proportionnées et hiérarchisées, en s'aidant du catalogue de 93 mesures d'ISO/IEC 27002:2022 ;
4. **faire accepter** les risques résiduels par la direction, puis valider et diffuser la politique ;
5. la **suivre** par des indicateurs et la **réviser**, dans la logique d'amélioration continue d'ISO/IEC 27001:2022 (annexe 3.6), sans démarche de certification.

Ce n'est ni une **charte** seule, comme celle de Tréfanges, ni une **liste d'outils** à acheter, comme le craint M. ORDALIER, ni un document technique figé, comme celui d'Arvelonne de 2017.

*Objectifs et périmètre* (item 2)

- **Objectifs**, au service du quatrième objectif d'« Entreprendre 2031 » (sécuriser les services après la fusion) :
  - **disponibilité** de la gestion de la formation, de la billetterie les jours de manifestation et du portail ;
  - **intégrité** et authenticité des documents pour l'export signés par la chambre et des factures ;
  - **confidentialité** des données des entreprises, des apprenants, des exposants et des visiteurs ;
  - **traçabilité** de qui dépose, qui signe, qui accède.
- **Périmètre** : **une seule politique**, qui remplace les deux documents hérités. Elle couvre :
  - les deux sites et les trois métiers ;
  - toutes les applications (relation avec les entreprises, gestion de la formation, portail et service des documents pour l'export, plateforme de formation à distance, billetterie, progiciel commun), les réseaux, sans fil compris, les postes et les données ;
  - **tous les publics** : 480 collaborateurs permanents, **260 vacataires**, **1 100 étudiants, 1 400 apprentis et 6 000 stagiaires** par an, **exposants et congressistes** des 120 manifestations, entreprises utilisatrices des services en ligne ;
  - les **prestataires** : l'ESN infogérante, les éditeurs, la société d'archivage.

*Principes et organisation* (item 3)

**Principes** :
- approche par les risques ;
- **comptes nominatifs** et **moindre privilège**, sans compte ni carte partagés ;
- **cycle de vie des comptes** : ouverture et fermeture liées à l'arrivée et au départ, y compris pour les vacataires et les stagiaires ;
- **cloisonnement** des publics : les visiteurs ne partagent pas le réseau des équipes, en principe ;
- **sauvegardes protégées** et restauration éprouvée ;
- **exigences de sécurité écrites** pour chaque prestataire ;
- **signalement et gestion des incidents** selon une procédure commune ;
- **sensibilisation** de tous les publics ;
- sécurité et protection des données dès la conception des projets (F15 § 4).

**Organisation** :

| Acteur | Rôle |
|---|---|
| Directrice générale, Mme VALMESSAC | signe la politique, la présente au bureau, arbitre les moyens et accepte les risques résiduels |
| Bureau | est informé chaque année de l'état de la sécurité |
| Directeur (directrice) de la performance et du numérique | porte la politique et en suit les indicateurs |
| Responsable de la sécurité du SI, **à désigner** | pilote l'analyse des risques, les incidents et la sensibilisation ; rattaché(e) au directeur (à la directrice) de la performance et du numérique, et indépendant(e) de l'exploitation confiée à l'ESN ; poste à temps plein ou partagé, mais réel, au lieu de 20 % d'un ingénieur |
| DSI, M. ORDALIER | applique la politique dans les projets, les accès et les relations avec l'ESN |
| Personne chargée de la protection des données, Mme TESSERVAL | veille aux données personnelles (registre, analyses d'impact) ; rôle distinct de celui du responsable de la sécurité |
| Directions métiers (appui aux entreprises, formation, parc) | propriétaires de leurs applications et responsables des comptes de leurs publics |
| ESN infogérante | applique les exigences de sécurité de la chambre, écrites, et rend compte |
| Utilisateurs | respectent la charte et signalent tout incident |

*Quatre mesures et leurs indicateurs d'efficacité* (items 4 et 5)

| Risque (niveau) | Mesure | Indicateur d'efficacité |
|---|---|---|
| R1 – Prise de contrôle de comptes par hameçonnage (élevé) | **double authentification** pour tous les comptes de messagerie et du portail, collaborateurs et vacataires compris ; sensibilisation annuelle à l'hameçonnage | part des comptes protégés par double authentification (20 % en 2028) |
| R2 – Rançongiciel sur les applications hébergées (élevé) | **sauvegardes isolées** du réseau des salles d'hébergement, dont une copie hors ligne ; **exercice de restauration** des applications critiques chaque semestre, avec l'ESN | part des exercices de restauration réussis dans le délai fixé (aucun exercice depuis 2021) |
| R3 – Accès frauduleux au service des documents pour l'export (élevé) | **comptes nominatifs** des salariés des entreprises, gérés par un référent de chaque entreprise, avec double authentification ; **carte de signature personnelle** pour chaque agent | part des demandes déposées par un compte nominatif (480 entreprises sur 1 200 partagent un identifiant) |
| R5 – Comptes non fermés sur la plateforme de formation à distance (moyen) | **fermeture automatique** des comptes à la fin de chaque mission ou formation, à partir des listes des directions ; revue trimestrielle des comptes ouverts | nombre de comptes d'anciens vacataires et stagiaires encore actifs (900 en 2028) |

Une copie qui choisit **R4** à la place de R5 est acceptée : réseau sans fil des visiteurs **séparé** de celui des équipes du parc, codes d'accès propres à chaque manifestation, en principe ; indicateur : part des manifestations dont les exposants et congressistes disposent d'un accès séparé.

L'indicateur détaillé attendu (item 5) peut être l'un des quatre suivants :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des comptes protégés par double authentification | nombre de comptes de messagerie et du portail, collaborateurs et vacataires compris, protégés par double authentification / nombre total de ces comptes × 100 | inventaire des comptes tenu par la DSI avec l'ESN infogérante | mensuelle | 100 % à la fin de 2029, contre 20 % en 2028 | processus |
| Part des exercices de restauration réussis | nombre d'exercices de restauration d'une application critique réussis dans le délai fixé / nombre d'exercices prévus × 100 | comptes rendus des exercices conduits par la DSI et l'ESN infogérante | semestrielle | 100 % dès 2030 | processus |
| Part des demandes de documents pour l'export déposées par un compte nominatif | nombre de demandes déposées par un compte nominatif protégé par double authentification / nombre total de demandes déposées × 100 | journal du service en ligne des documents pour l'export | trimestrielle | 100 % à la fin de 2030 | client |
| Nombre de comptes d'anciens vacataires et stagiaires encore actifs | nombre de comptes de la plateforme de formation à distance encore ouverts plus de 30 jours après la fin de la mission ou de la formation | revue trimestrielle des comptes par la DSI et la direction de la formation | trimestrielle | 0 à la fin de 2029, contre 900 en 2028 | processus |

*Charte et sensibilisation adaptées aux publics externes* (item 6)

- **Une charte unique**, déclinée en versions courtes selon les publics :
  - pour les **collaborateurs**, la charte complète, signée à l'arrivée ;
  - pour les **vacataires**, une version courte acceptée avant l'ouverture du compte, à chaque mission (usage de la messagerie et de la plateforme, données des apprenants, fin de l'accès en fin de mission) ;
  - pour les **étudiants, apprentis et stagiaires**, des règles d'usage acceptées à la première connexion à la plateforme et rappelées dans le livret d'accueil ;
  - pour les **exposants et congressistes**, des **conditions d'usage du réseau sans fil** acceptées à la connexion, avec un accès propre à chaque manifestation, au lieu d'un mot de passe unique affiché dans les halls.
- **Une sensibilisation adaptée** :
  - pour les collaborateurs et les vacataires, un module court et annuel (hameçonnage, mots de passe, signalement), obligatoire avant toute ouverture de compte de vacataire, avec une cible de **90 %** au lieu de **30 %** ;
  - pour les apprenants, une séance d'accueil ;
  - pour les exposants, des messages dans les halls ;
  - pour les **entreprises**, une information régulière : la chambre ne réclame jamais de paiement par un lien, et voici comment reconnaître et signaler un faux courriel.

**Réponses tolérées**
- Politique présentée selon une autre trame, si les objectifs, le périmètre avec les publics, les principes, l'organisation, les quatre mesures et la charte y figurent.
- Autres mesures justifiées et rattachées à un risque : procédure commune de gestion des incidents, exigences de sécurité écrites pour l'ESN, seconde liaison pour Tréfanges (R6), si le choix d'un risque faible est justifié.
- Responsable de la sécurité rattaché à la directrice générale, ou mutualisé avec d'autres organisations, s'il reste indépendant de l'exploitation.
- Indicateurs différents, s'ils mesurent l'efficacité de la mesure et non sa seule réalisation : nombre de comptes compromis par hameçonnage dans l'année, délai moyen de fermeture d'un compte après la fin d'une mission.

**Erreurs fréquentes**
- *Politique de sécurité réduite à une charte ou à une liste d'outils techniques* (`ET-27`, `ET-01`).
- *Périmètre limité aux collaborateurs permanents*, publics externes oubliés alors qu'ils sont au cœur du risque (`JUR-T08`).
- *Confusion entre norme, guide, méthode et solution* : ISO/IEC 27001 est une norme d'exigences, ISO/IEC 27002 un guide de mesures, EBIOS Risk Manager une méthode (`JUR-S06`).
- *Objectifs CID oubliés* ou réduits à la confidentialité (`JUR-S01`).
- *Responsable de la sécurité confié à l'ESN* ou confondu avec la personne chargée de la protection des données (`ET-15`, `ET-29`).
- *Mesures techniques détaillées* (paramétrage, architecture, test technique de sécurité) ou *démarche de certification* — hors programme (`JUR-T12`).
- *Indicateur de réalisation* (« politique rédigée ») à la place d'un indicateur d'efficacité, ou indicateur incomplet (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Politique de sécurité du SI | CID et traçabilité, objectifs, périmètre, principes, organisation, charte ; acteurs et responsable de la sécurité | F12 § 1 | notion de cours |
| ISO/IEC 27001:2022 | appréciation et traitement des risques, engagement de la direction, amélioration continue, en principe, sans certification | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO/IEC 27002:2022 | guide de mise en œuvre des 93 mesures, en quatre thèmes | `iso_27002_2022` ; F12 § 2 | en vigueur |
| EBIOS Risk Manager | méthode d'appréciation des risques numériques, écosystème, citée sans ateliers détaillés | `ebios_rm_1_5` ; F12 § 2 | en vigueur (version 1.5, 2024) |
| Identités, sauvegardes, indicateurs d'efficacité | double authentification, cycle de vie des comptes, restauration éprouvée, indicateurs associés aux mesures | F12 § 3 et § 4 | notion de cours |
| RGPD | protection des données dès la conception, rôle de la personne chargée de la protection des données | `rgpd` ; F15 § 1 et § 4 | applicable depuis le 25/05/2018 |

---

### 3.5 – La plateforme de données de durabilité des PME (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.b` « Cadres réglementaires : CSRD (Corporate Sustainability Reporting Directive), ESRS (European Sustainability Reporting Standards) » (exigences de collecte, de traçabilité et de fiabilité des données de durabilité ; rôle du SI et de la DSI ; statut des groupes clients fourni par l'énoncé ; norme volontaire et plafond d'information dans la chaîne de valeur). Limites : aucun calcul d'émissions ; aucun code d'exigence ni aucun point de données des ESRS ; aucun assujettissement à déterminer ; aucune vérification de l'état de durabilité ; aucun chiffrage du projet.

**Annexes mobilisées** : annexe 3.5 (demande des groupes P, Q et R, enquête auprès de 200 PME, témoignages, projet de la direction de l'appui aux entreprises), annexe 3.6 (CSRD, ESRS, VSME, RGPD) et annexe 1.1 (46 000 entreprises du territoire, appui aux entreprises, troisième objectif d'« Entreprendre 2031 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| 1 | Exigences présentées : l'état de durabilité des groupes, fondé sur la double matérialité et couvrant la chaîne de valeur, s'appuie sur des données de leurs fournisseurs qui doivent être complètes, exactes, comparables (définitions, période, périmètre), traçables jusqu'à leur source et vérifiables ; le SI les collecte à la source, sur des définitions communes, les contrôle, les horodate et les conserve ; la DSI est architecte de la collecte et garante de la qualité et de la traçabilité, la responsabilité des données restant au métier | 0,5 |
| 2 | Données et preuves : grille commune unique, définitions, unités, période, périmètre, méthode (mesure ou estimation), saisie unique réutilisée pour les trois groupes ; justificatif rattaché à chaque donnée chiffrée, estimation signalée avec sa méthode, durée de conservation fixée | 0,5 |
| 3 | Contrôles et traçabilité : contrôles automatiques à la saisie (complétude, unités, vraisemblance, écart avec l'année précédente à justifier, justificatif manquant) ; la chambre contrôle la présence et la cohérence, elle ne « garantit » pas les chiffres et ne vérifie pas d'état de durabilité, la PME restant responsable ; auteur, date et version de chaque donnée, correction par nouvelle version motivée, groupes qui l'ont consultée avertis, journal des consultations | 0,5 |
| 4 | Accès des groupes clients : accès décidé par la PME, groupe par groupe et donnée par donnée, révocable ; un groupe ne voit que ses fournisseurs qui l'ont autorisé, aucun concurrent n'accède aux données d'une PME ; comptes nominatifs et double authentification ; RGPD pour les comptes des utilisateurs ; aucun autre usage des données par la chambre sans accord | 0,5 |
| 5 | Place de la norme volontaire VSME : base de la grille commune, langage reconnu par les groupes, application volontaire par des PME hors du champ de la directive ; plafond d'information : les groupes ne peuvent exiger de PME de 1 000 salariés au plus d'autres informations que celles de la norme, d'où la réponse au chaudronnier (les questions au-delà sont facultatives) ; ni ESRS, ni état de durabilité de la chambre ou des PME | 0,5 |
| 6 | Deux indicateurs complets (formule, source, fréquence, cible, axe) qui portent sur la plateforme ; 0,5 par indicateur complet | 1 |

Une exigence générique, sans lien avec un constat de l'annexe 3.5, vaut au plus la moitié de l'item de son domaine ; un indicateur auquel manque l'un des cinq éléments ne compte pas.

**Réponse attendue**

*Exigences de collecte, de traçabilité et de fiabilité, et rôle du SI et de la DSI* (item 1)

Les groupes P, Q et R publient un **état de durabilité** conforme aux ESRS, fondé sur la **double matérialité** et couvrant leur **chaîne de valeur** (annexe 3.6 ; fiche commune § 1). Ils ont donc besoin de données de leurs fournisseurs qui soient :
- **complètes** et **exactes** ;
- **comparables** : même définition, même période, même périmètre ;
- **traçables** jusqu'à leur source (qui, quand, à partir de quel justificatif, mesurée ou estimée) ;
- **vérifiables**, puisque leur état de durabilité fait l'objet d'une vérification.

Le **système d'information** collecte les données **à la source** plutôt que par ressaisie, sur un **référentiel de définitions** commun ; il les **contrôle**, les **horodate**, garde leurs **versions** et leurs justificatifs, et en **protège l'accès**. La **DSI** est l'**architecte de la collecte** et la **garante de la qualité et de la traçabilité** des données (F14 § 2) : ici, la DSI de la chambre conçoit ou fait concevoir la plateforme. La **responsabilité des données** reste au métier : la direction de l'appui aux entreprises porte le projet, et chaque PME répond de ses propres chiffres. La situation actuelle est l'inverse de ces exigences : **80 %** des PME répondent sur **tableur**, **60 %** des données sont des **estimations sans justificatif**, **35 %** des PME ont donné des chiffres différents à deux groupes.

*Les exigences de la plateforme* (items 2 à 4)

| Domaine | Exigence | Constat de l'annexe 3.5 auquel elle répond |
|---|---|---|
| **Données** (item 2) | **une grille commune unique**, fondée sur la norme volontaire VSME, avec pour chaque donnée sa **définition**, son **unité**, sa **période** (l'exercice), son **périmètre** et sa **méthode** (mesurée ou estimée) ; **saisie une seule fois par an**, puis réutilisée pour les trois groupes grâce à une table de correspondance avec leurs questionnaires | trois questionnaires (120, 80 et 150 questions) aux définitions et aux dates différentes ; consommation d'énergie de 2028 différente dans les trois questionnaires ; 6 jours par an et par PME |
| **Preuves** (item 2) | **justificatif rattaché** à chaque donnée chiffrée (factures d'énergie, registres, attestations) ; à défaut, **estimation signalée** comme telle avec sa méthode ; justificatifs conservés pendant une durée fixée | 60 % des données estimées sans justificatif ; 15 PME refusées par le groupe Q ; « une estimation sans justificatif ne nous sert à rien » |
| **Contrôles** (item 3) | **contrôles automatiques à la saisie** : complétude, unités, plages de vraisemblance, cohérence entre données, écart important avec l'année précédente à commenter, alerte si le justificatif manque ; la chambre contrôle la **présence** et la **cohérence**, mais ne « garantit » pas les chiffres : la PME en reste responsable, et la vérification de l'état de durabilité reste l'affaire des groupes et de leur vérificateur, qui peuvent consulter les justificatifs autorisés | chiffres différents d'un client à l'autre (35 % des PME) ; souhait des groupes que la chambre « garantisse » les chiffres |
| **Traçabilité** (item 3) | pour chaque donnée, **auteur, date et version** ; toute correction crée une **nouvelle version motivée**, sans effacer l'ancienne ; les groupes qui avaient consulté la donnée sont **avertis** ; **journal des consultations** | question ouverte : « que faire quand une PME corrige une donnée déjà consultée » ; besoin du groupe P de « montrer d'où viennent les chiffres » |
| **Accès des groupes clients** (item 4) | **la PME décide** quels groupes accèdent, à quelles données, pour quelle durée, et peut **retirer** son accord ; un groupe ne voit que les fournisseurs qui l'y ont autorisé ; **aucun concurrent** n'accède aux données d'une PME ; comptes nominatifs avec double authentification ; données des utilisateurs protégées par le RGPD (finalité, durée, sécurité) ; **aucun autre usage** des données par la chambre (par exemple des études du tissu économique) sans l'accord des PME | crainte du chaudronnier que ses concurrents voient ses chiffres ; données qui appartiennent à la PME |

*La place de la norme volontaire VSME* (item 5)

- La **norme volontaire VSME** est la **base de la grille commune** : c'est un langage reconnu, que des PME qui ne sont pas tenues de publier un état de durabilité peuvent appliquer volontairement pour répondre à leurs clients (annexe 3.6). La plateforme aide les PME à la renseigner ; elle n'en fait pas un état de durabilité au sens de la directive.
- Le **plafond d'information dans la chaîne de valeur** donne aux PME un argument : les groupes, qui publient un état de durabilité, ne peuvent exiger d'une entreprise de leur chaîne de valeur de **1 000 salariés au plus** d'autres informations que celles prévues par la norme volontaire, et l'entreprise ainsi protégée peut refuser de communiquer davantage. Réponse au chaudronnier de **120 salariés** : il **n'est pas tenu** de répondre aux questions du groupe R qui vont au-delà de la norme volontaire au titre de son état de durabilité ; la plateforme lui fournit l'ensemble prévu par la norme, et il reste libre de transmettre davantage.
- La norme volontaire n'est **pas les ESRS**, que seuls les groupes appliquent ; la chambre **ne publie aucun état de durabilité**, et aucun assujettissement n'est à déterminer.

*Deux indicateurs de suivi de la plateforme* (item 6)

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des données de la grille appuyées par un justificatif | nombre de données chiffrées saisies avec un justificatif déposé / nombre total de données chiffrées saisies × 100 | journal des saisies de la plateforme | annuelle, à la clôture de chaque campagne de saisie | 80 % en 2031, contre au plus 40 % selon l'enquête de 2029 | gouvernance |
| Part des questionnaires des groupes remplis à partir de la plateforme | nombre de questionnaires des groupes P, Q et R reçus par les PME inscrites et remplis à partir des données de la plateforme / nombre total de questionnaires de ces groupes reçus par les PME inscrites × 100 | journal des accès des groupes à la plateforme et déclaration annuelle des PME inscrites | annuelle | 90 % en 2031 | client |

**Réponses tolérées**
- Autres exigences justifiées par l'annexe : assistance aux PME pour la première saisie, modèles de justificatifs, export dans le format de chaque groupe.
- Autres indicateurs complets : temps moyen consacré par une PME inscrite aux questionnaires de ses clients (6 jours en 2029, cible de 2 jours en 2031, axe client) ; part des PME inscrites dont les données transmises à deux groupes sont identiques (cible 100 %, axe gouvernance) ; nombre de PME inscrites (300 en 2030, 800 en 2031).
- Axe environnement ou social retenu pour un indicateur, s'il est justifié par l'objet des données.
- Plafond présenté sans le chiffre de 1 000 salariés, si son principe est juste.

**Erreurs fréquentes**
- *Assujettissement de la chambre ou des PME calculé*, ou chambre présentée comme publiant un état de durabilité, contre la position « ne pas faire calculer l'assujettissement » (fiche commune CSRD § 5).
- *Codes d'exigences ou points de données des ESRS* cités, ou calcul d'émissions proposé — non attendus.
- *Rôle de la chambre confondu avec celui du vérificateur* de l'état de durabilité : elle contrôle la cohérence, elle ne « garantit » ni ne vérifie (`ET-17`).
- *Norme volontaire VSME confondue avec les ESRS*, ou présentée comme obligatoire pour les PME.
- *Exigences génériques* sans lien avec les constats de l'annexe, ou accès des groupes ouvert sans l'accord de la PME (`JUR-T01`).
- *Indicateur incomplet* (sans formule, source, fréquence, cible ou axe) ou portant sur le SI de la chambre plutôt que sur la plateforme (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| CSRD | état de durabilité des groupes clients, double matérialité, chaîne de valeur ; champ fourni par l'énoncé, assujettissement non déterminé | `csrd` ; `csrd_omnibus` ; fiche commune § 1, § 3 et § 5 | en vigueur ; directive (UE) 2026/470 non transposée en France au 31/12/2026 |
| ESRS révisées | normes transversales et thématiques, sans codes d'exigences | `esrs_2026` ; fiche commune § 2 et § 5 | exercices ouverts à compter du 01/01/2027, option pour 2026 |
| Norme volontaire VSME | norme volontaire pour les entreprises non tenues de publier, plafond d'information dans la chaîne de valeur | `vsme` ; fiche commune § 2 | en vigueur |
| Données de durabilité et SI | DSI architecte de la collecte et garante de la qualité et de la traçabilité | F14 § 2 | notion de cours |
| RGPD | comptes des utilisateurs de la plateforme : finalité, durée, sécurité | `rgpd` ; F15 § 4 | applicable depuis le 25/05/2018 |
