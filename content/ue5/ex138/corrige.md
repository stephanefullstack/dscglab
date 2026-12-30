# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 138 — Dossier 3 (15 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F10 audit et fiabilisation (§ 1.1 et § 1.2, définition et démarche de l'audit du SI, livrables ; § 2, contrôles généraux et applicatifs, COSO en appui ; § 3.1, § 3.2 et § 3.5, séparation des tâches, piste d'audit, fiabilité de la chaîne décisionnelle ; § 7, pièges), F11 registres distribués et cryptoactifs (§ 1, principes ; § 2, usages, dont l'horodatage, grille d'opportunité et limites ; § 3.1 et § 3.2, ce que MiCA régit, jetons de monnaie électronique ; § 3.4, ISO 22739 et eIDAS 2 ; § 6, pièges), F12 sécurité et résilience (§ 2, référentiels ; § 3, gestion des identités et des accès, authentification à plusieurs facteurs ; § 4, plans de continuité et de reprise, durée maximale d'interruption et perte de données admissibles, ISO 22301), F14 numérique responsable (§ 1, empreinte et cycle de vie ; § 2, RGESN ; § 4, indicateurs, scopes, durée de vie ; § 5, informatique en nuage), F15 RGPD opérationnel (principes), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifiés le 25/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par item est une proposition. Les réponses attendues sont volontairement complètes et dépassent ce qu'une copie peut écrire en 68 minutes : chaque item est acquis dès que son contenu essentiel est présent et appliqué au cas.

| Question | Compétence visée | Points |
|---|---|---|
| 3.1 L'audit de la chaîne de publication des mises à jour | `3.2.b` Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes | 2 |
| 3.2 L'horodatage des créations et le paiement en jetons | `3.3.a` Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations | 1,5 |
| 3.3 La fiabilité des revenus et des indicateurs | `4.1.e` Fiabilisation des systèmes d'information comptables et décisionnels | 4 |
| 3.4 Les accès et la continuité de la production et des jeux | `4.2.d` Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) | 4 |
| 3.5 La mesure de l'empreinte environnementale du système d'information | `4.3.e` Outils et indicateurs de mesure de l'impact environnemental des SI | 3,5 |
| **Dossier 3 – Auditer, fiabiliser et sécuriser le système d'information et en mesurer l'empreinte** |  | **15** |

Répartition indicative : connaissances (méthodologie d'audit du SI, registres distribués et cadre de MiCA, d'eIDAS 2 et d'ISO 22739, enjeux de la fiabilité d'un SI comptable et décisionnel, gestion des identités et des accès, plans de continuité et de reprise, outils et indicateurs de mesure : items 3.1 a-1, 3.2 a-3 en partie, 3.3 a-1, 3.4 a-1 et a-5, 3.5 a-1, chacun en partie appliqué au cas) environ 3,5 points ; analyse des annexes et recommandations environ 11,5 points, soit environ 77 %. Durée conseillée : 15 points × 4,5 minutes, soit environ 68 minutes (1 h 08).

---

### 3.1 – L'audit de la chaîne de publication des mises à jour (2 points)

**Référence au programme**
- §3.2 – Auditer, contrôler et évaluer la performance et la conformité des systèmes d'information : `3.2.b` « Méthodologies d'audit SI : cartographie des processus, évaluation des risques, contrôles internes ». Limites : aucun constat à rédiger, aucune lettre de mission ; aucune norme d'audit, aucun audit légal, aucune écriture ; aucun test technique ; le contrat de l'ESN de tests n'est pas traité.

**Annexes mobilisées** : annexe 3.1 (procédure de 2026, entretien de M. FERNAGUET, trois incidents, demande de la présidente, échelle du cabinet), annexe 3.6 (COBIT 2019, COSO 2013) et annexe 1.1 (*Castelmire*, son extension et *Thalvorn* ; quatre boutiques numériques et magasins de consoles ; serveurs du jeu multijoueur chez un fournisseur d'informatique en nuage ; objectif 1 de « Cap 2032 »).

**Barème indicatif (2 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Méthodologie d'audit du SI présentée par étapes (cadrage, prise de connaissance et cartographie des processus, évaluation des risques, identification puis évaluation des contrôles attendus et existants, restitution, suivi), avec un référentiel utilisé comme grille (COBIT 2019, COSO) et appliquée à la demande de la présidente | 0,5 |
| a-2 | Cartographie sommaire du processus : sept étapes, acteurs prévus et réels, outils, contrôles prévus par la procédure et contournements relevés | 0,5 |
| a-3 | Trois risques formulés comme des événements, rattachés aux incidents de 2028 et évalués selon l'échelle du cabinet (probabilité, impact, risque majeur ou modéré), avec justification | 0,5 |
| a-4 | Trois contrôles internes rattachés aux risques, dont la séparation des tâches entre compilation, approbation et publication, avec un circuit d'urgence encadré | 0,5 |

**Réponse attendue**

**Méthodologie** (a-1). L'audit du SI est un examen indépendant et méthodique qui apprécie, au regard d'un référentiel, la maîtrise d'un processus ou d'une partie du SI, à partir de preuves, et débouche sur des recommandations hiérarchisées (F10 § 1.1). Sa démarche suit plusieurs étapes (F10 § 1.2) :

| Étape | Contenu | Application à la chaîne de publication |
|---|---|---|
| Cadrage | mandant, objectifs, périmètre, référentiel, équipe, calendrier | mandat de la présidente ; périmètre : les sept étapes de la procédure de 2026, pour les quatre boutiques et magasins de consoles et les serveurs de *Thalvorn*, mises à jour de contenu et correctifs de 2028 ; grilles : objectifs de COBIT 2019 relatifs aux changements et aux accès, composantes du COSO (évaluation des risques, activités de contrôle, pilotage) ; équipe : le directeur (la directrice) des opérations et le cabinet ; restitution au comité de direction du lundi 4 juin 2029 |
| Prise de connaissance et cartographie des processus | entretiens, documents, description du processus réel et de ses écarts à la procédure | lecture de la procédure de 2026, entretiens (M. FERNAGUET, M. MERSANDIER, testeurs, ESN de tests), fiches de publication de 2028, droits sur les portails |
| Évaluation des risques | identification des événements redoutés, probabilité et impact, hiérarchisation | échelle du cabinet (annexe 3.1) ; risques majeurs audités en priorité |
| Contrôles internes | contrôles attendus face à chaque risque, puis contrôles existants : conception, puis application effective, vérifiée sur un échantillon | les 26 publications de 2028 : fiche signée ou non, tests faits ou non, personne qui a publié |
| Restitution et suivi | constats validés avec les audités, recommandations hiérarchisées, plan d'action et suivi | présentation au comité de direction ; suivi avant la première mise à jour toutes les six semaines, en 2030 |

**Cartographie sommaire** (a-2) :

| Étape | Acteur prévu | Acteur réel en 2028 | Outil | Contrôle prévu | Constat |
|---|---|---|---|---|---|
| 1. Validation du code | développeurs | développeurs | dépôt du code | relecture par un second développeur | contrôle appliqué ; aucune liste des modifications des correctifs |
| 2. Compilation | responsable des publications | M. FERNAGUET | ferme de calcul | — | seule la dernière version est conservée ; aucun marquage connu ne distingue une version de test d'une version candidate |
| 3. Tests internes | testeurs salariés | testeurs salariés | tableau de suivi des défauts | défauts bloquants enregistrés | réduits à une demi-journée pour les correctifs urgents |
| 4. Tests externalisés | ESN de tests | ESN de tests, sauf correctifs urgents | espace d'échange | rapport des défauts | contournés pour 15 correctifs sur 22 |
| 5. Approbation | directeur technique | M. FERNAGUET pour les correctifs urgents | fiche de publication (tableur) | signature si aucun défaut bloquant | 15 correctifs sans signature ; 9 publications sur 26 sans fiche ; « urgent » non défini |
| 6. Envoi aux boutiques et magasins de consoles | responsable des publications | M. FERNAGUET ou deux développeurs | portails | contrôle de conformité par les fabricants de consoles | trois personnes administrateurs ; aucune vérification que la version envoyée est celle qui a été approuvée |
| 7. Mise en ligne sur les serveurs | responsable des publications | M. FERNAGUET | console d'administration du fournisseur | date d'activation | retour à la version précédente prévu, mais ni décrit ni préparé |

Le processus cumule entre les mains d'une même personne la compilation, l'approbation et la publication pour la majorité des correctifs : le contrôle central prévu par la procédure (l'approbation par le directeur technique) est contourné, sans trace.

**Trois risques évalués** (a-3) :

| Risque (événement redouté) | Incident de 2028 | Probabilité | Impact | Évaluation |
|---|---|---|---|---|
| R1. Publication d'une version non testée ou non approuvée, qui dégrade le jeu | vendredi 22 septembre 2028 : classement de 40 000 joueurs remis à zéro, deux jours, environ 3 000 demandes | forte : 15 correctifs sur 22 sans signature ni tests externalisés | important : joueurs et abonnés touchés, assistance saturée | majeur |
| R2. Publication d'une version erronée (version de test, mauvais jeu, mauvaise plateforme) | mardi 17 octobre 2028 : version de test de *Castelmire* en ligne six heures, environ 12 000 téléchargements, commandes de triche diffusées | moyenne : un cas en 2028, mais aucun contrôle de l'identité de la version et trois personnes habilitées à envoyer | grave : image du studio, triche, et pour *Ombrelune*, divulgation possible d'un jeu non publié | majeur |
| R3. Impossibilité de revenir à la version précédente après un échec | jeudi 7 décembre 2028 : quatre jours de jeu bloqué au lancement pour certains joueurs, environ 1 500 avis négatifs | moyenne : seule la dernière version est conservée et le retour arrière n'est ni décrit ni préparé | grave : jeu inutilisable plusieurs jours, avis durables sur les boutiques | majeur |

Les trois risques sont majeurs ; avec une mise à jour de contenu par jeu toutes les six semaines à partir de 2030, leur probabilité augmentera si rien ne change. Le manque de traçabilité (9 publications sans fiche, contenu des correctifs inconnu) aggrave les trois.

**Trois contrôles internes attendus** (a-4) :
1. **Séparation des tâches** (R1) : la personne qui compile ne peut pas approuver ; l'approbation est donnée par le directeur technique ou par un suppléant nommé, jamais par le responsable des publications ; les droits de publication sur les portails et sur la console des serveurs sont réservés à deux personnes nommées, distinctes de celles qui compilent, sur des comptes nominatifs. Un **circuit d'urgence** écrit définit le correctif urgent (critères), impose des tests minimaux et une approbation à deux personnes, par exemple le directeur technique ou son suppléant joint à distance, et prévoit une revue a posteriori de chaque correctif urgent. C'est un contrôle préventif.
2. **Contrôle de l'identité de la version** (R2) : chaque version compilée reçoit un numéro unique, une empreinte et un marquage « test » ou « candidate » ; la fiche de publication, tenue dans un outil et non dans un tableur, enregistre le numéro approuvé ; avant l'envoi, une seconde personne vérifie que la version déposée sur le portail est celle de la fiche ; les versions de test ne peuvent pas être déposées sur les portails. Contrôle préventif, complété par une revue mensuelle des publications (contrôle détectif).
3. **Conservation des versions et retour arrière préparé** (R3) : chaque version publiée et ses données sont archivées ; la fiche de publication indique la version de retour, la procédure de retour arrière et le critère de déclenchement ; le retour arrière est essayé avant chaque mise à jour de contenu ; une publication sans fiche complète est refusée.

Ces contrôles relèvent des activités de contrôle et des contrôles généraux sur la technologie du COSO, et de la gestion des changements dans COBIT 2019 ; leur application effective sera vérifiée sur les publications de 2029.

**Réponses tolérées**
- Autres risques appuyés sur l'annexe : publication sans traçabilité (fiche absente, contenu des correctifs inconnu), droits d'administration excessifs sur les portails, dépendance à une seule personne pendant ses congés.
- Autre évaluation d'un risque (par exemple R2 jugé modéré parce qu'un seul cas est connu), si elle applique l'échelle du cabinet et la justifie.
- Méthodologie présentée sous une autre forme (schéma, Gantt), si la cartographie, l'évaluation des risques et les contrôles y figurent.
- Autre contrôle de séparation des tâches, si la compilation, l'approbation et la publication ne sont plus cumulées.

**Erreurs fréquentes**
- *Méthodologie incomplète* : périmètre, étapes ou livrables oubliés (`JUR-A01`).
- *Audit du SI confondu avec l'audit légal des comptes* (`ET-34`).
- *Risques génériques* (« risque informatique ») non rattachés aux incidents ou non évalués (`JUR-T01`).
- *Séparation des tâches réduite à « faire valider par quelqu'un »* sans dire qui fait quoi, ni traiter le cas des correctifs urgents (`JUR-T03`).
- *Constats rédigés* ou négociation avec l'ESN de tests développée à la place de la méthodologie (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Audit du SI | définition, démarche, livrables | F10 § 1.1 et § 1.2 | notion de cours |
| Contrôle interne du SI | contrôles généraux et applicatifs, préventifs et détectifs, séparation des tâches | F10 § 2 et § 3.1 | notion de cours |
| COBIT 2019 | grille de gouvernance et de management | `cobit_2019` ; F10 § 2 | en vigueur |
| COSO 2013 | cinq composantes, dix-sept principes, activités de contrôle | `coso_2013` ; F10 § 2 | en vigueur |

---

### 3.2 – L'horodatage des créations et le paiement en jetons (1,5 point)

**Référence au programme**
- §3.3 – Appréhender les usages et les enjeux des technologies de la blockchain et des cryptoactifs : `3.3.a` « Évaluer les opportunités, les risques et le cadre réglementaire associés à la mise en œuvre de solutions fondées sur la blockchain et les cryptoactifs dans les organisations ». Limites : aucun développement ; aucune fiscalité ; aucune écriture ; MiCA, eIDAS 2 et ISO 22739 en principe, sans analyse juridique, notamment de la valeur probante d'un horodatage ou des droits sur les créations.

**Annexes mobilisées** : annexe 3.2 (faits, note d'ORMÉLIDE, questions du comité de direction), annexe 3.6 (MiCA, eIDAS 2, ISO 22739:2024, RGPD) et annexe 1.1 (une soixantaine d'indépendants ; objectif 4 de « Cap 2032 » : sécuriser les créations du studio ; *Ombrelune*, en production).

**Barème indicatif (1,5 pt)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Horodatage : une opportunité (preuve d'existence et d'intégrité à une date, indépendante d'un administrateur interne) et deux risques appuyés sur l'annexe (divulgation par le registre public du nom des fichiers et des projets ; preuve limitée, qui ne dit rien de l'auteur ni des droits, et dépend de la conservation du fichier d'origine et d'une jeune entreprise) | 0,5 |
| a-2 | Paiement en jetons : une opportunité (rapidité, frais de BRUMELOR réduits d'environ 36 k€ à 3,6 k€) et deux risques appuyés sur l'annexe (prestataire non encore agréé ; frais, clés et risques reportés sur les indépendants) | 0,5 |
| a-3 | Cadre : jetons de monnaie électronique régis par MiCA (émetteur agréé, prestataire agréé), horodatage parmi les services de confiance d'eIDAS 2, ISO 22739 simple vocabulaire ; blockchain distinguée d'une base de données partagée ; recommandation argumentée pour chaque proposition | 0,5 |

**Réponse attendue**

Un **registre distribué** est répliqué entre de nombreux nœuds et mis à jour par consensus ; dans une blockchain, chaque bloc contient l'empreinte du précédent, si bien qu'une inscription passée ne peut pratiquement plus être modifiée. À la question de M. CHAVERLOT, on répond qu'il ne s'agit pas d'une base de données partagée, qu'un administrateur peut modifier : l'intérêt d'une blockchain publique est justement de fournir un témoin que ni BRUMELOR ni ORMÉLIDE ne contrôlent (F11 § 1). L'horodatage d'empreintes est un usage reconnu de « certification » (F11 § 2.1) : un seul acteur écrit, mais il cherche une preuve opposable à des tiers sans avoir à leur demander de lui faire confiance, ce que la date d'un fichier modifiable par un administrateur ne procure pas.

**Proposition 1 – Horodater les créations** (a-1) :
- *Opportunité* : une preuve que tel fichier existait, à l'identique, à telle date, indépendante des administrateurs du dépôt, sans divulguer le fichier lui-même (seule son empreinte est inscrite) ; elle répond à la difficulté rencontrée en 2028 avec le thème musical de *Castelmire* et à l'objectif « sécuriser les créations du studio », pour environ 40 000 créations par an et 20 k€ par an.
- *Risque 1 – la divulgation* : ORMÉLIDE inscrit aussi le nom du fichier et le nom du projet sur un registre public, lisible par tous et pratiquement impossible à effacer (remarque de M. MERSANDIER) : les noms des décors d'*Ombrelune*, jeu non annoncé, seraient exposés. Seule l'empreinte doit être inscrite ; si un nom de fichier contenait des données personnelles (nom d'un musicien), le RGPD imposerait de ne pas l'inscrire sur un registre inaltérable.
- *Risque 2 – une preuve plus étroite que promis* : la « preuve infalsifiable » établit l'existence d'un fichier à une date, non son auteur, ni la titularité des droits (le thème de *Castelmire* avait été composé par un indépendant), ni la ressemblance avec une œuvre copiée ; elle ne vaut que si le fichier d'origine est conservé intact, car toute modification change l'empreinte ; elle dépend enfin d'une jeune entreprise (pérennité, export des preuves si elle disparaît). Sa valeur devant un juge n'est pas à analyser ici.

**Proposition 2 – Payer les indépendants en jetons** (a-2) :
- *Opportunité* : des paiements reçus en quelques minutes au lieu de trois à cinq jours ouvrés ; des frais supportés par BRUMELOR ramenés d'environ 36 k€ à environ 3,6 k€ par an (0,4 % de 900 k€) ; une valeur stable par rapport à l'euro, s'agissant de jetons de monnaie électronique adossés à l'euro.
- *Risque 1 – un prestataire non agréé* : ORMÉLIDE convertit, transfère et, au moins un temps, détient des jetons pour le compte de BRUMELOR : ce sont des services sur crypto-actifs, qui supposent un agrément ; sa demande n'est qu'« en cours d'examen ». BRUMELOR dépendrait aussi de l'établissement émetteur partenaire.
- *Risque 2 – des frais et des risques reportés sur les indépendants* : chacun doit ouvrir un portefeuille, garder sa clé privée (la perdre, c'est perdre les fonds), puis échanger les jetons contre sa monnaie locale sur une plate-forme qui prélève ses propres frais : les « frais divisés par dix » le sont pour BRUMELOR, pas nécessairement pour les indépendants, qui se plaignent déjà des frais (question de M. CHAVERLOT). Un transfert vers une mauvaise adresse est pratiquement irréversible ; les adresses de portefeuille des indépendants deviennent des données personnelles à protéger ; le rapprochement de ces paiements avec le progiciel de comptabilité et d'achats est à organiser. L'économie en jeu, de l'ordre de 32 k€ par an, est modeste au regard de ces risques.

**Cadre** (a-3) :
- **MiCA** (règlement (UE) 2023/1114, applicable depuis le 30/12/2024, et depuis le 30/06/2024 pour les jetons de monnaie électronique) : les jetons de monnaie électronique sont des crypto-actifs qu'il régit ; ils ne peuvent être émis que par un établissement de crédit ou un établissement de monnaie électronique, et les services de conservation et d'échange qu'ORMÉLIDE propose supposent l'agrément de prestataire de services sur crypto-actifs (annexe 3.6, F11 § 3.1). BRUMELOR, qui n'émettrait aucun jeton, n'a pas à être agréée ; elle doit en revanche n'utiliser que des prestataires agréés : tant que l'agrément d'ORMÉLIDE n'est pas obtenu, la proposition 2 ne peut pas être retenue.
- **eIDAS 2** (règlement (UE) 2024/1183, modifiant le règlement (UE) n° 910/2014) : l'horodatage électronique fait partie des services de confiance encadrés au niveau européen, qui peuvent être fournis par des prestataires qualifiés ; c'est une solution à comparer à celle d'ORMÉLIDE, sans en analyser ici la valeur juridique.
- **ISO 22739:2024** n'est qu'une norme de **vocabulaire** : employer ses termes ne garantit ni la sécurité, ni la qualité, ni le sérieux d'un service ; elle ne fixe aucune exigence et ne donne lieu à aucune certification. L'argument d'ORMÉLIDE est sans portée.

**Recommandation** (a-3) :
- *Horodatage* : intérêt réel, à condition de le cadrer. Lancer un essai limité, par exemple aux créations d'*Ombrelune*, avec l'inscription de la seule empreinte (aucun nom de fichier ni de projet), l'archivage des fichiers d'origine, l'export régulier des preuves et une clause de réversibilité ; comparer avec un horodatage fourni par un prestataire qualifié au sens d'eIDAS 2, avant de généraliser.
- *Paiement en jetons* : ne pas retenir la proposition en l'état ; attendre au minimum l'agrément d'ORMÉLIDE, interroger les indépendants sur leurs propres frais et leurs attentes, et comparer avec des solutions de paiement international classiques moins coûteuses.

**Réponses tolérées**
- Autre opportunité de l'horodatage : preuve de la date de livraison des créations des indépendants, ou preuve d'intégrité des versions du jeu.
- Autre risque de l'horodatage : coût de 20 k€ par an rapporté à l'usage réel des preuves ; consommation d'énergie du registre, plus faible avec une preuve d'enjeu mais non mesurée par ORMÉLIDE.
- Rejet des deux propositions, s'il est argumenté et assorti d'une solution de remplacement (horodatage par un prestataire qualifié ; paiement international classique moins coûteux).
- Essai du paiement en jetons avec quelques indépendants volontaires, une fois l'agrément obtenu, si les risques sont traités.

**Erreurs fréquentes**
- *Blockchain confondue avec une base de données partagée* (`ET-08`).
- *Opportunités sans risques*, ou l'inverse (`ET-19`).
- *MiCA présenté comme régissant la façon dont les jetons figurent dans les comptes ou leur fiscalité* (`ET-35`) ; jetons de monnaie électronique présentés comme hors du champ de MiCA.
- *ISO 22739 présentée comme une garantie ou une norme certifiable* (F11 § 6) ; *norme, règlement et solution confondus* (`JUR-S06`).
- *Analyse juridique de la valeur probante ou des droits d'auteur* développée : hors du dossier (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Registres distribués, horodatage | principes, usages, grille d'opportunité, limites | F11 § 1 et § 2 | notion de cours |
| MiCA | jetons de monnaie électronique, émetteurs, prestataires de services sur crypto-actifs agréés | `mica` ; F11 § 3.1 | applicable depuis le 30/12/2024 |
| eIDAS 2 | services de confiance, dont l'horodatage électronique | `eidas2` ; F11 § 3.4 | en vigueur |
| ISO 22739:2024 | vocabulaire, non certifiable | `iso_22739_2024` ; F11 § 3.4 | en vigueur |
| RGPD | aucune donnée personnelle inscrite sur un registre inaltérable ; adresses de portefeuille | `rgpd` ; F11 § 2.3 | applicable depuis le 25/05/2018 |

---

### 3.3 – La fiabilité des revenus et des indicateurs (4 points)

**Référence au programme**
- §4.1 – Identifier, analyser et gérer les risques liés aux systèmes d'information : `4.1.e` « Fiabilisation des systèmes d'information comptables et décisionnels » (intégrité des interfaces, rapprochements, piste d'audit, qualité et définition des données décisionnelles). Limites : aucune règle comptable, aucune écriture, aucun audit légal, aucune analyse d'écarts ; aucun calcul au-delà de la lecture des montants.

**Annexes mobilisées** : annexe 3.3 (canaux de vente, constats, joueurs actifs) et annexe 1.1 (52 M€ de chiffre d'affaires, 88 % par quatre boutiques numériques et magasins de consoles, 12 % par la boutique en ligne ; 1,8 million de joueurs actifs ; progiciel de comptabilité et d'achats, outils d'analyse des données de jeu ; objectif 1 de « Cap 2032 »).

**Barème indicatif (4 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Enjeux de la fiabilité d'un SI comptable et décisionnel présentés (exhaustivité, exactitude, bonne période, traçabilité, rapprochements, définitions communes) et appliqués à BRUMELOR (88 % des ventes connues par des relevés externes, décisions de « Cap 2032 », associés et éditeur actionnaire) | 0,5 |
| a-2 | Quatre failles relevées et appuyées sur l'annexe 3.3 : ressaisie manuelle de relevés hétérogènes ; absence de rapprochement en cours d'année ; absence de piste d'audit et tableau de bord tiré du tableur ; définitions divergentes des joueurs actifs | 1 |
| a-3 | Mesure 1 : intégration automatique des relevés (format commun, correspondances, ventes, commissions et remboursements séparés, taux de change de référence unique, totaux de contrôle et rejets tracés), rattachée à la ressaisie | 0,5 |
| a-4 | Mesure 2 : rapprochements mensuels (relevés, versements, progiciel ; commandes de la boutique en ligne et encaissements du prestataire), différences classées par nature et suivies, rattachée à l'absence de rapprochement | 0,5 |
| a-5 | Mesure 3 : piste d'audit du relevé jusqu'au tableau de bord (lots référencés, modifications tracées, droits limités, tableau de bord alimenté après rapprochement), rattachée à l'absence de trace | 0,5 |
| a-6 | Mesure 4 : définition unique et écrite des joueurs actifs (dictionnaire des indicateurs, propriétaire, comptes de test exclus, calcul automatisé unique), rattachée aux définitions divergentes | 0,5 |
| a-7 | Un indicateur complet de fiabilité (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

**Les enjeux de la fiabilité** (a-1). Un SI comptable et décisionnel est fiable quand l'information qu'il produit est **exhaustive** (toutes les ventes, tous les remboursements, toutes les commissions), **exacte** (montants, devises, taux), rattachée à la **bonne période**, **traçable** de l'opération d'origine jusqu'à l'état produit, et inversement (piste d'audit), **rapprochée** avec des sources indépendantes (relevés, versements, banque), et quand ses indicateurs reposent sur des **définitions communes**, écrites, avec un propriétaire et un calcul unique (F10 § 3.2 et § 3.5). Chez BRUMELOR, l'enjeu est fort : 88 % des ventes ne sont connues que par les relevés de quatre tiers, dans des formats, des devises et des conventions différents ; le passage au jeu entretenu dans la durée (abonnements, contenus réguliers) multiplie les petites opérations ; les associés et l'éditeur actionnaire reçoivent des chiffres qui changent d'un document à l'autre.

**Quatre failles** (a-2) :

| Faille | Éléments de l'annexe 3.3 | Conséquence |
|---|---|---|
| F1. Ressaisie manuelle de relevés hétérogènes | plus de 3 000 lignes ressaisies chaque mois ; montants nets (A, D) ou bruts (B, C) ; remboursements mêlés aux ventes (D) ou portés au mois suivant (B) ; devises converties au taux du jour de la ressaisie ; trois jours par mois | erreurs d'exactitude et d'exhaustivité : relevé de D saisi deux fois, remboursements de C pris pour des ventes, taux différents d'un mois à l'autre |
| F2. Aucun rapprochement en cours d'année | 420 k€ de différence découverts à la clôture entre ventes enregistrées et versements, dont 160 k€ inexpliqués après trois semaines ; 6,24 M€ de ventes de la boutique en ligne contre 6,10 M€ versés par le prestataire, sans rapprochement | erreurs détectées trop tard, ou jamais ; revenus incertains |
| F3. Aucune piste d'audit, deux vérités | tableur modifié par quatre personnes sans trace ; seuls les totaux sont saisis dans le progiciel ; tableau de bord du comité de direction tiré du tableur avant corrections | impossible de remonter d'un total à son relevé ; décisions prises sur des chiffres qui ne sont pas ceux de la comptabilité |
| F4. Des définitions divergentes des joueurs actifs | 2,4 millions (marketing, comptes de test compris, simple connexion), 1,3 million (production, une heure de jeu), 1,8 million (associés, calcul dans un tableur) ; aucune définition écrite | indicateur clé de « Cap 2032 » non comparable dans le temps ni entre documents ; perte de crédibilité auprès des associés |

**Quatre mesures de fiabilisation** :
1. **Intégrer automatiquement les relevés** (a-3 ; F1) : chaque relevé est chargé, sans ressaisie, dans un format commun (jeu, pays, type de vente : jeu, contenu additionnel, abonnement ; montant brut, commission, remboursement, devise) grâce à une table de correspondance tenue pour chaque boutique ; les montants nets sont décomposés quand la boutique fournit le détail ; un taux de change de référence unique, fixé par la direction administrative et financière, s'applique à tous ; à chaque chargement, des **totaux de contrôle** comparent le total chargé à celui du relevé et bloquent un relevé déjà chargé (doublon) ; les lignes rejetées sont tracées et corrigées à la source. Les trois jours de ressaisie deviennent un contrôle.
2. **Rapprocher chaque mois** (a-4 ; F2) : pour chaque boutique, relevé, versement reçu en banque 30 à 45 jours plus tard et montant enregistré dans le progiciel ; pour la boutique en ligne, commandes, encaissements, remboursements, refus et frais du prestataire de paiement, puis versements hebdomadaires ; chaque différence est classée par nature (décalage de période, commission, remboursement, change, refus de paiement, doublon), corrigée et suivie, avec un responsable et un délai ; la différence restant inexpliquée est présentée au directeur administratif et financier. Les 140 k€ de la boutique en ligne et les 160 k€ inexpliqués de 2028 sont la première cible.
3. **Construire une piste d'audit** (a-5 ; F3) : chaque chargement porte une référence de lot qui relie chaque montant du progiciel au relevé d'origine, et inversement ; le tableur disparaît, ou ses modifications sont tracées et réservées à des personnes nommées ; le tableau des revenus du comité de direction est alimenté à partir des données rapprochées, et non plus du tableur : un seul chiffre circule, avec sa date d'arrêté.
4. **Définir une fois pour toutes les joueurs actifs** (a-6 ; F4) : un dictionnaire des indicateurs, validé par le comité de direction, fixe la définition (par exemple : nombre de comptes distincts ayant lancé au moins un jeu dans le mois civil, chaque compte étant compté une seule fois tous jeux confondus, hors comptes de test et de développeurs, qui doivent être marqués), le propriétaire de l'indicateur (le responsable des données ou l'analyste des données), la source (événements envoyés par les jeux) et un calcul automatisé unique ; les autres mesures gardent un nom distinct (« joueurs engagés » d'au moins une heure pour la production) ; tout document qui cite le chiffre renvoie à la définition. Les comptes des joueurs sont des données personnelles : seuls des agrégats sortent du calcul (RGPD, en principe).

**Indicateur de fiabilité** (a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Taux de revenus rapprochés | montant des revenus du mois dont le relevé, le versement et l'enregistrement dans le progiciel concordent ou dont la différence est expliquée / montant total des revenus du mois × 100 | relevés intégrés des quatre boutiques et magasins de consoles, encaissements du prestataire de paiement, relevés bancaires, progiciel de comptabilité et d'achats | mensuelle | au moins 99,9 % des revenus du mois rapprochés au plus tard dix jours après la réception des versements, dès l'automne 2029 | processus |

**Réponses tolérées**
- Autres failles appuyées sur l'annexe : abonnements mêlés aux autres ventes dans les relevés, qui empêchent de suivre l'objectif d'abonnements de « Cap 2032 » ; conversion des devises au taux du jour de la ressaisie, présentée comme une faille distincte.
- Mesures regroupées autrement (intégration et piste d'audit ensemble), si les quatre failles sont traitées.
- Autre définition des joueurs actifs, si elle est unique, écrite, exclut les comptes de test et désigne un propriétaire.
- Autre indicateur complet : délai de production des revenus du mois ; nombre de lignes rejetées au chargement ; part des documents qui citent la définition officielle des joueurs actifs.

**Erreurs fréquentes**
- *Réponse sur les règles comptables ou les écritures* au lieu de la fiabilité du SI : hors programme (F10 § 7, `JUR-T07`).
- *Mesures génériques*, non rattachées à une faille de l'annexe (`JUR-T01`).
- *Rapprochement confondu avec une comparaison à une prévision* (`JUR-T07`).
- *Outil de tableau de bord proposé comme solution*, sans définition des indicateurs ni rapprochement (`ET-05`, `JUR-D02`).
- *Indicateur incomplet* : sans source, fréquence ou cible (`ET-18`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Fiabilisation des SI comptables et décisionnels | contrôles applicatifs aux interfaces, totaux de contrôle, piste d'audit, dictionnaire des indicateurs | F10 § 2, § 3.2 et § 3.5 | notion de cours |
| RGPD | comptes des joueurs, agrégats seulement | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.4 – Les accès et la continuité de la production et des jeux (4 points)

**Référence au programme**
- §4.2 – Concevoir, mettre en œuvre et contrôler une politique de sécurité des systèmes d'information : `4.2.d` « Dispositifs de surveillance et de résilience : IAM (Identity & Access Management), PCA/PRA (plans de continuité et de reprise d'activité) ». Limites : aucune qualification pénale de la fuite ; aucun test technique de sécurité ; aucun paramétrage d'équipement ; aucune démarche de certification ; aucun produit du marché ; le choix de l'hébergeur n'est pas traité.

**Annexes mobilisées** : annexe 3.4 (chronologie de la fuite, état des accès, continuité), annexe 3.6 (ISO/IEC 27001:2022, ISO 22301:2019, RGPD) et annexe 1.1 (310 salariés dans deux studios, une soixantaine d'indépendants ; dépôt du code et des ressources graphiques ; serveurs du jeu chez un fournisseur d'informatique en nuage ; *Thalvorn* et son abonnement ; *Ombrelune* pour 2030 ; objectif 4 de « Cap 2032 »).

**Barème indicatif (4 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Gestion des identités et des accès définie (cycle de vie des identités et des droits, moindre privilège, identification, authentification et autorisation distinguées, imputabilité, revues) et appliquée aux populations de BRUMELOR | 0,5 |
| a-2 | Cycle de vie des comptes : création à partir du contrat ou de la mission, date de fin, départs signalés automatiquement ; désactivation des 30 comptes sans mission, des comptes des salariés partis et des 3 comptes d'administration orphelins | 0,5 |
| a-3 | Moindre privilège et revues : profils écrits par rôle, accès des externes limités à leur projet et à leur besoin (52 comptes en écriture sur tout le dépôt, *Ombrelune* compris), administration restreinte, revue périodique des droits | 0,5 |
| a-4 | Authentification forte pour tous les accès, à distance d'abord ; fin des trois comptes partagés des consoles de développement ; traces de connexion conservées et surveillées au-delà de trente jours | 0,5 |
| a-5 | Plan de continuité et plan de reprise distingués ; durée maximale d'interruption admissible et perte de données maximale admissible définies ; sauvegarde distinguée du plan de continuité | 0,5 |
| a-6 | Dépôt du code : objectifs justifiés (180 personnes), sauvegarde séparée du site principal, copie hors ligne, restauration essayée, mode dégradé | 0,5 |
| a-7 | Serveurs du jeu : objectifs justifiés par l'incident du 21 novembre 2028 et les abonnés ; mises à jour préparées au retour arrière ; mode dégradé et communication ; exercices, responsabilités, ISO 22301 comme cadre | 0,5 |
| a-8 | Un indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |

**Réponse attendue**

**La gestion des identités et des accès** (a-1) organise le cycle de vie des identités numériques et de leurs droits (arrivée, mobilité, départ) pour que chaque personne n'accède qu'à ce dont sa fonction a besoin (**moindre privilège**), pendant la seule durée de cette fonction, et que chaque action lui soit **imputable**. Elle distingue l'**identification** (déclarer qui l'on est), l'**authentification** (le prouver, au moyen d'un ou de plusieurs facteurs) et l'**autorisation** (les droits accordés), et s'appuie sur une source fiable des personnes, des rôles écrits et des revues périodiques (F12 § 3). Chez BRUMELOR, elle doit couvrir 310 salariés dans deux studios, une soixantaine d'indépendants et des salariés de prestataires, qui travaillent à distance sur le bien le plus précieux du studio : le dépôt du code et des ressources graphiques. La fuite de la version de travail d'*Ombrelune* résulte de l'accumulation de ses défaillances : compte d'un indépendant resté actif trois mois après la fin de sa mission, droit d'écriture sur tout le dépôt, simple mot de passe réutilisé, connexion de nuit non remarquée, traces trop courtes.

**Le dispositif de gestion des accès** :
- **Cycle de vie des comptes** (a-2) : aucun compte n'est créé sans un contrat de travail ou une mission enregistrée (date de début et de fin, projet, chef de projet responsable) ; chaque compte externe expire automatiquement à la fin de la mission et ne peut être prolongé que par le chef de projet ; les départs de salariés sont transmis automatiquement à partir du logiciel de paie, et non plus « quand on y pense » ; tout de suite : désactivation des 30 comptes externes sans mission, des comptes des 9 salariés partis encore actifs et des 3 comptes d'administration de salariés partis.
- **Moindre privilège et revues** (a-3) : les trois profils sont écrits et déclinés par rôle et par projet ; un traducteur, un musicien ou un testeur n'accède qu'aux ressources de son projet, en lecture ou en dépôt de ses livrables, et jamais à tout le dépôt : les 52 comptes externes en écriture sont revus un à un ; l'accès à *Ombrelune*, jeu non annoncé, est réservé à son équipe ; les 12 comptes d'administration sont ramenés au strict nécessaire, nominatifs et utilisés pour la seule administration ; chaque chef de projet revoit les droits de son équipe chaque trimestre, et une revue complète est présentée chaque année à la présidente.
- **Authentification forte, fin des comptes partagés, traces** (a-4) : authentification à au moins deux facteurs de nature différente pour tous les comptes, en commençant par les accès à distance et les comptes externes ; les trois comptes partagés des portails des fabricants de consoles sont remplacés par des comptes nominatifs, ou, si le fabricant ne le permet pas, par un coffre de mots de passe qui trace chaque usage, et les mots de passe notés dans le wiki sont changés ; les journaux de connexion sont conservés plus longtemps que trente jours et surveillés (connexion de nuit, téléchargement massif, compte d'une personne sans mission). Les identités et les accès des salariés et des indépendants sont des données personnelles, conservées pour une durée limitée (RGPD, en principe). ISO/IEC 27001:2022 (annexe 3.6) fournit les mesures de référence (contrôle des accès, gestion des identités), sans démarche de certification ; la nomination d'un responsable de la sécurité et une politique de sécurité écrite donneraient un pilote à ce dispositif.

**Continuité et reprise** (a-5). Le **plan de continuité d'activité** organise le maintien des activités critiques pendant la crise, au besoin en **mode dégradé** ; le **plan de reprise d'activité** organise le rétablissement du SI et le **retour à la normale** après l'incident (F12 § 4). Leurs objectifs reposent sur la **durée maximale d'interruption admissible** (en anglais RTO) et la **perte de données maximale admissible** (RPO), mesurée par l'âge des dernières données récupérables. Une sauvegarde n'est pas un plan de continuité : celle du dépôt existe, mais elle est placée dans le même centre de données que les serveurs, n'a jamais été restaurée, et aucun objectif ni aucune organisation de crise n'ont été fixés. ISO 22301:2019 (annexe 3.6) en donne le cadre : analyse des impacts, stratégies, plans, exercices et amélioration.

| | Dépôt du code et des ressources graphiques (a-6) | Serveurs du jeu multijoueur (a-7) |
|---|---|---|
| Enjeu | 180 personnes à l'arrêt ; *Ombrelune* attendu en 2030 ; restauration estimée à « plusieurs jours » | abonnés qui paient chaque mois l'accès au jeu en ligne ; 14 heures d'indisponibilité et environ 2 500 demandes d'assistance le 21 novembre 2028 |
| Durée maximale d'interruption admissible | de l'ordre d'une journée ouvrée pour reprendre le travail sur *Ombrelune*, au lieu de plusieurs jours | de l'ordre de deux heures, y compris pendant une mise à jour, au lieu de 14 heures |
| Perte de données maximale admissible | de l'ordre d'une heure de modifications, au lieu d'une nuit | quelques minutes de résultats des parties classées, au lieu de neuf heures |
| Sauvegardes et prévention | sauvegarde séparée du centre de données principal (autre site ou autre fournisseur), complétée par une copie hors ligne, que l'on ne peut pas modifier depuis le dépôt ; sauvegardes plus fréquentes que la seule nuit | copie de la base des parties classées juste avant chaque mise à jour, enregistrement continu des résultats ; retour arrière préparé et essayé avant la mise à jour ; mises à jour aux heures creuses, annoncées aux joueurs |
| Mode dégradé et reprise | travail sur les copies locales des développeurs, priorité aux équipes d'*Ombrelune* ; restauration selon une procédure écrite | parties non classées maintenues si possible, message aux joueurs et consignes à l'assistance ; retour à la version précédente ou restauration selon une procédure écrite |
| Exercices et responsables | restauration complète essayée chaque trimestre, durée mesurée ; responsable : M. MERSANDIER | retour arrière essayé avant chaque mise à jour de contenu ; retour d'expérience après chaque incident ; responsable : l'équipe des outils et de l'infrastructure de production, avec l'assistance aux joueurs |

Un plan jamais exercé ne protège pas : les deux plans sont écrits, approuvés par la présidente, exercés et revus après chaque incident (a-7).

**Indicateur** (a-8) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Part des comptes du dépôt du code sans contrat ni mission en cours | nombre de comptes actifs du dépôt dont le titulaire n'a ni contrat ni mission en cours / nombre de comptes actifs du dépôt × 100 | liste des comptes du dépôt, registre des missions des indépendants et des prestataires, sorties du logiciel de paie | mensuelle | 0 % à la fin du premier semestre 2029, contre au moins 33 comptes concernés en janvier 2029 (30 comptes externes sans mission et 3 comptes d'administration de salariés partis) | processus |

**Réponses tolérées**
- Autres valeurs de durée maximale d'interruption et de perte de données admissibles, si elles sont justifiées par les enjeux de l'annexe 3.4.
- Revue des droits semestrielle ou à chaque fin de projet, si elle couvre les comptes externes.
- Autre indicateur complet : part des comptes protégés par une authentification forte (cible 100 %) ; délai moyen de désactivation d'un compte après la fin d'une mission ou un départ ; durée de la dernière restauration complète du dépôt comparée à l'objectif.
- Mention d'une détection des comportements inhabituels (téléchargements massifs, connexions de nuit), si elle reste au niveau des principes.

**Erreurs fréquentes**
- *Plan de continuité et plan de reprise confondus* ; durée maximale d'interruption et perte de données admissibles inversées ou omises (`ET-02`, `ET-03`, `JUR-S02`).
- *Plan de continuité réduit à la sauvegarde*, ou sauvegarde laissée chez le même fournisseur, sans restauration essayée (F12 § 4).
- *Identification, authentification et autorisation confondues* ; comptes partagés conservés avec un mot de passe changé (`ET-28`, `JUR-S05`).
- *Réponse technique* (paramétrage d'équipements, essais d'attaque) ou *qualification pénale* de la fuite : hors programme (`JUR-T12`, `JUR-T07`).
- *Indépendants et prestataires oubliés*, alors que la fuite vient d'un compte externe (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Gestion des identités et des accès | cycle de vie, rôles, moindre privilège, revues, authentification à plusieurs facteurs | F12 § 3 ; F10 § 3.1 | notion de cours |
| Plans de continuité et de reprise | mode dégradé, retour à la normale, durée maximale d'interruption et perte de données admissibles, exercices | F12 § 4 | notion de cours |
| ISO/IEC 27001:2022 | mesures de contrôle des accès et de gestion des identités | `iso_27001_2022` ; F12 § 2 | en vigueur |
| ISO 22301:2019 | système de management de la continuité d'activité | `iso_22301_2019` ; F12 § 4 | en vigueur |
| RGPD | identités et accès des salariés et des indépendants | `rgpd` ; F15 | applicable depuis le 25/05/2018 |

---

### 3.5 – La mesure de l'empreinte environnementale du système d'information (3,5 points)

**Référence au programme**
- §4.3 – Intégrer les enjeux de durabilité et de sobriété numérique dans le management des SI : `4.3.e` « Outils et indicateurs de mesure de l'impact environnemental des SI ». Limites : aucun calcul d'émissions ; aucun facteur d'émission ; aucun chiffre d'étude nationale ; aucun assujettissement à un cadre de durabilité ; analyse du cycle de vie en principe ; coût et hébergement des serveurs non traités.

**Annexes mobilisées** : annexe 3.5 (premier bilan, données disponibles, outils envisagés, demande de la présidente), annexe 3.6 (GHG Protocol, méthode Bilan Carbone, RGESN) et annexe 1.1 (310 salariés, dont 240 à Velmondière et 70 au second studio ; 1,8 million de joueurs actifs ; ferme de calcul ; serveurs du jeu chez un fournisseur d'informatique en nuage ; objectif 4 de « Cap 2032 »).

**Barème indicatif (3,5 pts)**

| Item | Attendu | Points |
|---|---|---|
| a-1 | Outils et indicateurs présentés : périmètres (scopes 1, 2 et 3), analyse du cycle de vie en principe (fabrication, usage, fin de vie ; plusieurs critères), calculateurs, référentiels (GHG Protocol, méthode Bilan Carbone, RGESN) ; indicateurs physiques et d'empreinte | 0,5 |
| a-2 | Trois limites du premier bilan appuyées sur l'annexe : périmètre limité aux bureaux de Velmondière ; usage seul, bâtiment et SI mêlés, sans fabrication ni fin de vie ; ratio par salarié erroné (240 et non 310) et conclusion non fondée | 0,5 |
| a-3 | Démarche pour les postes de création et la ferme de calcul : données à collecter, cycle de vie, scope | 0,5 |
| a-4 | Démarche pour les serveurs du jeu, les téléchargements et l'usage chez les joueurs : données, scope 3, usage des joueurs estimé à part | 0,5 |
| a-5 | Apport et limite de chacun des outils envisagés (calculateur du fournisseur, analyse du cycle de vie d'un poste, RGESN, méthode Bilan Carbone ou GHG Protocol) | 0,5 |
| a-6 | Premier indicateur complet (formule, source, fréquence, cible, axe) | 0,5 |
| a-7 | Second indicateur complet, sur un autre levier | 0,5 |

**Réponse attendue**

**Outils et indicateurs** (a-1). Mesurer l'impact environnemental d'un SI suppose de fixer un **périmètre** : selon le GHG Protocol ou la méthode Bilan Carbone (annexe 3.6), les émissions directes (scope 1), celles de l'énergie achetée (scope 2) et les autres émissions indirectes (scope 3 : fabrication des équipements achetés, services achetés, dont l'informatique en nuage, utilisation des produits vendus) ; pour le numérique, le scope 3 est souvent majoritaire (F14 § 4). L'**analyse du cycle de vie**, en principe, mesure les impacts d'un équipement ou d'un service à chaque étape (fabrication, transport, usage, fin de vie) et selon plusieurs critères (climat, ressources, eau, déchets) ; pour les terminaux, la fabrication pèse souvent davantage que l'usage (F14 § 1). Les **calculateurs** (d'un fournisseur d'énergie, d'un fournisseur d'informatique en nuage) appliquent des facteurs d'émission à des données d'activité, avec leur propre méthode et leur propre périmètre. Les **référentiels** d'écoconception, comme le RGESN, ne mesurent pas : ils donnent des critères pour réduire l'empreinte des services. Les indicateurs combinent des grandeurs physiques (kWh, téraoctets, nombre et durée d'usage des équipements) et des empreintes (tonnes équivalent CO2), suivies dans le temps par rapport à une mesure de référence.

**Trois limites du premier bilan** (a-2) :
1. **Un périmètre réduit aux bureaux de Velmondière** : le second studio (70 salariés) est absent ; surtout, l'essentiel du SI se trouve hors des factures des bureaux : serveurs du jeu et stockage chez le fournisseur d'informatique en nuage, dans trois régions du monde ; téléchargements (environ 15 000 To) ; usage des jeux chez 1,8 million de joueurs actifs par mois.
2. **L'usage seul, et un usage mêlé** : seules l'électricité et le chauffage sont comptés, sans la fabrication ni la fin de vie des 300 ordinateurs puissants et de leurs 600 écrans, renouvelés tous les trois ans, des 40 consoles de développement et des 120 serveurs de la ferme de calcul ; les 100 ordinateurs retirés en 2028 n'ont aucun devenir connu ; la ferme de calcul, sur le compteur des bureaux, n'est pas isolée, et le chauffage du bâtiment est mêlé au SI.
3. **Un ratio erroné et une conclusion non fondée** : les 100 tonnes concernent les seuls bureaux de Velmondière (240 salariés), mais sont divisées par les 310 salariés ; un calculateur gratuit d'un fournisseur d'énergie, sans méthode connue, un seul critère (le climat) et aucune référence ni trajectoire : rien ne permet de dire que le studio est « sobre ».

**Démarche de mesure** (a-3 et a-4) : objectif et pilotage d'abord (mesure de référence de 2028, refaite chaque année selon la même méthode, pilotée par la direction des opérations avec M. MERSANDIER et Mme ROUSSEMIN, présentée au comité de direction), puis, pour chaque poste :

| Poste | Données à collecter | Outil et périmètre |
|---|---|---|
| Postes de création (a-3) | inventaire des deux studios : nombre d'ordinateurs, d'écrans et de consoles de développement, date d'achat, durée d'usage, devenir des équipements retirés (réemploi, revente, recyclage) ; consommation estimée à partir des heures d'usage | fabrication et fin de vie : scope 3 (biens achetés), évaluées à partir d'une analyse du cycle de vie d'un poste type ; électricité : scope 2 |
| Ferme de calcul (a-3) | nombre de serveurs, date d'achat et durée d'usage ; consommation électrique isolée par un sous-comptage de la salle ; taux d'utilisation, notamment la nuit | électricité : scope 2 ; fabrication des serveurs : scope 3 |
| Serveurs du jeu et stockage (a-4) | données de consommation et d'émissions demandées au fournisseur pour chacune des trois régions, avec sa méthode ; volumes stockés | services achetés : scope 3 ; calculateur du fournisseur, à condition d'en connaître la méthode |
| Téléchargements et usage chez les joueurs (a-4) | volumes téléchargés (environ 15 000 To), taille de chaque mise à jour ; temps de jeu (environ 20 heures par mois et par joueur actif), répartition entre ordinateurs et consoles | utilisation des produits vendus : scope 3, **estimée à part** à partir d'hypothèses écrites, sans être ajoutée à l'empreinte directe du studio : BRUMELOR ne maîtrise pas les équipements des joueurs, mais ses choix (taille des mises à jour, puissance exigée par les jeux) en modifient l'empreinte |

Les hypothèses, les sources et les incertitudes sont écrites, pour que la mesure soit refaite à l'identique chaque année.

**Les outils envisagés** (a-5) :

| Outil | Apport | Limite |
|---|---|---|
| Calculateur du fournisseur d'informatique en nuage | données réelles des services consommés par BRUMELOR, région par région, sans effort de collecte | limité aux services de ce fournisseur ; méthode propre, à demander, souvent centrée sur l'électricité ; peu comparable avec d'autres sources |
| Analyse du cycle de vie d'un poste de création | multicritère, sur tout le cycle de vie : mesure le poids de la fabrication d'un ordinateur puissant et de ses écrans, et l'effet d'un allongement de la durée d'usage | coûteuse ; un seul modèle de poste, dont les résultats sont étendus au parc par hypothèse |
| RGESN | critères pour concevoir des mises à jour plus légères (téléchargement des seules parties modifiées) et des jeux compatibles avec des équipements plus anciens | ne mesure rien : il oriente les actions dont les indicateurs suivront l'effet |
| Méthode Bilan Carbone ou GHG Protocol | cadre d'ensemble par scopes, qui rassemble les quatre postes et permet une mesure de référence suivie dans le temps | dépend de facteurs d'émission moyens et des données des fournisseurs ; incertitudes à écrire ; climat seul, sans les ressources ni les déchets |

**Deux indicateurs** (a-6 et a-7) :

| Indicateur | Formule | Source | Fréquence | Cible | Axe |
|---|---|---|---|---|---|
| Empreinte carbone annuelle du système d'information, par poste (a-6) | somme, en tonnes équivalent CO2, des émissions de fabrication des équipements achetés dans l'année (postes de création, écrans, consoles, serveurs de la ferme), de l'électricité consommée par les postes et la ferme de calcul et des services en nuage achetés, chaque donnée d'activité étant multipliée par son facteur d'émission ; usage chez les joueurs présenté à part | inventaire du parc des deux studios et factures d'achat, sous-comptage de la ferme de calcul, données du fournisseur d'informatique en nuage, facteurs d'émission de la méthode retenue | annuelle | mesure de référence 2028 présentée au comité de direction à la fin de 2029, puis trajectoire fixée par le comité, par exemple au moins 20 % de moins en 2032 pour l'objectif 4 de « Cap 2032 » | environnement |
| Volume moyen téléchargé par joueur pour une mise à jour de contenu (a-7) | somme des volumes téléchargés pour une mise à jour de contenu / nombre de joueurs qui l'ont téléchargée | statistiques de téléchargement des boutiques, des magasins de consoles et des serveurs de BRUMELOR | à chaque mise à jour de contenu, consolidée chaque année | réduit de moitié d'ici 2030 grâce au téléchargement des seules parties modifiées, avant le rythme d'une mise à jour toutes les six semaines | environnement |

**Réponses tolérées**
- Autres indicateurs complets et appliqués au cas : durée d'usage moyenne des postes de création retirés (cible : cinq ans au lieu de trois) ; part des équipements retirés réemployés ou reconditionnés ; consommation électrique annuelle de la ferme de calcul ; empreinte par heure de jeu, si la méthode est expliquée.
- Usage chez les joueurs exclu du périmètre, si l'exclusion est justifiée et signalée au comité de direction.
- Analyse du cycle de vie présentée comme un outil à réserver aux équipements les plus lourds, si son coût et sa portée sont expliqués.
- Cible de baisse différente, si elle est datée et rattachée à la mesure de référence.

**Erreurs fréquentes**
- *Empreinte du SI limitée à l'électricité*, oubli de la fabrication, de la fin de vie et des services en nuage (`ET-38`).
- *Indicateurs génériques ou incomplets*, sans source, fréquence ou cible (`ET-18`, `JUR-A02`).
- *Calcul d'émissions tenté* ou facteur d'émission inventé ; *chiffre d'étude nationale cité de mémoire* (F14 § 8).
- *Calculateur du fournisseur présenté comme une mesure complète* de l'empreinte (F14 § 5).
- *Assujettissement à un cadre de reporting de durabilité recherché*, ou coût et hébergement des serveurs traités : hors du dossier (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| GHG Protocol | scopes 1, 2 et 3, dont services achetés et utilisation des produits vendus | `ghg_protocol` ; F14 § 4 | en vigueur |
| Méthode Bilan Carbone | comptabilité des émissions, facteurs d'émission | `methode_bilan_carbone` ; F14 § 4 | en vigueur |
| RGESN, version 2024 | critères d'écoconception des services numériques | `rgesn_2024` ; F14 § 2 | en vigueur depuis le 17/05/2024 |
| Empreinte du numérique et cycle de vie | fabrication, usage, fin de vie ; durée d'usage des équipements ; informatique en nuage | F14 § 1, § 4 et § 5 | notion de cours |
