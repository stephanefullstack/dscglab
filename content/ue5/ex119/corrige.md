# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 5 – Management des systèmes d'information — Exercice d'entraînement n° 119 — Dossier 2 (12 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F07 données, modélisation et gouvernance (§ 1, vocabulaire et dictionnaire de données ; § 7, interopérabilité ; § 8.1, rôles ; § 8.2, DAMA-DMBOK ; § 8.3, qualité des données ; § 8.4, cycle de vie), F08 décisionnel et visualisation (§ 1, chaîne décisionnelle ; § 2, méthodes d'analyse ; § 3, tableau de bord et indicateurs ; § 6, outils décisionnels ; § 7, corrélation et causalité), F09 performance du SI (§ 4.1, structure du tableau de bord du SI et axes ; § 4.2, indicateurs à cinq champs ; § 4.3, critique d'un reporting), F02 § 1 (norme, référentiel, modèle), F15 § 1 (délégué à la protection des données), `erreurs_types.md`, et `ue5/fiches/referentiels_dates.yaml` (vérifié le 25 et le 26/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (structure et traçabilité des questions, indicateurs, référentiels datés, barème, liste noire, hors-programme).

Bien que le corrigé mentionne des modèles, des référentiels et des textes, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la justesse des définitions, leur application aux annexes, la pertinence et la priorisation des recommandations, et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée (avertissement du sujet). Le corrigé officiel du sujet zéro ne donne les points que par question : la répartition par sous-question et par item est une proposition.

| Question | Compétence visée | Points |
|---|---|---|
| 2.1 Les échanges de données avec les grands clients | `2.1.d` Normes et standards d'interopérabilité (XML, API, formats ouverts) | 2 |
| 2.2 La qualité du référentiel des points de collecte et des conteneurs | `2.1.e` Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données | 2 |
| 2.3 Les méthodes d'analyse et les outils décisionnels des tournées | `2.2.c` Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model ; `2.2.d` Outils décisionnels : Excel avancé, Power BI, Tableau, etc. | 4 |
| 2.4 Le cycle de vie et la gouvernance des données des tournées | `2.3.b` Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression ; `2.3.c` Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) | 2 |
| 2.5 Le tableau de bord du système d'information pour le comité de suivi | `3.1.d` Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) | 2 |
| **Dossier 2 – Échanger, analyser et gouverner les données et piloter le système d'information** |  | **12** |

Répartition indicative : connaissances (interopérabilité et ses niveaux, formats ouverts et API ; dimensions de la qualité des données et dictionnaire de données ; méthodes d'analyse descriptive, exploratoire et prédictive, corrélation et causalité ; outils décisionnels et informatique décisionnelle comme démarche ; étapes du cycle de vie ; rôles de la gouvernance des données et DAMA-DMBOK ; tableau de bord du SI et indicateur à cinq champs) environ 3,5 points (l'item 2.1-1, l'item 2.3 a-4, la moitié des items 2.2-2, 2.4-1, 2.4-2 et 2.5-2, le quart des items 2.2-1, 2.3 b-1 et 2.5-3) ; analyse des annexes et recommandations environ 8,5 points, soit plus de 70 %. Durée conseillée : 12 points × 4,5 minutes = 54 minutes.

---

### 2.1 – Les échanges de données avec les grands clients (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.d` « Normes et standards d'interopérabilité (XML, API, formats ouverts) », choix d'un mode d'échange pour deux demandes de clients (une transmission quotidienne, une consultation à tout moment) et conditions sémantiques et organisationnelles de l'interopérabilité. Limites : aucun détail technique des échanges, aucun schéma de données, aucun nom de logiciel ; la cartographie interne du système d'information et le remplacement du logiciel métier relèvent du dossier 1 ; la traçabilité des lots de matières entre recycleurs et industriels relève du dossier 3.

**Annexes mobilisées** : annexe 2.1 (CORBELLANE : 300 supermarchés, pesées de la veille et taux de valorisation par magasin et par matière, chaque jour, dans son outil de pilotage environnemental ; 300 PDF recopiés chaque mois par deux personnes ; libellés et unités différents ; bennes pesées magasin par magasin ; SOLMARDEN Plastiques : balles disponibles à tout moment, par matière, qualité, date ; tableur du lundi périmé le mardi ; échanges actuels : PDF construits à la main, environ 300 heures par mois, trois semaines de délai ; fichiers tableur aux libellés différents ; portail sans téléchargement structuré ; stocks dans un tableur par centre ; huit grands clients et deux industriels demandeurs ; logiciel métier sans interface d'accès) ; annexe 1.1 (objectifs 1 et 3 de « QUENTREVAL 2030 », portail des clients, six centres de tri).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Interopérabilité définie, avec ses niveaux (technique, syntaxique, sémantique, organisationnel) ; rôle des formats ouverts et des API | 0,5 |
| 2 | Mode d'échange adapté et justifié pour chaque demande : transmission quotidienne automatisée en format ouvert (ou API) pour CORBELLANE ; API de consultation pour SOLMARDEN Plastiques, avec le préalable des stocks tenus dans un système (0,5 par demande) | 1 |
| 3 | Deux conditions, sémantiques ou organisationnelles, appliquées au cas : nomenclature commune des matières et des unités, correspondance des magasins et des points de collecte, contrat d'interface, responsable, confidentialité | 0,5 |

**Réponse attendue**

**L'interopérabilité, les formats ouverts et les API** (0,5 pt) : l'interopérabilité est la capacité de systèmes hétérogènes, ici ceux de QUENTREVAL et de ses clients, à **échanger des données et à les utiliser sans intervention manuelle** (F07 § 7). Elle se joue à quatre niveaux : **technique** (le moyen d'échange), **syntaxique** (le format), **sémantique** (le même sens des données : nomenclatures, unités, codes) et **organisationnel** (processus, responsabilités, engagements entre les parties). Un **format ouvert** (CSV, XML, JSON) a une spécification publique : n'importe quel système peut le lire sans dépendre d'un éditeur. Une **API** est une interface documentée par laquelle un système interroge un autre, ou lui transmet des données, de façon automatique, avec des droits d'accès et des versions annoncées. Aujourd'hui, QUENTREVAL n'est interopérable avec aucun client : des PDF faits pour être lus par un humain, des tableurs aux colonnes variables, et des clients qui recopient.

**Le mode d'échange adapté à chaque demande** (1 pt) :
- **CORBELLANE : une transmission quotidienne automatisée** des pesées de la veille et des taux de valorisation, magasin par magasin et par matière, dans un **format ouvert et structuré** (fichier CSV, XML ou JSON), déposée chaque nuit sur un espace d'échange sécurisé ou envoyée par une API vers l'outil de l'enseigne. Justification : le besoin est **quotidien et non instantané**, le volume est régulier (300 magasins), l'enseigne veut intégrer les données dans son propre outil, comme le font ses fournisseurs d'énergie et d'eau ; un envoi programmé suffit et reste simple à mettre en place, puisque les données du logiciel métier sortent déjà chaque nuit par des exports. La pesée étant propre à chaque magasin (bennes et compacteurs pesés un par un), le rattachement est possible. Effet : la fin de 300 PDF recopiés chaque mois par deux personnes chez le client, et une partie des quelque 300 heures mensuelles que les assistantes commerciales consacrent aux rapports ; un même dispositif peut servir les huit autres grands clients demandeurs. Le rapport mensuel en PDF peut rester comme document de synthèse.
- **SOLMARDEN Plastiques : une API de consultation**, que le système d'achats de l'industriel interroge **à tout moment** pour connaître les balles disponibles par centre et par matière, avec leur qualité et leur date de disponibilité, et, à terme, pour réserver. Justification : la donnée change en permanence ; un fichier hebdomadaire est périmé le lendemain, et l'industriel menace d'acheter ailleurs, alors que vendre davantage de matières recyclées est le premier objectif de « QUENTREVAL 2030 ». **Préalable** : une API ne publie que ce qui existe ; or les stocks de balles sont tenus dans un tableur par centre, mis à jour le lundi, sauf au principal centre. Il faut d'abord **enregistrer les balles dans un système** (le système de pilotage de la chaîne pour le principal centre, un enregistrement commun pour les cinq autres), sinon l'API diffusera des stocks faux. Le logiciel métier n'ayant aucune interface d'accès, l'API est publiée à partir de cet enregistrement des stocks, et non du logiciel métier.

**Deux conditions sans lesquelles les échanges ne fonctionneront pas** (0,5 pt), parmi :
- **sémantique : une nomenclature commune des matières, des qualités et des unités** pour les 22 agences et les six centres (aujourd'hui « cartons », « carton-papier », « emballages carton », en kilogrammes ou en tonnes) ; sans elle, l'API ou le fichier transmettent les ambiguïtés actuelles ;
- **sémantique : une table de correspondance entre les magasins de CORBELLANE et les points de collecte** du référentiel, lui-même fiabilisé (un même magasin y figure aujourd'hui sous deux codes : annexe 2.2) ;
- **organisationnelle : un contrat d'interface** avec chaque client raccordé : données transmises, fréquence et heure, format et version, traitement des corrections (une pesée rectifiée), interlocuteurs, niveau de service ;
- **organisationnelle : un responsable désigné** des échanges (la direction commerciale pour la relation, la DSI pour le service) et un catalogue des échanges ouverts aux clients ;
- **organisationnelle : la confidentialité** : chaque client n'accède qu'à ses propres données ; les données transmises ne comportent pas de données personnelles (pesées par magasin), sauf les contacts des interlocuteurs, protégés par le RGPD (annexe 2.6).

**Réponses tolérées**
- API proposée aussi pour CORBELLANE, si le candidat montre que le besoin quotidien la permet sans l'exiger et qu'elle sert d'autres clients.
- Échange de données informatisé entre entreprises cité pour CORBELLANE, s'il est présenté en principe, avec un format normalisé et sans détail technique.
- Téléchargement d'un fichier structuré sur le portail des clients proposé en complément pour les clients moins équipés.
- Plateforme d'échange commune à tous les clients (couche d'intégration) proposée comme cible, si les deux demandes y trouvent leur mode d'échange.

**Erreurs fréquentes**
- *Interopérabilité traitée sur le seul plan technique* (`ET-36`) : une API sans nomenclature commune transmet des données que le client ne peut pas utiliser.
- *Même mode d'échange pour les deux demandes, sans justification par la fréquence et l'usage* — analyser et argumenter, ne pas décrire (`JUR-T03`).
- *API proposée pour SOLMARDEN Plastiques sans voir que les stocks sont dans des tableurs* — lire et exploiter toutes les annexes (`JUR-T08`).
- *Détail technique des échanges ou schéma de données* — exclus par l'énoncé ; répondre à la seule question posée (`JUR-T07`).
- *Remplacement du logiciel métier proposé comme réponse* — hors de la question (dossier 1).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Interopérabilité : niveaux technique, syntaxique, sémantique, organisationnel ; formats ouverts ; API | principes, sans détail technique | F07 § 7 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaine de l'intégration et de l'interopérabilité ; données de référence | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.6 | en vigueur |
| Règlement (UE) 2016/679 (RGPD) | contacts des clients protégés, en principe | `rgpd` ; annexe 2.6 | en vigueur |

---

### 2.2 – La qualité du référentiel des points de collecte et des conteneurs (2 points)

**Référence au programme**
- §2.1 – Concevoir l'organisation des données et assurer leur interopérabilité : `2.1.e` « Gouvernance de la donnée : qualité, cycle de vie, dictionnaire de données », diagnostic d'un référentiel selon les dimensions de la qualité (ISO/IEC 25012), dictionnaire de données de deux attributs, règles de maintien de la qualité. Limites : aucune requête, aucun calcul, aucun modèle de données ; les contrôles de la chaîne pesée – facturation relèvent du dossier 3.

**Annexes mobilisées** : annexe 2.2 (extrait de dix lignes : magasin 112 de CORBELLANE sous deux codes et deux graphies d'adresse ; restaurant 40213 sous deux codes, adresse « zone d'activités » ; capteur rattaché au conteneur C-11-30551 retiré le 15/03/2027, conteneur de remplacement sans capteur ; adresse vide du chantier 52004 ; « Benne 30m3 », « bne 30 », « BAC 770 », « bac 660 l » ; dates de mise à jour vides ou de 2021 ; trois formats de code ; bureaux 60321 sous « 17/0088 » et « 17/0088-A » ; constats sur 2 000 points : 12 % d'adresses incomplètes, 5 % de doublons, 35 libellés pour 9 types, environ 400 capteurs rattachés à des conteneurs retirés, 30 % de dates vides, aucune définition partagée, saisie par les 22 agences sans responsable) ; annexe 2.6 (ISO/IEC 25012, DAMA-DMBOK) ; annexe 1.1 (45 000 conteneurs dont 30 % équipés de capteurs, 22 agences, logiciel d'optimisation des tournées).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Quatre défauts, chacun rattaché à une dimension de la qualité, illustré par l'extrait ou les constats et assorti de sa conséquence pour l'exploitation (0,25 par défaut) | 1 |
| 2 | Dictionnaire de données de deux attributs : nom, définition, type et format, domaine de valeurs ou règle, caractère obligatoire, source, propriétaire | 0,5 |
| 3 | Deux règles de maintien de la qualité, appliquées au cas (contrôle à la saisie, liste fermée, unicité, cohérence conteneur – capteur, responsable, revue périodique) | 0,5 |

**Réponse attendue**

**Quatre défauts du référentiel** (1 pt), parmi les suivants ; la qualité des données s'apprécie selon des dimensions (exactitude, complétude, cohérence, actualité, accessibilité : ISO/IEC 25012, annexe 2.6 ; unicité, dimension usuelle : F07 § 8.3) :

| Défaut constaté | Dimension | Illustration | Conséquence pour l'exploitation |
|---|---|---|---|
| Adresses vides, sans numéro ou réduites à « zone d'activités » | complétude et exactitude | chantier 52004, restaurant 40213 ; 12 % des points contrôlés | le logiciel d'optimisation place mal les points, les remplaçants ne les trouvent pas : passages manqués, kilomètres perdus |
| Même point de collecte saisi deux fois | unicité | magasin 112 de CORBELLANE sous « 03-001245 » et « 03-001246 », avec deux graphies d'adresse ; 5 % des points | deux arrêts planifiés pour un même lieu, données d'un client éclatées (pesées et taux de valorisation par magasin faux) |
| Type de conteneur en saisie libre | cohérence (et exactitude) | « Benne 30m3 », « bne 30 », « BAC 770 » ; 35 libellés pour 9 types ; volume parfois absent | impossible de calculer un taux de remplissage fiable ou d'affecter le bon camion |
| Capteur rattaché à un conteneur retiré | exactitude et cohérence | C-11-30551 retiré le 15/03/2027 avec son capteur, remplaçant sans capteur ; environ 400 cas | mesures attribuées à un conteneur qui n'existe plus ; données des capteurs inutilisables pour anticiper les remplissages |
| Date de dernière mise à jour vide ou ancienne | actualité | 30 % de dates vides, une mise à jour de 2021 | impossible de savoir si une ligne est encore vraie |
| Codes différents selon les agences et aucune définition partagée du « point de collecte » | cohérence | « 03-001245 », « PT11-0457 », « 17/0088 » ; bureaux 60321 sous « 17/0088 » et « 17/0088-A » (un site ou deux emplacements ?) | consolidation entre agences impossible, comptages non comparables, correspondance avec les magasins d'un client incertaine |

La cause commune est **organisationnelle** : 22 agences créent et modifient les lignes, sans définition commune ni responsable au niveau de l'entreprise.

**Le dictionnaire de données de deux attributs** (0,5 pt) : le dictionnaire décrit chaque donnée par son nom, sa définition, son type et son format, son domaine de valeurs ou sa règle, sa source et son propriétaire (F07 § 1). Exemple :

| Rubrique | Point de collecte (code du point) | Type de conteneur |
|---|---|---|
| Définition | emplacement unique, à une adresse donnée, où un camion s'arrête pour vider un ou plusieurs conteneurs d'un même client ; un site qui a deux emplacements distincts (cour et quai) a deux points | modèle de conteneur, défini par sa catégorie et son volume |
| Type et format | texte, format unique pour toute l'entreprise (par exemple « PC-agence-numéro », attribué par le système) | code choisi dans une liste fermée de 9 valeurs (« benne 30 m3 », « bac 770 L »…), volume en m3 ou en litres déduit du code |
| Règle | unique ; obligatoire ; non réutilisable ; rattaché à un client et à une adresse complète et contrôlée | obligatoire ; aucune saisie libre ; un nouveau type n'est créé que par l'intendant des données |
| Source | créé dans le logiciel métier par l'agence, à la signature du contrat | catalogue des conteneurs tenu par la direction de l'exploitation |
| Propriétaire | direction de l'exploitation | direction de l'exploitation |

**Deux règles de maintien de la qualité** (0,5 pt), parmi :
- **contrôle à la saisie** : adresse vérifiée et complète obligatoire (numéro, voie, commune, position du point), liste fermée des types de conteneurs, code attribué par le système et non par l'agence ;
- **unicité** : avant toute création, recherche d'un point existant pour le même client à la même adresse ; fusion des doublons existants par l'intendant ;
- **cohérence conteneur – capteur** : le retrait d'un conteneur oblige à détacher son capteur ou à le rattacher au conteneur de remplacement, dans la même opération ;
- **responsabilités** : un propriétaire (la direction de l'exploitation) et un intendant des données par agence, qui valide les créations et corrige les anomalies ;
- **revue périodique** : contrôle trimestriel des lignes non mises à jour depuis un an et suivi d'indicateurs de qualité (part d'adresses complètes, part de doublons, capteurs rattachés à des conteneurs retirés), avec une cible.

**Réponses tolérées**
- Dimension différente pour un même défaut (adresse incomplète classée en exactitude, codes différents classés en unicité), si le rattachement est justifié.
- Autres attributs du dictionnaire (adresse du point, statut du conteneur, capteur), si les rubriques sont renseignées.
- Définition du point de collecte comme le site du client, si elle est unique et appliquée par toutes les agences.
- Projet de données de référence (gestion des données de référence, écrite en toutes lettres) évoqué en complément.

**Erreurs fréquentes**
- *Défauts listés sans dimension ni conséquence pour l'exploitation* — contextualiser chaque notion (`JUR-T01`).
- *Correction ponctuelle des dix lignes proposée comme solution* — sans règle à la source ni responsable, les défauts reviennent.
- *Dictionnaire de données confondu avec un modèle conceptuel* ; *requête ou modèle de données* — exclus par l'énoncé (`ET-23`).
- *Abréviation « MDM » employée seule* (`ET-13`).
- *Contrôles de la facturation traités* — hors de la question (dossier 3).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| ISO/IEC 25012 (2008), modèle de qualité des données | dimensions de la qualité | `iso_iec_25012` ; F07 § 8.3 ; annexe 2.6 | en vigueur |
| Dictionnaire de données | rubriques d'un attribut | F07 § 1 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | domaines de la qualité, des données de référence et des métadonnées | `dama_dmbok2` ; F07 § 8.2 ; annexe 2.6 | en vigueur |

---

### 2.3 – Les méthodes d'analyse et les outils décisionnels des tournées (4 points)

**Référence au programme**
- §2.2 – Collecter, traiter, analyser et interpréter des données à des fins décisionnelles : `2.2.c` « Méthodologies d'analyse de données (descriptive, exploratoire, prédictive) adaptées au business model », association de trois demandes à trois méthodes, avec les données et une limite, dans une entreprise largement payée au passage ; `2.2.d` « Outils décisionnels : Excel avancé, Power BI, Tableau, etc. », comparaison de trois outils et recommandation, l'informatique décisionnelle étant une démarche et non un outil. Limites : aucun calcul statistique, aucun modèle de prévision à construire, aucun nom de produit ; la chaîne de traitement et les représentations graphiques ne sont pas demandées ; la gestion des compétences n'est pas à traiter.

**Annexes mobilisées** : annexe 2.3 (remplissage de 72 % en 2025 à 69 % en 2027 ; cartons et papiers de 64 % à 57 %, plastiques de 58 % à 51 % ; 20 % et 24 % de passages « à vide » ; 11 % au total, environ 120 000 passages, dont près de 100 000 pour les cartons, papiers et plastiques ; biodéchets à 86 % ; environ 1,1 million de passages ; remplissage mesuré par capteur pour 13 500 conteneurs, déclaré par le chauffeur pour les autres ; conteneurs à capteur aussi peu remplis que les autres ; mesures des capteurs horaires depuis 2024, historique des tournées depuis 2023, pesées et contrats depuis 2009 ; trois demandes ; hypothèse des 1 500 contrats de bureaux ; contrats facturés au passage ; 25 tableurs à macros d'un seul contrôleur, quatre jours par mois, trois semaines de délai, six semaines sans analyse ; 15 rapports standards rigides, à jour chaque matin ; outil en libre-service : environ 50 000 € par an pour 60 utilisateurs, aucun utilisateur formé, aucune définition commune) ; annexe 2.2 (qualité du référentiel, capteurs rattachés à des conteneurs retirés) ; annexe 1.1 (objectif 2 de « QUENTREVAL 2030 », 380 camions, 45 000 conteneurs, logiciel d'optimisation en mode SaaS).

**Barème indicatif (4 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| a-1 | Demande 1 « comprendre ce qui s'est passé » : analyse descriptive (et diagnostique), données (historique des tournées, remplissage, contrats, référentiel), limite (corrélation n'est pas causalité, remplissage déclaré) | 0,5 |
| a-2 | Demande 2 « repérer des profils » : analyse exploratoire (segmentation, recherche de groupes), données (contrats, volumes, fréquences, remplissage observé, activité), limite (couverture des capteurs, qualité du référentiel, profils à interpréter) | 0,5 |
| a-3 | Demande 3 « anticiper les remplissages » : analyse prédictive, données (historique horaire des capteurs, calendrier, historique des tournées), limite (30 % de conteneurs équipés, fiabilité à mesurer, prévision non infaillible) | 0,5 |
| a-4 | Usage des analyses orienté par le mode de facturation (question posée) et méthodes situées l'une par rapport à l'autre : moins de passages réduit les coûts mais aussi le chiffre d'affaires facturé au passage ; offres à revoir | 0,5 |
| b-1 | Comparaison des trois outils selon quatre critères, avec les faits de l'annexe | 1,5 |
| b-2 | Recommandation (outil en libre-service, à titre principal, avec les rapports standards pour l'opérationnel) et ses conditions de réussite (données préparées et définitions communes, référentiel fiabilisé, formation, gouvernance, rôle du contrôleur) | 0,5 |

**Réponse attendue**

*2.3 a) – Trois demandes, trois méthodes*

| Demande | Méthode | Données mobilisées | Une limite |
|---|---|---|---|
| 1. Comprendre ce qui s'est passé (baisse du remplissage des cartons, papiers et plastiques depuis 2025) (0,5 pt) | **descriptive**, prolongée par une analyse diagnostique : agréger, comparer et décomposer (par agence, client, activité, mois) pour dire **ce qui s'est passé** et où | historique des tournées depuis 2023 (passages, remplissage déclaré), mesures des capteurs, contrats (activité, fréquence, date de signature), référentiel des points de collecte | **corrélation n'est pas causalité** : si la baisse coïncide avec les 1 500 contrats de bureaux, cela ne prouve pas qu'ils en sont la cause ; il faut comparer, à fréquence égale, les bureaux et les autres clients, et vérifier les autres explications (saisonnalité, baisse d'activité des clients, conteneurs agrandis). Autre limite : pour 70 % des conteneurs, le remplissage est **déclaré par le chauffeur** en quarts, donc approximatif |
| 2. Repérer des profils de clients (0,5 pt) | **exploratoire** : rechercher, sans hypothèse posée à l'avance, des groupes de clients aux comportements semblables (segmentation, fouille de données) : conteneurs surdimensionnés, passages trop fréquents, clients qui débordent | contrats (type et volume des conteneurs, fréquence prévue, activité), remplissage observé (capteurs, déclarations), pesées des clients collectés un par un, historique des débordements (photographies) | les profils dépendent de la **qualité des données** (doublons, types de conteneurs en saisie libre, capteurs rattachés à des conteneurs retirés : annexe 2.2) et de la part de conteneurs équipés ; un groupe n'a de sens que s'il est interprété avec l'exploitation et les commerciaux |
| 3. Anticiper les remplissages (0,5 pt) | **prédictive** : estimer, à partir de l'historique, le remplissage de chaque conteneur le lendemain, pour planifier les passages là où il le faut (le passage à une recommandation automatique des tournées relève de l'analyse prescriptive) | mesures horaires des capteurs depuis 2024, calendrier (jours ouvrés, saisons, fêtes), historique des tournées et des pesées, activité du client | seuls **30 % des conteneurs** (environ 13 500) ont un capteur, et depuis peu : pour les autres, la prévision s'appuie sur des déclarations approximatives ; une prévision **n'est pas infaillible** (événement inhabituel chez le client) : elle doit être mesurée (part des conteneurs prévus pleins effectivement pleins) et laisser un recours aux agences ; une erreur coûte un débordement et une réclamation |

**Des méthodes adaptées au modèle d'affaires** (0,5 pt) : les trois méthodes se suivent, de la question « que s'est-il passé ? » (descriptive) à « quels groupes se dessinent ? » (exploratoire) puis à « que va-t-il se passer ? » (prédictive) (F08 § 2). Elles servent l'objectif 2 de « QUENTREVAL 2030 » : environ 120 000 passages « à vide » en 2027, dont près de 100 000 pour les cartons, papiers et plastiques, sont autant de kilomètres et d'heures de camion à économiser. Mais **la plupart des contrats sont facturés au passage** : passer moins souvent réduit les coûts **et** le chiffre d'affaires. L'analyse doit donc être reliée à l'offre (fréquence ajustée, facturation à la levée réellement utile ou au poids, conteneur mieux dimensionné) et conduite avec la direction commerciale, comme le demande M. BALANDRAC.

*2.3 b) – Trois outils comparés*

**Comparaison** (1,5 pt), quatre critères parmi ceux-ci (outils présentés en principe, sans produit : F08 § 6) :

| Critère | Tableurs à macros | Rapports standards du logiciel d'optimisation | Outil décisionnel en libre-service |
|---|---|---|---|
| Sources de données croisées | exports du logiciel métier et du logiciel d'optimisation, sans les capteurs | données des tournées seulement : ni pesées, ni contrats, ni capteurs | logiciel métier, logiciel d'optimisation et plateforme des capteurs : les trois demandes deviennent possibles |
| Autonomie et souplesse | souples, mais pour une seule personne | aucune : 15 rapports prédéfinis, non modifiables | élevée : les responsables d'agence construisent leurs analyses et descendent dans le détail |
| Fraîcheur des résultats | trois semaines après la fin du mois, quatre jours de travail mensuel | chaque matin | rafraîchissement automatique, quotidien ou plus fréquent |
| Fiabilité, traçabilité et dépendance | dépendance à une personne (six semaines sans analyse en 2027), formules et macros non documentées, versions multiples | fiables mais limités au périmètre de l'éditeur | dépend de définitions communes et de données préparées ; sans elles, chaque utilisateur calcule « son » taux de remplissage |
| Coût et charge | faible coût apparent, mais quatre jours par mois et un risque élevé | inclus dans l'abonnement SaaS | environ 50 000 € par an pour 60 utilisateurs, plus la préparation des données et la formation (aucun utilisateur formé) |

Conclusion de la comparaison : les tableurs ne passent pas à l'échelle et concentrent le savoir sur une personne ; les rapports standards sont fiables mais aveugles aux pesées, aux contrats et aux capteurs ; l'outil en libre-service est le seul qui réponde aux trois demandes, à condition d'être gouverné.

**Recommandation et conditions de réussite** (0,5 pt) : retenir l'**outil décisionnel en libre-service** comme outil principal d'analyse des tournées, en conservant les **rapports standards** pour le suivi opérationnel quotidien des tournées, et abandonner progressivement les tableurs à macros. Conditions :
- **l'informatique décisionnelle est une démarche, pas un outil** : un jeu de données préparé et partagé (alimenté par le logiciel métier, le logiciel d'optimisation et les capteurs) et des **définitions communes** (taux de remplissage, passage « à vide ») documentées, avant d'ouvrir l'outil aux 60 utilisateurs ;
- **un référentiel fiabilisé** (question 2.2) : sans points de collecte uniques ni rattachement exact des capteurs, les analyses seront fausses ;
- **la formation** des responsables d'agence et une montée en charge progressive (direction de l'exploitation et quelques agences pilotes, puis toutes) ;
- **une gouvernance** : droits d'accès par agence, indicateurs certifiés distingués des analyses personnelles, propriétaire des données d'exploitation ;
- **le rôle de M. TRESSAUD** évolue : sa connaissance des analyses est précieuse ; il devient référent de l'outil et garant des définitions, et ses tableurs sont documentés avant d'être abandonnés.

**Réponses tolérées**
- Demande 1 rattachée à une analyse « diagnostique », présentée comme variante de l'exploratoire, si la dimension descriptive est vue.
- Demande 3 rapprochée de l'analyse prescriptive (recommander les passages), si la prévision est d'abord identifiée.
- Autres critères pertinents : sécurité et droits d'accès, montée en charge, capacité à partager les résultats, adoption par les utilisateurs.
- Recommandation d'un entrepôt de données alimentant l'outil, si elle est présentée comme une condition et non comme une réponse à la place de la comparaison.
- Recommandation d'une phase pilote avant l'abonnement pour 60 utilisateurs.

**Erreurs fréquentes**
- *Corrélation présentée comme causalité* (`ET-26`) : conclure que les contrats de bureaux expliquent la baisse sans le vérifier ; les données d'avant ne s'extrapolent pas sans précaution (`JUR-D06`).
- *Informatique décisionnelle réduite à un outil* (`ET-05`, `JUR-D02`) : choisir l'outil sans données préparées, définitions communes ni formation.
- *Science des données confondue avec l'informatique décisionnelle* (`ET-25`) ou *prévision présentée comme infaillible*.
- *Modèle de prévision décrit techniquement* ou *calcul statistique* — exclus par l'énoncé.
- *Modèle d'affaires oublié* : réduire les passages sans voir l'effet sur le chiffre d'affaires facturé au passage.
- *Nom de produit cité comme solution* — exclu par l'énoncé.

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Méthodes d'analyse descriptive, exploratoire, prédictive (et prescriptive) | définitions et choix | F08 § 2 | notion de cours |
| Corrélation et causalité | prudence d'interprétation | F08 § 7 ; `erreurs_types.md` | notion de cours |
| Outils décisionnels : tableur avancé, outils en libre-service, informatique décisionnelle comme démarche | fonctions, limites, critères de choix | F08 § 1 et 6 | notion de cours |

---

### 2.4 – Le cycle de vie et la gouvernance des données des tournées (2 points)

**Référence au programme**
- §2.3 – Élaborer et piloter la gouvernance stratégique des données : `2.3.b` « Étapes du cycle de vie des données : création, stockage, usage, archivage, suppression », appliquées à deux catégories de données des tournées à partir des usages et des durées données comme faits ; `2.3.c` « Gouvernance de l'information : rôles, responsabilités, référentiels (ex. : DAMA-DMBOK) », attribution des rôles de propriétaire, d'intendant et de dépositaire. Limites : RGPD en principe d'après l'annexe 2.6, sans fondement des traitements, sans droits des personnes, sans qualification des parties, sans formalité ni sanction ; aucun droit du travail ; aucune donnée de santé ; les risques des caméras embarquées et la sobriété du stockage relèvent du dossier 3.

**Annexes mobilisées** : annexe 2.4 (positions toutes les 30 secondes, conservées sans limite depuis 2023, plus de 100 millions par an, utilisées dans les trois mois des réclamations, puis seulement kilomètres et durées ; photographies, environ 1,1 million par an, sans limite, utilisées dans les trois mois ; images des caméras de dix camions, durée réglée par défaut par le fournisseur ; pesées sans limite, à conserver aussi longtemps que les factures ; fichiers des clients sans règle ; environ 3 000 tableurs ; personne ne décide ; données des chauffeurs, des équipiers, de passants et des contacts ; aucune donnée de santé) ; annexe 2.6 (RGPD, DAMA-DMBOK) ; annexe 1.1 (logiciel métier, logiciel d'optimisation en mode SaaS, application embarquée, ponts-bascules, 700 chauffeurs et équipiers, DSI de 28 personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Étapes du cycle de vie rappelées et appliquées à deux catégories de données des tournées, de la création à la suppression, avec des durées fondées sur les usages de l'annexe, les copies dans les tableurs et le principe de conservation limitée | 1 |
| 2 | Rôles de propriétaire, d'intendant et de dépositaire attribués au sein de QUENTREVAL (propriétaire et intendant d'après le DAMA-DMBOK, dépositaire comme notion de cours) ; l'instance qui décide est appréciée en complément | 1 |

Deux catégories traitées à chaque étape et les trois rôles demandés suffisent pour la note entière ; les autres catégories sont appréciées en complément.

**Réponse attendue**

**Le cycle de vie de deux catégories de données** (1 pt) : les données passent par cinq étapes, **création, stockage, usage, archivage et suppression** (F07 § 8.4) ; pour chaque catégorie, on fixe une durée d'usage courant, une durée de conservation, un sort final et un responsable. Aujourd'hui, le cycle s'arrête à l'usage : tout est gardé « sans limite », personne ne décide, et des copies circulent dans environ 3 000 tableurs. Exemple, avec des durées illustratives à arrêter par les propriétaires :

| Étape | Positions des camions | Photographies des conteneurs |
|---|---|---|
| Création | boîtier de géolocalisation, toutes les 30 secondes, rattachées à la tournée et au chauffeur | application embarquée, au passage, rattachées au point de collecte |
| Stockage | logiciel d'optimisation des tournées (SaaS), chez l'éditeur | serveurs du logiciel métier |
| Usage | suivi en direct par les agences ; réponse aux réclamations des clients, déposées dans les trois mois | preuve du passage et litiges, dans les trois mois |
| Archivage | au-delà de trois mois, seules les données agrégées sont gardées (kilomètres et durées par tournée), seules utilisées par l'exploitation ; les positions liées à une réclamation en cours sont conservées jusqu'à son règlement | photographies liées à un litige ouvert conservées jusqu'à son règlement |
| Suppression | positions détaillées supprimées au-delà de trois mois, purge programmée et tracée, y compris dans les copies (tableurs) ; fin de la conservation sans limite (plus de 100 millions de positions par an) | supprimées au-delà de trois mois, sauf litige ; fin de la conservation sans limite (environ 1,1 million par an) |

Les positions se rapportent aux chauffeurs et aux équipiers : ce sont des données personnelles, que le RGPD veut limitées à ce qui est nécessaire et **conservées pendant une durée limitée** (annexe 2.6) ; garder sans limite des positions toutes les 30 secondes ne correspond à aucun usage constaté. Pour les **pesées**, la durée est celle des factures, fixée par la direction financière : archivage en lecture seule après la période d'usage courant, puis suppression au terme. Pour les **images des caméras** en test, la durée doit être **choisie** par un propriétaire, et non laissée au réglage par défaut du fournisseur. Pour les **fichiers des clients**, les contacts des clients partis sont supprimés dans un délai fixé.

**Les rôles de la gouvernance des données** (1 pt) : le DAMA-DMBOK, référentiel de bonnes pratiques et non norme (annexe 2.6 ; F02 § 1), place la gouvernance au centre de la gestion des données et distingue celui qui **décide** des données de celui qui les **tient** au quotidien (F07 § 8.1 et 8.2) ; le dépositaire, notion de cours qui ne figure pas dans l'annexe 2.6, en assure la **garde technique**. Répartition proposée, illustrative et non normative :
- **propriétaires** (décident des définitions, de la qualité attendue, des accès, des durées et des suppressions) : le **directeur de l'exploitation**, M. BALANDRAC, pour les positions, les photographies, les images des caméras et les tournées ; la **direction financière** pour les pesées facturées ; la **direction commerciale** pour les fichiers des clients ;
- **intendants des données** (appliquent les règles au quotidien : dictionnaire, contrôles de qualité, déclenchement des purges, recensement et nettoyage des copies dans les tableurs) : un référent par agence pour les données d'exploitation, coordonnés au siège (par exemple par le contrôleur de gestion de l'exploitation ou une personne de la DSI chargée des données) ;
- **dépositaires** (stockent, sécurisent, sauvegardent et exécutent les archivages et les suppressions décidés, sans décider de l'usage) : la **DSI** de M. CASTERMONT pour le logiciel métier et les dossiers partagés ; l'**éditeur du logiciel d'optimisation** et le **fournisseur des caméras** pour les données qu'ils hébergent, la DSI veillant à ce que leurs réglages de conservation appliquent les durées décidées ;
- **une instance** (comité des données, réuni chaque trimestre, présidé par un membre de la direction) arbitre les durées, les réutilisations et les définitions communes ; le délégué à la protection des données, s'il est désigné, est consulté sur les données personnelles, sans être propriétaire des données (F15 § 1).

**Réponses tolérées**
- Autres catégories traitées (pesées, images des caméras, fichiers des clients), si chaque étape est renseignée.
- Durées différentes, si elles sont justifiées par les usages de l'annexe (trois mois pour les réclamations et les litiges).
- Anonymisation ou agrégation des positions au-delà de trois mois au lieu de leur suppression, si les données gardées ne permettent plus de retrouver le chauffeur.
- Responsable des données de l'entreprise (*Chief Data Officer*) proposé pour coordonner les intendants, à titre illustratif.
- Présidente de QUENTREVAL proposée pour présider l'instance.

**Erreurs fréquentes**
- *Cycle de vie réduit à l'archivage* ou *durées fixées sans lien avec les usages de l'annexe*.
- *Conservation illimitée défendue « au cas où »* — contraire à une gestion du cycle de vie et au principe de conservation limitée.
- *DSI présentée comme propriétaire des données* : elle en est dépositaire ; *délégué à la protection des données présenté comme propriétaire ou responsable de la sécurité* (`ET-29`).
- *Gouvernance réduite à un outil ou à la seule conformité au RGPD*.
- *Analyse juridique* (fondement des traitements, droits des personnes, surveillance des salariés) ou *analyse des risques des caméras* — exclues par l'énoncé (`JUR-T07`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Cycle de vie des données | création, stockage, usage, archivage, suppression | F07 § 8.4 | notion de cours |
| DAMA-DMBOK, 2e édition (2017), révision lancée en 2024 | gouvernance au centre de onze domaines ; propriétaire et intendant | `dama_dmbok2` ; F07 § 8.1 et 8.2 ; annexe 2.6 | en vigueur |
| Règlement (UE) 2016/679 (RGPD), applicable depuis le 25/05/2018 | finalités, minimisation, conservation limitée, sécurité, en principe | `rgpd` ; F15 § 1 ; annexe 2.6 | en vigueur |

---

### 2.5 – Le tableau de bord du système d'information pour le comité de suivi (2 points)

**Référence au programme**
- §3.1 – Concevoir, construire et exploiter des outils de pilotage de la performance (budgets, indicateurs, tableaux de bord) : `3.1.d` « Construction et suivi de tableaux de bord SI (KPI, équilibrage performance / risques / coûts) », critique d'un reporting limité aux coûts et aux tickets, structure d'un tableau de bord du SI pour le comité de suivi et quatre indicateurs complets. Limites : aucune analyse d'écarts, aucun calcul de coûts complets, aucun calcul exigeant une calculatrice ; la politique de sécurité et le numérique responsable relèvent du dossier 3 ; la relation entre la DSI et le fonds relève du dossier 1.

**Annexes mobilisées** : annexe 2.5 (dépenses de 6,6 M€ en 2026 et 7,0 M€ en 2027, environ 2,9 % du chiffre d'affaires, par nature ; tickets reçus 9 600 puis 10 800, résolus 9 400 puis 10 500 ; interruptions du logiciel d'optimisation et de l'application embarquée vers 5 h, non mesurées, tournées sur papier ; aucun recensement des incidents de sécurité ni liste des risques ; aucun suivi des projets ; satisfaction jamais mesurée ; demande de Mme ROSTERVAL : tableau équilibré, cinq minutes, huit indicateurs au plus, cible et tendance, chaque comité trimestriel) ; annexe 1.1 (comité de suivi trimestriel, objectifs de « QUENTREVAL 2030 », 22 agences, 380 camions, DSI de 28 personnes).

**Barème indicatif (2 pts)**

| Sous-question / item | Attendu | Points |
|---|---|---|
| 1 | Reporting actuel apprécié avec les chiffres de l'annexe : moyens seulement, nombre de tickets ambigu, ni performance, ni risques, ni projets, ni cibles | 0,5 |
| 2 | Structure équilibrant performance, risques et coûts : perspectives, huit indicateurs au plus, cible, tendance et seuil d'alerte, responsable, rythme trimestriel, détail mensuel à la DSI | 0,5 |
| 3 | Quatre indicateurs complets (formule, source, fréquence, cible, axe), couvrant performance, risques et coûts, chacun relié à un constat de l'annexe (0,25 par indicateur) | 1 |

**Réponse attendue**

**Le reporting actuel** (0,5 pt) : un tableau de bord du SI est un **ensemble restreint d'indicateurs**, reliés aux objectifs, assortis de cibles, de seuils d'alerte et de responsables, présentés pour décider (F08 § 3 ; F09 § 4.1). La page actuelle n'en est pas un :
- elle ne mesure que des **moyens** : des dépenses par nature (7,0 M€ en 2027, environ 2,9 % du chiffre d'affaires) et des volumes de tickets, sans cible ni lien avec le plan ;
- le **nombre de tickets** est ambigu : une hausse de plus de 10 % (de 9 600 à 10 800) peut traduire plus de pannes ou plus d'usages ; il ne dit ni le délai de résolution ni la satisfaction, jamais mesurée ;
- elle ignore la **performance** qui compte pour l'exploitation : les interruptions au départ des camions, vers 5 h, ne sont ni comptées ni mesurées, et les tournées partent sur papier ;
- elle ignore les **risques** (aucun incident de sécurité recensé, aucune liste des risques) et l'**avancement des projets** de « QUENTREVAL 2030 ».
C'est un reporting de coûts, non un outil de pilotage : il ne répond pas à la question du fonds, « le SI tient-il et sert-il le plan ? » (F09 § 4.3).

**La structure du tableau de bord** (0,5 pt) : une page, **huit indicateurs au plus**, organisée selon les perspectives du tableau de bord prospectif appliqué au SI (F09 § 4.1), qui équilibrent :
- **coûts** (contribution à l'entreprise) : ce que coûte le SI rapporté à l'activité, et la part consacrée aux projets du plan ;
- **performance** (utilisateurs, excellence opérationnelle et orientation vers le futur) : disponibilité des applications critiques pour l'exploitation, résolution des demandes, satisfaction, avancement des projets du plan ;
- **risques** (excellence opérationnelle et gouvernance) : incidents de sécurité, traitement des risques majeurs.
Chaque indicateur porte sa **valeur, sa cible, sa tendance** (flèche sur quatre trimestres) et un **seuil d'alerte** (code couleur), avec un **responsable** et, en cas d'alerte, l'action décidée. Le tableau est présenté à **chaque comité de suivi trimestriel** ; la DSI suit chaque mois un tableau de pilotage plus détaillé, dont il est tiré.

Les axes des indicateurs ci-dessous reprennent ceux du tableau de bord prospectif (financier, client, processus, apprentissage) et, pour la liste des risques, l'axe de gouvernance.

**Quatre indicateurs** (1 pt, 0,25 par indicateur complet et justifié), parmi :

| Axe | Indicateur | Formule | Source | Fréquence | Cible | Constat de l'annexe 2.5 |
|---|---|---|---|---|---|---|
| processus | Disponibilité des applications critiques de la collecte | minutes de fonctionnement du logiciel d'optimisation et de l'application embarquée entre 4 h et 20 h / minutes prévues sur la même plage × 100 | supervision des applications et journal des incidents de la DSI | mensuelle, présentée chaque trimestre | au moins 99,5 % chaque mois et aucune tournée partie sur papier faute d'application | interruptions vers 5 h, non mesurées |
| client | Part des tickets résolus dans le délai convenu | tickets résolus dans le délai fixé pour leur priorité / tickets reçus × 100 | outil de gestion des tickets | mensuelle, présentée chaque trimestre | au moins 90 % fin 2028 | tickets comptés sans délai ni priorité |
| financier | Dépenses du SI rapportées au chiffre d'affaires | dépenses du SI des douze derniers mois / chiffre d'affaires des douze derniers mois × 100 | progiciel de gestion intégré | trimestrielle | au plus 3 % (environ 2,9 % en 2027) pendant la mise en œuvre du plan | dépenses présentées sans rapport à l'activité ni cible |
| processus | Nombre d'incidents de sécurité, dont incidents ayant arrêté la collecte ou exposé des données | nombre d'incidents de sécurité recensés sur le trimestre, dont nombre d'incidents ayant arrêté une agence ou exposé des données | registre des incidents de sécurité, à créer par la DSI | mensuelle, présentée chaque trimestre | tous les incidents recensés et analysés dès le troisième trimestre 2028 ; aucun incident ayant arrêté une agence plus d'une demi-journée | incidents non recensés |
| gouvernance | Part des risques majeurs du SI dotés d'un plan de traitement à jour | risques majeurs dotés d'un plan de traitement revu dans le trimestre / risques majeurs recensés × 100 | liste des risques du SI tenue par la DSI | trimestrielle | liste établie fin 2028 ; 100 % des risques majeurs traités ou acceptés par la direction en 2029 | aucune liste des risques |
| apprentissage | Part des projets du plan dont les jalons du trimestre sont tenus | projets du plan ayant atteint leurs jalons du trimestre / projets du plan en cours × 100 | portefeuille des projets de la DSI | trimestrielle | au moins 80 % | aucun suivi de l'avancement des projets |

Le nombre de tickets n'est pas retenu comme indicateur de performance : il devient un indicateur de suivi à la DSI, rapporté au nombre d'utilisateurs.

**Réponses tolérées**
- Autres indicateurs complets et reliés à l'annexe : satisfaction des utilisateurs des agences (note moyenne d'une enquête semestrielle), durée moyenne de rétablissement des applications critiques, part des dépenses du SI consacrées aux projets du plan, coût du SI par camion ou par client.
- Perspectives nommées comme les axes du tableau de bord prospectif (financier, clients, processus internes, apprentissage), si performance, risques et coûts sont couverts.
- Indicateur d'incidents classé en gouvernance, ou indicateur de projets classé en processus, si le choix est justifié.
- Un indicateur environnemental, social ou de gouvernance ajouté, au titre du reporting demandé par le fonds, s'il reste dans la limite de huit.

**Erreurs fréquentes**
- *Indicateurs génériques ou seulement techniques* (`ET-18`), *sans les cinq champs ni justification* ; ne pas distinguer performance et qualité du SI (`JUR-A02`).
- *Tableau de bord limité aux coûts*, ou *plus de huit indicateurs*, contre la demande de Mme ROSTERVAL.
- *Nombre de tickets présenté comme une mesure de la performance*.
- *Analyse d'écarts budgétaires* ou *coûts complets* — exclus par l'énoncé.
- *Constats cités sans les chiffres de l'annexe* (`JUR-T08`).

**Références**

| Référence | Contenu mobilisé | Id `referentiels_dates.yaml` / fiche | Statut |
|---|---|---|---|
| Tableau de bord prospectif appliqué aux SI (*IT Balanced Scorecard*), Van Grembergen, 2001 | perspectives : contribution à l'entreprise, orientation vers les utilisateurs, excellence opérationnelle, orientation vers le futur | `van_grembergen_it_bsc` ; F09 § 4.1 | publié (modèle théorique) |
| Tableau de bord du SI, indicateurs à cinq champs, critique d'un reporting | structure, cibles, destinataires, revue | F09 § 4.1 à 4.3 ; F08 § 3 | notion de cours |
