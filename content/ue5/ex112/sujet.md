# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 112

**DOSSIER 1 – ORIENTER, GOUVERNER ET FAIRE ÉVOLUER LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 38, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. TALMARÈNE Habitat est l'office public de l'habitat de la communauté d'agglomération de Talmarène, une ville moyenne du centre-est de la France : c'est un établissement public local à caractère industriel et commercial, dont l'origine remonte à 1929. Il est administré par un conseil d'administration où siègent des élus de l'agglomération, des personnalités qualifiées et des représentants des locataires. Bailleur social, il loue 11 000 logements répartis dans 380 résidences, où vivent environ 24 000 habitants, et il les gère depuis son siège et quatre agences de proximité. En 2027, il a quittancé 58 M€ de loyers, relogé 1 100 ménages et achevé la rénovation énergétique de 350 logements. Il emploie 260 collaborateurs, dont 70 gardiens d'immeubles. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan stratégique « Talmarène Habitat 2032 », adopté par le conseil d'administration en décembre 2027, fixe quatre objectifs. Le premier est de rénover le patrimoine et de réduire les charges énergétiques des locataires. Le deuxième est d'améliorer le service rendu et la proximité, sans laisser de côté les locataires éloignés du numérique. Le troisième est de maîtriser les coûts de gestion et de sécuriser les données et les systèmes. Le quatrième est de conduire un numérique responsable. Le système d'information comprend un progiciel de gestion locative en mode SaaS (contrats de location, quittancement, encaissements, réclamations), un logiciel de gestion des interventions techniques, un outil de gestion du patrimoine, une gestion électronique des documents, un extranet et une application mobile pour les locataires, des tablettes pour les gardiens, un progiciel de gestion intégré pour la comptabilité et les achats, une messagerie et une bureautique en nuage. Les chaufferies collectives et les ascenseurs sont suivis à distance par les plateformes de leurs exploitants. La direction des systèmes d'information compte neuf personnes ; les serveurs, le réseau, les postes de travail et l'assistance aux utilisateurs sont confiés à une entreprise de services du numérique ; les dépenses du système d'information se sont élevées à environ 3,3 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la directrice générale, Mme Laurence BRISSANDRE ; le président du conseil d'administration est M. Alain HAUTBRIAND, vice-président de l'agglomération chargé de l'habitat. La directrice générale vous confie trois travaux : orienter, gouverner et faire évoluer le système d'information (dossier 1) ; organiser, analyser et valoriser les données et piloter les coûts du système d'information (dossier 2) ; auditer, sécuriser et rendre durable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de TALMARÈNE Habitat et chiffres clés

TALMARÈNE Habitat est l'office public de l'habitat de la communauté d'agglomération de Talmarène, ville moyenne du centre-est de la France où se trouve son siège. C'est un établissement public local à caractère industriel et commercial, dont l'origine remonte à 1929. Il est administré par un conseil d'administration où siègent des élus de l'agglomération, des personnalités qualifiées et des représentants des locataires ; ce conseil est présidé par M. Alain HAUTBRIAND, vice-président de l'agglomération chargé de l'habitat. L'office est dirigé par Mme Laurence BRISSANDRE, directrice générale, entourée d'un comité de direction ; le directeur (la directrice) des systèmes d'information, en fonction depuis janvier 2028, en est membre et lui est rattaché(e). L'exercice correspond à l'année civile : l'exercice 2027 est le dernier exercice clos.

**TALMARÈNE Habitat en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Patrimoine | 11 000 logements dans 380 résidences (immeubles collectifs et quelques maisons individuelles) ; environ 24 000 habitants |
| Implantations | le siège, à Talmarène, et quatre agences de proximité : l'agence des Coteaux, l'agence du Plateau, l'agence des Rives et l'agence des Forges |
| Loyers quittancés | 58 M€ |
| Ménages relogés (nouvelles locations) | 1 100 |
| Logements dont la rénovation énergétique a été achevée | 350 |
| Collaborateurs au 31 décembre 2027 | 260, dont 70 gardiens d'immeubles |
| Direction des systèmes d'information (DSI) | 9 personnes, au siège |
| Dépenses du système d'information | environ 3,3 M€ |

**Le système d'information en quelques lignes**

- **Les applications** : un progiciel de gestion locative en mode SaaS, édité par BAILORNE (contrats de location, quittancement, encaissements, réclamations) ; un logiciel de gestion des interventions techniques, du même éditeur, dont un module mobile équipe les tablettes des gardiens ; un outil de gestion du patrimoine ; une gestion électronique des documents ; un extranet et une application mobile pour les locataires ; un progiciel de gestion intégré (PGI) pour la comptabilité et les achats ; une messagerie et une bureautique en nuage.
- **Les systèmes techniques des bâtiments** : les chaufferies collectives et les ascenseurs sont suivis à distance par les plateformes de leurs exploitants.
- **L'exploitation** : les serveurs, le réseau, les postes de travail et l'assistance aux utilisateurs sont confiés à l'entreprise de services du numérique (ESN) TRÉVANSYS.

**Le plan « Talmarène Habitat 2032 » (décembre 2027)**

1. Rénover le patrimoine et réduire les charges énergétiques des locataires.
2. Améliorer le service rendu et la proximité, sans laisser de côté les locataires éloignés du numérique.
3. Maîtriser les coûts de gestion et sécuriser les données et les systèmes.
4. Conduire un numérique responsable.

### ANNEXE 1.2 – Des technologies qui frappent à la porte (note de M. Régis CALMONTEIL, directeur du patrimoine, et témoignages, février 2028)

**A. Les quatre sollicitations reçues en 2027**

| Technologie | Proposée par | Reçue et traitée par | Ce qui a été fait | Effets annoncés ou constatés |
|---|---|---|---|---|
| **Maquette numérique du patrimoine** (« jumeau numérique » des résidences : bâti, équipements, interventions, consommations, consultables en trois dimensions) | un éditeur de plateformes de maquettes, rencontré par un administrateur sur un salon | direction de la maîtrise d'ouvrage | démonstration en juin 2027 ; une quarantaine de résidences rénovées disposent déjà d'une maquette livrée par leurs architectes | selon l'éditeur, les relevés sur place qui précèdent une étude de rénovation passeraient de trois mois à un mois |
| **Capteurs d'humidité et de température dans les logements**, reliés à une **maintenance prédictive des chaufferies** | une jeune pousse | direction du patrimoine | essai gratuit dans 200 logements de deux résidences, accepté en novembre 2027 sans en informer la DSI | un quart des réclamations techniques portent sur l'humidité et les moisissures ; les 120 chaufferies collectives ont connu environ 300 pannes l'hiver dernier ; la jeune pousse annonce un tiers de pannes en moins et des réglages qui réduiraient la consommation de chauffage, donc les charges des locataires |
| **Assistant d'IA générative** répondant aux locataires sur l'extranet et au téléphone, et rédigeant les courriers | BAILORNE, en option de son progiciel | direction de la clientèle | devis demandé ; lors de la démonstration de septembre 2027, l'assistant a confirmé à un « locataire » fictif le passage d'un technicien qui n'était pas programmé | le centre d'appels reçoit environ 70 000 appels par an, dont environ 40 % de questions simples (solde du compte, attestation, date de passage d'un technicien) ; BAILORNE annonce que la moitié de ces appels simples seraient traités sans conseiller |
| **Visite virtuelle des logements à louer** | une société de photographie immobilière | agence des Rives | essai sur 10 logements en 2027 | environ quatre jours du délai de relocation tiennent à l'organisation des visites ; lors de l'essai, 8 candidats sur 10 ont tout de même demandé à visiter le logement |

**B. Constats du directeur du patrimoine**

- Chaque sollicitation a été traitée par la direction qui l'a reçue, sans examen commun ; la DSI n'a été informée d'aucune d'elles.
- L'office ne suit aucune source de veille : l'information arrive au hasard des salons, des visites des fournisseurs et des démarchages. Il ne participe pas aux groupes de travail sur le numérique qu'animent les réseaux professionnels des bailleurs sociaux et n'échange avec aucun autre bailleur sur ces sujets.
- À chaque séance, des administrateurs demandent « ce que font les autres bailleurs » ; le plan « Talmarène Habitat 2032 » ne cite aucune technologie.
- Ma demande : « Je ne veux plus découvrir une technologie par un démarcheur. Il nous faut savoir lesquelles comptent pour nous et les essayer avec méthode. »

**C. Témoignages**

- **Mme Josiane PELLEVRAT, représentante des locataires au conseil d'administration** : « Des capteurs chez nous ? D'accord pour l'humidité, pas pour surveiller notre vie. »
- **Mme Sylvie ORDANCHE, directrice de la clientèle** : « Un robot qui répond la nuit, pourquoi pas. Mais une personne âgée qui appelle veut parler à quelqu'un. »
- **Un technicien de la maîtrise d'ouvrage** : « Les maquettes des architectes sont belles, mais personne ne les met à jour après le chantier. »

Aucune analyse stratégique générale du secteur du logement social et aucun calcul de rentabilité ne sont attendus.

### ANNEXE 1.3 – Le tableau de bord du système d'information présenté au conseil d'administration (extrait du dossier du conseil du 22 juin 2027 et réactions d'administrateurs)

**A. Le tableau présenté au conseil (une fois par an, en juin)**

Le tableau est préparé par la DSI à partir des rapports mensuels de TRÉVANSYS. Il ne comporte ni cible, ni évolution, ni commentaire.

| Indicateur | 2026 |
|---|---|
| Disponibilité des serveurs | 99,8 % |
| Tickets traités par le centre de services | 5 000 |
| Part du budget du système d'information consommée | 98 % |
| Postes de travail | 300 |
| Tablettes | 70 |
| Comptes de messagerie | 290 |
| Volume de stockage utilisé | 40 To |
| Serveurs | 35 |
| Mises à jour installées | 1 200 |
| Courriels reçus | 1,9 million |
| Projets en cours | 9 |
| Virus bloqués | 2 600 |

**B. Réactions d'administrateurs lors de la séance**

- **Mme Josiane PELLEVRAT, représentante des locataires** : « Qu'est-ce que le numérique change pour les locataires qui n'ont pas d'ordinateur ? »
- **Un élu de l'agglomération** : « Quelle est l'empreinte du numérique de l'office ? On nous la demandera. »
- **Une personnalité qualifiée, ancienne dirigeante d'entreprise** : « Comment les risques sont-ils suivis ? On ne nous en parle qu'après un incident. »
- **M. Alain HAUTBRIAND, président** : « Ce tableau ne me dit pas si le numérique sert notre plan. »

**C. Informations disponibles en dehors du tableau (DSI, février 2028)**

- Environ 60 % des ménages locataires ont ouvert un compte sur l'extranet ou l'application ; les autres passent par le téléphone, l'accueil des agences ou le gardien.
- Enquête annuelle de satisfaction de 2027 (2 000 répondants) : part des locataires satisfaits du traitement de leur demande : 80 % pour les demandes faites sur l'extranet ou l'application, 72 % à l'accueil des agences, 64 % par téléphone.
- Il n'existe aucun registre des risques numériques ; les incidents importants de 2027 (annexe 1.5) n'ont été présentés au conseil qu'après coup.
- Aucune mesure de l'empreinte environnementale du numérique de l'office n'a été faite ; les 9 projets en cours ont été décidés sans examen de leurs effets environnementaux.
- Le conseil d'administration se réunit quatre fois par an.

### ANNEXE 1.4 – L'architecture actuelle du système d'information (tableau des applications et constats de la DSI, février 2028)

**A. Les applications et leurs échanges**

| Application | Utilisée par | Données du patrimoine (résidences, logements, équipements) | Échanges avec les autres applications |
|---|---|---|---|
| Progiciel de gestion locative (SaaS, BAILORNE) | agences, direction de la clientèle, comptabilité | logements ressaisis à partir de l'outil de gestion du patrimoine | fichiers transmis chaque nuit au PGI ; connecteur spécifique vers l'extranet ; réclamations techniques ressaisies dans le logiciel des interventions |
| Logiciel de gestion des interventions (BAILORNE) et module mobile des tablettes | techniciens, gardiens, centre d'appels | résidences, logements et équipements ressaisis | bons de commande ressaisis dans le PGI |
| Outil de gestion du patrimoine | directions du patrimoine et de la maîtrise d'ouvrage | saisie d'origine | exports en tableur, chaque mois, vers la maîtrise d'ouvrage |
| Gestion électronique des documents | toutes les directions | — | documents déposés à la main |
| Extranet et application des locataires (développés en 2016 par un prestataire qui a cessé son activité) | locataires | — | connecteur spécifique avec le progiciel, relancé à la main après chaque erreur |
| PGI (comptabilité, achats) | direction administrative et financière | — | fichiers reçus chaque nuit |
| Plateforme de l'exploitant des chaufferies | exploitant | chaufferies décrites par l'exploitant | alertes envoyées par courriel aux techniciens, qui les ressaisissent en interventions |
| Plateforme de l'exploitant des ascenseurs | exploitant | ascenseurs décrits par l'exploitant | alertes envoyées par courriel, ressaisies en interventions |
| Tableurs de la maîtrise d'ouvrage | maîtrise d'ouvrage | programmes de rénovation | aucun |

**B. Constats de la DSI**

- Un logement neuf ou rénové est saisi trois fois : dans l'outil de gestion du patrimoine, dans le progiciel de gestion locative et dans le logiciel des interventions.
- Une vingtaine d'échanges de fichiers ont lieu chaque nuit ; personne n'en a la liste complète.
- Le connecteur entre l'extranet et le progiciel a échoué une trentaine de fois en 2027 ; un seul développeur de la DSI sait le relancer.
- Environ 1 500 alertes des plateformes des exploitants sont ressaisies chaque année dans le logiciel des interventions.
- Les trois projets envisagés (annexe 1.2) ajouteraient chacun leurs propres données : la maquette numérique décrirait de nouveau les résidences et leurs équipements ; la plateforme de la jeune pousse recevrait les mesures des capteurs et émettrait ses propres alertes ; l'assistant d'IA générative devrait lire le compte du locataire, ses réclamations et les interventions programmées.

Aucun schéma technique ni aucun détail technique des échanges ne sont fournis ni attendus.

### ANNEXE 1.5 – Qui répond quand l'extranet tombe ? (chronologie des incidents de 2027 et tableau de suivi des prestataires, DSI, février 2028)

**A. Trois incidents de 2027**

| Date | Incident | Conséquences | Position de BAILORNE | Position de TRÉVANSYS |
|---|---|---|---|---|
| 3 au 5 mai | les tablettes des 70 gardiens sont bloquées trois jours après une mise à jour de leur système, installée par TRÉVANSYS ; le module mobile de BAILORNE ne fonctionne plus | environ 600 interventions notées sur papier puis ressaisies | « Cette mise à jour ne nous a pas été annoncée. » | « La compatibilité du module n'est pas de notre ressort. » |
| 2 et 3 octobre | l'extranet et l'application des locataires sont indisponibles deux jours, en plein quittancement, après une nouvelle version du progiciel qui a rendu le connecteur inopérant | environ 900 appels supplémentaires ; avis d'échéance et paiements en ligne inaccessibles | « Notre progiciel est resté disponible à 100 %. » | « Le connecteur ne figure pas dans notre contrat. » |
| 5 novembre | 1 300 prélèvements rejetés par la banque de l'office : une version du progiciel a modifié le format des prélèvements des mandats enregistrés depuis l'été ; le fichier transite par un serveur d'échange exploité par TRÉVANSYS, non adapté | prélèvements présentés de nouveau douze jours plus tard ; nombreuses réclamations | « Le changement figurait dans nos notes de version. » | « Personne ne nous a demandé d'adapter le serveur. » |

Le connecteur a été rétabli par un développeur de la DSI ; aucun des trois incidents n'a donné lieu à une analyse commune de ses causes.

**B. Tableau de suivi des deux prestataires**

| Élément | BAILORNE (éditeur) | TRÉVANSYS (ESN) |
|---|---|---|
| Périmètre | progiciel de gestion locative en SaaS ; logiciel des interventions et module mobile | serveurs, réseau, postes de travail, tablettes, assistance aux utilisateurs, serveur d'échange |
| Niveau de service mesuré en 2027 | disponibilité du progiciel, mesurée par BAILORNE : 99,9 % pour un engagement de 99,5 % | tickets résolus dans les délais, mesurés par TRÉVANSYS : 96 % pour un engagement de 95 % |
| Instance de suivi | revue trimestrielle avec la direction de la clientèle | comité mensuel avec la DSI |
| Changements | nouvelles versions annoncées huit jours à l'avance à la direction de la clientèle | mises à jour planifiées par TRÉVANSYS et communiquées à la DSI |
| Clause d'audit du contrat | prévue, jamais utilisée | prévue, jamais utilisée |

**C. Constats**

- Les deux prestataires n'ont jamais été réunis ; chaque revue se termine « au vert ».
- Aucun indicateur ne mesure la disponibilité de l'extranet ou des tablettes telle que la vivent les locataires et les gardiens.
- Le connecteur de l'extranet n'entre dans le périmètre d'aucun des deux contrats.

Aucune analyse juridique des contrats n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

### ANNEXE 1.6 – Le projet d'état des lieux sur tablette (note de Mme Agathe MERCANDOT, cheffe de projet de la DSI, février 2028)

**A. Le projet**

- **Aujourd'hui** : l'office réalise environ 2 200 états des lieux par an (1 100 à l'entrée d'un locataire, 1 100 à sa sortie), sur papier, par les 16 chargés de clientèle de proximité des agences. Un état des lieux demande environ 45 minutes sur place, puis 20 minutes de ressaisie au bureau ; les photographies sont parfois prises avec un téléphone personnel. Environ une sortie sur dix donne lieu à une contestation du locataire, souvent faute de photographie.
- **Demain** : une application sur tablette, louée en SaaS à l'éditeur ÉDILORVE, permettra de remplir l'état des lieux pièce par pièce, d'y joindre des photographies, de le faire signer électroniquement par le locataire et le chargé de clientèle et de l'envoyer aussitôt ; elle lira le contrat de location dans le progiciel de BAILORNE et versera l'état des lieux signé dans la gestion électronique des documents. Les tablettes seront fournies par TRÉVANSYS.
- **Calendrier** : cadrage en janvier et février 2028 ; paramétrage en avril et mai ; livraison par ÉDILORVE en juin ; essais en juillet et août ; mise en service en septembre 2028 dans deux agences pilotes, l'agence des Coteaux et l'agence du Plateau ; généralisation en 2029.
- **Acteurs** : la directrice de la clientèle, commanditaire ; la cheffe de projet de la DSI ; ÉDILORVE ; TRÉVANSYS ; deux chargés de clientèle des agences pilotes, volontaires.

**B. Un précédent : l'application des gardiens (2025)**

Le module mobile des interventions a été livré aux gardiens après les seuls tests de l'éditeur, sans essai par les utilisateurs. Les gardiens ont signalé environ 140 anomalies par courriel, sans qu'aucun suivi ne soit tenu ; six mois plus tard, un tiers n'étaient toujours pas corrigées, et plusieurs gardiens étaient revenus au papier.

**C. La situation en février 2028**

- Aucun plan qualité n'a été rédigé. Les exigences ne sont pas écrites : « ce sera comme le papier, en mieux », selon un responsable d'agence.
- Personne n'est désigné pour valider l'application avant la mise en service ; les essais de juillet et août ne sont pas organisés.
- Le contrat d'ÉDILORVE ne prévoit qu'un procès-verbal de livraison.
- La cheffe de projet : « Je ne veux pas revivre 2025. »

Aucun chiffrage du projet n'est fourni ni attendu, et la méthode de projet n'est pas à choisir.

### ANNEXE 1.7 – Ce que savent les gardiens (note de Mme Nadia ROUQUEVILLE, responsable de l'agence des Forges, et témoignages, février 2028)

**A. Constats**

- **Des savoirs de terrain** : l'emplacement des vannes d'arrêt et des compteurs, les accès aux toitures et aux caves, l'historique des fuites, les particularités de chaque chaufferie, les locataires référents de chaque cage d'escalier sont connus des 70 gardiens et des 14 techniciens du patrimoine. Ils sont dans leur mémoire, dans des carnets papier et dans des photographies prises avec leurs téléphones personnels.
- **Une fiche par résidence restée vide** : l'outil de gestion du patrimoine comporte une fiche pour chacune des 380 résidences ; sa rubrique « observations du terrain » est vide pour environ 300 d'entre elles.
- **Des départs proches** : 12 départs en retraite sont prévus d'ici 2030 (9 gardiens et 3 techniciens), dont 4 en 2028.
- **Un savoir perdu** : une nuit de février 2027, une fuite s'est déclarée dans une résidence dont le gardien était parti à la retraite un mois plus tôt ; le technicien d'astreinte a mis environ trois heures à trouver la vanne d'arrêt et 12 logements ont été endommagés.
- **Des tablettes peu utilisées par les plus anciens** : plus de la moitié des gardiens de plus de 55 ans n'utilisent la tablette que pour clôturer les interventions ; ils trouvent l'écran petit et la saisie au clavier lente.

**B. Témoignages**

- **M. Lucien BARTHOLEN, gardien depuis 31 ans, qui part à la retraite en juin 2028** : « Tout est là » (il montre sa tête) « et dans mes carnets. Personne ne m'a jamais rien demandé. »
- **Un technicien d'astreinte** : « La nuit, sans le gardien, je cherche à la lampe. »
- **Une gardienne recrutée en 2026** : « J'ai suivi l'ancien gardien pendant deux semaines. C'était trop court, et je n'ai rien gardé par écrit. »
- **Mme Nadia ROUQUEVILLE** : « Quand un gardien part, ses photos partent avec son téléphone. »

La gestion des compétences n'est pas à traiter.

### ANNEXE 1.8 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Veille technologique | notion de cours | surveillance active et prospective des technologies et de leurs effets sur le modèle de l'organisation, organisée en cycle et tournée vers les décisions ; elle s'oppose à une veille passive qui attend l'information |
| Tableau de bord du système d'information | notion de cours ; IT Balanced Scorecard (Van Grembergen, 2001), modèle théorique | le tableau de bord équilibré appliqué au système d'information l'évalue selon plusieurs perspectives (contribution à l'organisation, utilisateurs, excellence opérationnelle, orientation future) ; les indicateurs environnementaux, sociaux et de gouvernance y sont intégrés aux axes, et non isolés ; chaque indicateur porte une formule, une source, une fréquence et une cible |
| Gouvernance du système d'information | COBIT 2019 (ISACA), référentiel de gouvernance et de management ; ISO/IEC 38500:2024, norme de gouvernance des technologies de l'information | l'organe de direction évalue, oriente et surveille l'usage du système d'information ; le management planifie, construit, exécute et surveille |
| Urbanisation du système d'information | notion de cours | organisation du système d'information en zones, quartiers et îlots faiblement dépendants, reliés par une zone d'échange : une fonction n'est assurée qu'une fois, une donnée de référence a un seul propriétaire ; démarche stratégique, et non simple inventaire |
| IA générative | notion de cours ; règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), en vigueur, application échelonnée | modèle qui produit des contenus nouveaux (réponses, courriers) plausibles mais non garantis exacts ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) |
| Gouvernance de la relation avec les prestataires | notion de cours ; ITIL 4 (PeopleCert), référentiel de gestion des services | instances de suivi à plusieurs niveaux, niveaux de service mesurés, accords entre équipes à l'appui des engagements, gestion des changements, clause d'audit ; le client reste responsable de ce qu'il confie à des tiers |
| Plan qualité d'un projet | notion de cours | document qui fixe les exigences de qualité, l'organisation et les responsabilités, les revues, les tests et la recette, le traitement des anomalies, les critères d'acceptation et les indicateurs ; son application se contrôle tout au long du projet |
| Gestion des connaissances | notions de cours ; modèle SECI (Nonaka et Takeuchi, 1995) | les connaissances tacites tiennent aux personnes, les connaissances explicites sont formalisées ; la gestion des connaissances combine outils, processus et culture ; selon le modèle SECI, la connaissance se crée par des conversions successives entre ces deux formes |
| Données personnelles | règlement (UE) 2016/679 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des locataires, des demandeurs et des salariés sont protégées |

### Travail à faire

Les technologies arrivent à TALMARÈNE Habitat par les démarcheurs, le conseil d'administration reçoit un tableau de bord technique qui ne répond à aucune de ses questions, les applications se répètent et s'échangent des fichiers, l'éditeur et l'ESN se renvoient les incidents, le projet d'état des lieux sur tablette démarre sans plan qualité et les savoirs des gardiens partent avec eux. Mme BRISSANDRE vous demande d'orienter, de gouverner et de faire évoluer le système d'information. Vous mobiliserez pour cela les annexes 1.1 à 1.8 ainsi que vos connaissances professionnelles.

**1.1 – La veille technologique et l'impact des technologies sur le modèle de l'office (3,5 points)**

Après avoir défini la veille technologique, proposez, à partir de l'annexe 1.2, un dispositif de veille pour TALMARÈNE Habitat : son cycle, ses sources, ses acteurs et sa diffusion jusqu'aux décisions. Classez ensuite les quatre technologies selon leur impact sur le modèle de l'office (service rendu aux locataires, coûts de gestion, charges des locataires, métiers), puis retenez-en deux à expérimenter en justifiant votre choix. Aucune analyse stratégique générale du secteur ni aucun calcul de rentabilité ne sont attendus.

**1.2 – Le tableau de bord du système d'information du conseil d'administration (3 points)**

Relevez, à partir de l'annexe 1.3, trois limites du tableau de bord présenté au conseil d'administration. Proposez ensuite la structure d'un tableau de bord du système d'information destiné au conseil, qui intègre les dimensions environnementale, sociale et de gouvernance, et trois indicateurs, un par dimension, précisés chacun par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune mesure de l'empreinte du numérique ni aucun indicateur de coûts détaillé ne sont demandés.

**1.3 – L'architecture du système d'information et les technologies émergentes (2,5 points)**

Après avoir défini l'urbanisation du système d'information, évaluez, à partir de l'annexe 1.4, l'architecture actuelle au regard de ses principes en relevant trois défauts. Proposez ensuite une architecture cible organisée en zones, qui intègre la maquette numérique, les capteurs et l'assistant d'IA générative, en précisant pour chacun une condition d'intégration. Aucun schéma technique ni aucun détail technique des échanges ne sont demandés.

**1.4 – La gouvernance de la relation avec BAILORNE et TRÉVANSYS (1,5 point)**

Après avoir rappelé ce que recouvre la gouvernance de la relation avec un prestataire, analysez, à partir de l'annexe 1.5, deux défauts de la gouvernance de la relation avec l'éditeur et l'ESN, puis proposez trois mesures de gouvernance d'une relation à plusieurs prestataires. Aucune analyse juridique des contrats n'est attendue et aucune procédure de choix d'un prestataire n'est à organiser.

**1.5 – Le plan qualité du projet d'état des lieux sur tablette (1,5 point)**

Après avoir défini le plan qualité d'un projet, proposez, à partir de l'annexe 1.6, quatre rubriques du plan qualité du projet d'état des lieux sur tablette, appliquées au cas, puis deux dispositifs de contrôle de son application jusqu'à la mise en service de septembre 2028. Aucun chiffrage du projet n'est demandé et la méthode de projet n'est pas à choisir.

**1.6 – Les savoirs des gardiens (2 points)**

Proposez, à partir de l'annexe 1.7, une stratégie de gestion des connaissances de terrain des gardiens et des techniciens, soutenue par le système d'information : ses objectifs, reliés au plan « Talmarène Habitat 2032 », son dispositif, sa gouvernance et son pilotage (rôles et un indicateur), puis deux leviers d'appropriation par les gardiens. La gestion des compétences n'est pas à traiter.
