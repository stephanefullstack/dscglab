# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 105

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (14 points)**

Durée conseillée : 1 h 03 (14 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 35, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en février 2028. VELMORANE Analyses est une société par actions simplifiée fondée en 1994 par M. Bernard VARGNOLLE ; sa famille en détient 65 % du capital et le fonds d'investissement ARDESCAL Partenaires 35 % depuis 2025. Elle exploite neuf laboratoires d'analyses dans l'ouest de la France, dont le laboratoire principal, à Montrévoz, où se trouve son siège : cinq laboratoires historiques et quatre laboratoires rachetés, trois au groupe SOLVÉRIC en 2026 et un laboratoire indépendant en 2027. Ses laboratoires analysent les aliments (microbiologie, contaminants, allergènes), les eaux, les sols et l'air pour 3 200 clients : industriels de l'agroalimentaire, exploitants de réseaux d'eau, bureaux d'études et collectivités. Ils sont accrédités pour la plupart de leurs analyses et n'effectuent aucune analyse médicale. En 2027, VELMORANE Analyses a traité environ 1,4 million d'échantillons, réalisé un chiffre d'affaires de 92 M€ et employé 860 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « VELMORANE 2031 », adopté par le comité stratégique en novembre 2027, fixe quatre objectifs. Le premier est d'intégrer les laboratoires rachetés en harmonisant les méthodes, les outils et les pratiques. Le deuxième est de rendre les résultats plus vite et sous une forme directement exploitable par les clients. Le troisième est de garantir l'intégrité, la confidentialité et la disponibilité des résultats, dont dépendent l'accréditation et la confiance des clients. Le quatrième est de réduire l'empreinte environnementale de l'activité et de répondre aux attentes environnementales, sociales et de gouvernance du fonds et des clients. Le système d'information comprend trois logiciels de gestion de laboratoire (celui des laboratoires historiques, développé par un éditeur en 2008, et les deux logiciels des laboratoires rachetés), qui enregistrent les échantillons, reçoivent les résultats d'environ 400 instruments connectés et éditent les rapports d'essais ; deux progiciels de gestion intégrés (finance, achats, facturation) ; un portail où les clients téléchargent leurs rapports en PDF ; un entrepôt de données construit en 2019 ; une messagerie et une bureautique en nuage. La direction des systèmes d'information compte 24 personnes, au siège et dans les deux plus grands laboratoires ; les dépenses du système d'information se sont élevées à environ 5,5 M€ en 2027.

Vous êtes directeur (directrice) des systèmes d'information depuis janvier 2028, membre du comité de direction et rattaché(e) à la présidente, Mme Hélène VARGNOLLE, fille du fondateur ; le directeur des opérations des laboratoires est M. Didier CAMPERNOT. La présidente vous confie trois travaux : planifier, cartographier et conduire l'évolution du système d'information (dossier 1) ; organiser, analyser et gouverner les données et piloter la performance du système d'information (dossier 2) ; auditer, sécuriser et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de VELMORANE Analyses et chiffres clés

VELMORANE Analyses est une société par actions simplifiée fondée en 1994 par M. Bernard VARGNOLLE. Son capital est détenu à 65 % par la famille VARGNOLLE et, depuis 2025, à 35 % par le fonds d'investissement ARDESCAL Partenaires, qui siège à son comité stratégique. Son siège est à Montrévoz, dans l'ouest de la France, où se trouve aussi son laboratoire principal. Elle est présidée par Mme Hélène VARGNOLLE, fille du fondateur ; M. Didier CAMPERNOT dirige les opérations des laboratoires. Le directeur (la directrice) des systèmes d'information, en fonction depuis janvier 2028, est membre du comité de direction et rattaché(e) à la présidente. L'exercice correspond à l'année civile : l'exercice 2027, clos le 31 décembre 2027, est le dernier exercice clos.

**Les neuf laboratoires**

| Laboratoires | Nombre | Origine |
|---|---|---|
| Laboratoires historiques | 5, dont le laboratoire principal de Montrévoz | historiques |
| Laboratoires rachetés au groupe SOLVÉRIC | 3 | rachetés en 2026 |
| Laboratoire indépendant racheté | 1 | racheté en 2027 |
| **Total** | **9** | |

Les laboratoires analysent les aliments (microbiologie, contaminants, allergènes), les eaux, les sols et l'air. Ils sont accrédités pour la plupart de leurs analyses et n'effectuent aucune analyse médicale.

**VELMORANE Analyses en quelques chiffres (2027)**

| Donnée | Valeur |
|---|---|
| Échantillons traités | environ 1,4 million |
| Clients | 3 200 : industriels de l'agroalimentaire, exploitants de réseaux d'eau, bureaux d'études et collectivités |
| Chiffre d'affaires | 92 M€ |
| Salariés | 860 |
| Direction des systèmes d'information (DSI) | 24 personnes, au siège et dans les deux plus grands laboratoires |
| Dépenses du système d'information | environ 5,5 M€ |

**Le système d'information en quelques lignes**

- trois logiciels de gestion de laboratoire : celui des laboratoires historiques, développé par un éditeur en 2008, et les deux logiciels des laboratoires rachetés ; ils enregistrent les échantillons, reçoivent les résultats d'environ 400 instruments connectés et éditent les rapports d'essais ;
- deux progiciels de gestion intégrés (finance, achats, facturation) ;
- un portail où les clients téléchargent leurs rapports en PDF ;
- un entrepôt de données construit en 2019 ;
- une messagerie et une bureautique en nuage.

**Le plan « VELMORANE 2031 » (novembre 2027)**

1. Intégrer les laboratoires rachetés en harmonisant les méthodes, les outils et les pratiques.
2. Rendre les résultats plus vite et sous une forme directement exploitable par les clients.
3. Garantir l'intégrité, la confidentialité et la disponibilité des résultats, dont dépendent l'accréditation et la confiance des clients.
4. Réduire l'empreinte environnementale de l'activité et répondre aux attentes environnementales, sociales et de gouvernance du fonds et des clients.

### ANNEXE 3.1 – L'intégrité des résultats (extraits de la lettre de mission de l'auditrice interne et premiers éléments, janvier 2028)

**A. Extraits de la lettre de mission (lundi 17 janvier 2028)**

- **Mandant** : Mme Hélène VARGNOLLE, présidente. **Auditrice** : Mme Agnès MALVERDIN, auditrice interne, rattachée à la présidente, assistée d'un ingénieur de la DSI qui n'administre aucun logiciel de gestion de laboratoire.
- **Objet** : apprécier si l'intégrité des résultats d'analyse est maîtrisée dans les neuf laboratoires, de l'acquisition du résultat par l'instrument à la diffusion du rapport d'essais au client.
- **Calendrier** : travaux sur le terrain du lundi 6 mars au vendredi 28 avril 2028 ; restitution au comité de direction le lundi 15 mai 2028.
- **Limites** : la conformité aux exigences de l'accréditation n'est pas analysée ; la mission n'est pas un audit légal ; aucun test technique de sécurité n'est prévu.
- La présidente demande au directeur (à la directrice) des systèmes d'information de proposer la méthodologie de la mission avant son lancement.

**B. Le parcours d'un résultat (description de la direction qualité)**

L'instrument mesure l'échantillon et son logiciel calcule une valeur. Cette valeur rejoint le logiciel de gestion de laboratoire du laboratoire, par une liaison automatique ou par une autre voie. Un second technicien, ou le responsable du poste d'analyse, procède à la validation technique ; un cadre habilité procède ensuite à la validation finale du rapport d'essais. Le logiciel édite le rapport en PDF, qui est publié sur un portail clients, envoyé par courriel, ou les deux selon les laboratoires. Une erreur découverte après la diffusion donne lieu à une correction et à un rapport réédité.

**C. Premiers éléments recueillis par l'auditrice**

| N° | Élément |
|---|---|
| 1 | **Le signalement d'un client** : en octobre 2027, un industriel de l'agroalimentaire a reçu deux versions d'un même rapport ; le résultat du dosage d'un contaminant dans un lot de conserves avait été modifié trois jours après la validation. Le rapport réédité portait le même numéro que l'original ; ni l'auteur ni le motif de la modification n'y figuraient, et personne n'a su les retrouver. |
| 2 | **Des droits larges** : dans le logiciel de gestion de laboratoire des trois laboratoires rachetés au groupe SOLVÉRIC, 85 des 120 utilisateurs, techniciens compris, peuvent modifier un résultat validé ; le logiciel ne conserve que la dernière valeur. |
| 3 | **Une piste d'audit jamais consultée** : le logiciel des laboratoires historiques enregistre depuis 2008 chaque modification (ancienne et nouvelle valeur, auteur, date et heure) ; personne ne consulte ce journal. Il compte environ 2 000 modifications de résultats déjà validés en 2027, « pour la plupart des corrections de saisie », selon les chefs de service. |
| 4 | **Une validation par l'analyste** : dans quatre petits laboratoires, le soir et le samedi, le technicien qui a réalisé l'analyse valide lui-même le résultat ; c'est le cas d'environ 15 % des résultats de ces laboratoires en 2027. |
| 5 | **Des transferts par clé USB** : au laboratoire racheté en 2027, une douzaine d'instruments anciens, en plus de ceux qui sont reliés au logiciel de gestion de laboratoire, n'ont aucune liaison : leurs résultats sont copiés sur une clé USB puis importés ; ceux de trois autres instruments sont ressaisis à la main. |
| 6 | **Des sessions communes** : sur les postes reliés aux instruments, une seule session est ouverte pour tous les techniciens d'un poste d'analyse ; son mot de passe est affiché sur l'écran. |

### ANNEXE 3.2 – Des rapports d'essais infalsifiables ? (proposition d'EMPRÉVIA et note de M. Mathieu BRACQUENEL, directeur commercial, janvier 2028)

**A. Le constat du service clients**

- En 2027, six clients ont signalé qu'un de leurs fournisseurs leur avait transmis un rapport d'essais de VELMORANE Analyses falsifié : le PDF avait été modifié pour faire apparaître des résultats conformes à la place des résultats réels.
- Pour vérifier un rapport, un client appelle aujourd'hui le laboratoire, qui le compare à son exemplaire : environ 1 500 demandes de vérification ont été traitées en 2027.

**B. Extraits de la proposition d'EMPRÉVIA, jeune pousse créée en 2025**

- **Le principe** : à la validation finale de chaque rapport, le logiciel calcule l'empreinte numérique du fichier PDF, une courte suite de caractères propre à ce fichier : la moindre modification du fichier donne une empreinte entièrement différente. L'empreinte est inscrite, avec le numéro du rapport, l'identifiant du laboratoire, la date et l'heure, sur un registre distribué, copié sur plusieurs ordinateurs (les nœuds) qui valident ensemble chaque nouvel enregistrement.
- **La vérification** : celui qui reçoit un rapport le dépose sur une page de vérification ; la page recalcule l'empreinte et la compare à celle du registre, puis affiche « rapport authentique, enregistré le … » ou « rapport inconnu ou modifié ». Le PDF lui-même n'est jamais inscrit sur le registre.
- **Deux options** :

| | Option 1 : chaîne de blocs publique | Option 2 : registre de consortium |
|---|---|---|
| Participants | réseau public existant, ouvert à tous en lecture et en validation, validé par preuve d'enjeu | VELMORANE Analyses, trois autres laboratoires d'analyses de l'ouest de la France et EMPRÉVIA : cinq nœuds, tenus par des participants identifiés et admis par le consortium |
| Inscription | les empreintes de l'heure sont regroupées en une seule inscription toutes les heures ; les frais de chaque inscription sont réglés par EMPRÉVIA | chaque rapport est inscrit dès sa validation finale |
| Règles | fixées par la communauté du réseau public | à écrire par les membres : admission d'un nouveau laboratoire, partage des coûts, sortie d'un membre |
| Coûts pour VELMORANE Analyses | mise en place : 30 k€ ; abonnement : 20 k€ par an | mise en place : 80 k€ ; abonnement : 25 k€ par an ; un nœud à héberger et à exploiter par la DSI |

- **Une suggestion** : EMPRÉVIA propose d'inscrire aussi, à côté de l'empreinte, le nom du client, le lieu du prélèvement et le résultat principal, « pour que la page de vérification soit plus parlante ».
- **Les paiements** : VELMORANE Analyses paie EMPRÉVIA en euros ; elle ne détient ni n'acquiert aucun cryptoactif, et aucun jeton n'est émis.

**C. Note du directeur commercial**

- « Si un technicien s'est trompé de résultat, le registre certifiera-t-il un résultat faux ? »
- « Quand nous rééditons un rapport corrigé, que devient l'empreinte de l'ancien ? »
- « Nos clients ne veulent pas que leurs concurrents sachent ce qu'ils font analyser, ni où. Nos rapports portent aussi le nom et le téléphone du préleveur. »
- « Les trois autres laboratoires sont nos concurrents : qui décidera, dans le consortium ? »

Aucun développement, aucun jeton et aucune analyse juridique ne sont attendus.

### ANNEXE 3.3 – Le scénario de rançongiciel et l'outil d'IA (compte rendu de l'exercice sur table du mardi 25 janvier 2028 et proposition de KALVÉDIS)

**A. Le scénario joué par le comité de direction**

- **Un lundi, à 5 h** : un rançongiciel chiffre les serveurs de la salle informatique du siège, à Montrévoz. Les trois logiciels de gestion de laboratoire et l'entrepôt de données sont inutilisables ; la messagerie et la bureautique en nuage fonctionnent. Les instruments mesurent toujours, mais leurs résultats ne peuvent plus rejoindre les logiciels de gestion de laboratoire.
- **Ce que l'exercice a révélé** : les sauvegardes sont sur le même réseau que les serveurs et l'on ne sait pas si elles seraient touchées ; leur restauration n'a jamais été essayée ; la DSI estime le retour à la normale à deux semaines au moins. Les laboratoires historiques savent enregistrer les échantillons sur papier pendant quelques heures ; les quatre laboratoires rachetés n'ont aucune procédure de ce type.
- **L'activité** : chaque jour ouvré, les neuf laboratoires reçoivent environ 5 500 échantillons et réalisent environ 370 k€ de chiffre d'affaires.

| Type d'échantillons | Part des échantillons reçus | Délai maximal entre la réception et le début de l'analyse |
|---|---|---|
| Microbiologie des aliments | 40 % | 24 heures |
| Eaux (microbiologie et chimie) | 30 % | de 24 heures (microbiologie) à quelques jours (chimie) |
| Contaminants et allergènes des aliments | 20 % | quelques jours, au froid |
| Sols et air | 10 % | plusieurs semaines |

Un échantillon qui n'a pas été analysé dans ce délai doit être prélevé à nouveau, aux frais du laboratoire.

- **Les clients** : environ 300 industriels attendent les résultats de microbiologie pour mettre leurs lots sur le marché ; sans résultat, ils les bloquent. Les contrats de 40 grands comptes prévoient des pénalités en cas de retard de rendu.
- **Les résultats** : un résultat dont on ne peut reconstituer la traçabilité, de l'échantillon au rapport, ne peut pas être émis sous accréditation (fait donné).
- **La facturation** (les deux progiciels de gestion intégrés et l'outil propre au laboratoire racheté en 2027) dépend des logiciels de gestion de laboratoire : sans eux, aucune prestation n'est facturée.
- **Estimation de M. Gilles CASSAGNOL, directeur administratif et financier** (ordres de grandeur, cumulés depuis le début de l'arrêt) :

| Durée de l'arrêt | Prestations non facturées | Pénalités et gestes commerciaux | Coûts de reprise (prestataires, heures supplémentaires, nouveaux prélèvements) |
|---|---|---|---|
| 1 jour ouvré | environ 0,4 M€ | faibles | environ 0,1 M€ |
| 1 semaine | environ 1,8 M€ | environ 0,3 M€ | environ 0,5 M€ |
| 3 semaines | environ 5,5 M€ | environ 1,5 M€, et départ possible de grands comptes | environ 1 M€ |

Le scénario se situe en février, pendant l'établissement des comptes de l'exercice précédent. Le DAF rappelle que des prestations facturées en retard ne sont pas perdues si l'analyse a été faite et tracée.

**B. Échelle d'impact retenue par le comité de direction**

| Niveau | Processus | Continuité de service | États financiers |
|---|---|---|---|
| 1 – mineur | un processus de soutien ralenti | interruption de moins de 4 heures, sans effet sur les clients | effet de moins de 0,1 M€ |
| 2 – significatif | un processus métier ralenti dans un laboratoire | interruption de 4 heures à un jour ; quelques rapports en retard | effet de 0,1 à 1 M€ |
| 3 – grave | plusieurs processus métiers arrêtés dans plusieurs laboratoires | interruption de un à cinq jours ; nouveaux prélèvements, lots bloqués chez les clients | effet de 1 à 5 M€ ; facturation retardée de plusieurs jours |
| 4 – critique | tous les laboratoires arrêtés ou intégrité des résultats en cause | interruption de plus de cinq jours ; accréditation ou confiance des clients en jeu | effet de plus de 5 M€ ou continuité de l'exploitation en question |

**C. La proposition de KALVÉDIS, éditeur d'un outil d'intelligence artificielle**

- **Le principe** : un logiciel d'apprentissage automatique apprend, sur l'historique des résultats et des journaux des logiciels et du réseau, ce qui est habituel, puis signale ce qui s'en écarte :
  - **sur les résultats** : valeurs aberrantes au regard de l'historique du même client et du même point de prélèvement ; séries trop régulières (valeurs identiques ou recopiées) ; modifications après la validation inhabituelles par leur heure, leur auteur ou leur nombre ;
  - **sur le réseau et les comptes** : connexions à des heures ou depuis des lieux inhabituels, accès d'un prestataire non annoncé, chiffrement ou copie massive de fichiers.
- **L'essai** : pendant huit semaines, en décembre 2027 et janvier 2028, dans deux laboratoires historiques, l'outil a émis environ 400 alertes sur les résultats, dont environ 40 justifiées (parmi elles, trois modifications après validation sans motif) ; sur le réseau, il a repéré une nuit la connexion non annoncée d'un fabricant d'instruments, confirmée. L'outil signale une anomalie sans en indiquer la raison.
- **Les engagements annoncés** : « moins de 5 % de fausses alertes après six mois d'apprentissage » ; « un outil fiable à 99 % ».
- **Les conditions** : copier chez l'éditeur, dans son centre de données situé dans l'Union européenne, dix ans d'historique des résultats et des journaux ; abonnement de 90 k€ par an. L'éditeur propose aussi aux directeurs de laboratoire un tableau qui classe les techniciens selon le nombre d'alertes liées à leurs résultats.
- **Mme Solène VERDALIAC, directrice qualité** : « Personne n'est désigné pour examiner les alertes. À 400 alertes pour deux laboratoires, nous n'y arriverons pas. »
- **Un représentant des techniciens** : « Si cet outil sert à nous classer, il ne faudra pas compter sur nous. »

Aucune écriture, aucune règle comptable, aucun paramétrage d'équipement, aucun test technique de sécurité et aucun développement d'algorithme ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

### ANNEXE 3.4 – La politique de sécurité de 2021 (extraits et état de son application, note de M. Yann DORVALEC, responsable de l'exploitation à la DSI, janvier 2028)

**A. Extraits de la politique de sécurité du système d'information de 2021 (dix-huit pages)**

- « La présente politique s'applique au siège et aux cinq laboratoires de VELMORANE Analyses. »
- « Les mots de passe comportent au moins douze caractères et sont changés tous les 90 jours. »
- « Les sauvegardes sont réalisées chaque nuit sur le serveur de sauvegarde du siège. »
- « Les ports USB des postes sont désactivés, sauf dérogation accordée par le service informatique. »
- « Les postes se verrouillent après dix minutes d'inactivité. »
- « La présente politique est appliquée par l'ensemble du personnel. »

La politique ne contient ni objectifs, ni analyse des risques, ni désignation de responsables, ni règles pour les prestataires, ni procédure en cas d'incident, ni date de revue.

**B. État de son application (janvier 2028)**

- **Origine** : rédigée en 2021 par le responsable informatique de l'époque avec un consultant, à partir d'un modèle, sans analyse des risques ; jamais présentée au comité de direction ; jamais revue depuis.
- **Périmètre** : jamais diffusée aux quatre laboratoires rachetés, qui emploient environ 250 salariés et appliquent encore les règles de leur ancien propriétaire, ou aucune.
- **Responsabilités** : VELMORANE Analyses n'a aucun responsable de la sécurité du système d'information ; deux administrateurs de la DSI s'occupent de la sécurité « quand ils ont le temps ». Personne ne sait qui accorde les dérogations : environ 60 % des postes des laboratoires en bénéficient, sans liste.
- **Prestataires** : une vingtaine de fabricants d'instruments et l'éditeur du logiciel de gestion de laboratoire des laboratoires historiques accèdent à distance aux postes des instruments et aux serveurs, avec des outils qu'ils ont eux-mêmes installés, sans autorisation préalable ni trace de leurs interventions ; un fabricant utilise le même mot de passe chez tous ses clients.
- **Incidents de 2027** : deux postes d'instruments infectés par la clé USB d'un technicien de maintenance ; le compte de messagerie d'un commercial piraté et utilisé pour envoyer des courriels malveillants à environ 300 clients.
- **Les demandes extérieures** : le fonds ARDESCAL Partenaires demande « une politique de sécurité à jour et pilotée », présentée chaque année au comité stratégique ; en 2027, vingt grands clients industriels ont envoyé à VELMORANE Analyses un questionnaire sur sa sécurité.

**C. Échelle d'évaluation des risques de VELMORANE Analyses**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | rare : moins d'une fois en dix ans | mineure : gêne interne, sans effet sur les clients |
| 2 | possible : une fois en trois à dix ans | significative : retards limités dans un laboratoire, réclamations isolées |
| 3 | probable : une fois en un à trois ans | grave : résultats retardés ou douteux pour de nombreux clients, données confidentielles exposées |
| 4 | fréquente : plusieurs fois par an | critique : résultats faux diffusés ou arrêt de plusieurs laboratoires pendant plusieurs jours ; accréditation ou confiance des clients en jeu |

Niveau de risque = probabilité × gravité : de 1 à 3, faible ; de 4 à 6, moyen ; 8 ou 9, élevé ; 12 ou 16, critique.

Aucun paramétrage d'équipement, aucune démarche de certification et aucun test technique de sécurité ne sont attendus ; NIS 2 n'est pas mobilisé et aucun assujettissement n'est à déterminer.

### ANNEXE 3.5 – Durabilité : le fonds, les clients et le SI (note de Mme Lucie FORNAVELLE, responsable RSE, février 2028)

**A. Ce qu'on nous demande**

- **Le fait** : VELMORANE Analyses n'est pas tenue de publier un état de durabilité.
- **Le fonds** : ARDESCAL Partenaires demande un premier rapport de durabilité établi selon la norme volontaire VSME, module de base et module complet, pour l'exercice 2027, d'ici le 30 juin 2028 : consommation d'énergie, estimation des émissions de gaz à effet de serre, déchets, effectif, accidents du travail, formation, gouvernance.
- **Les clients** : 25 clients industriels, tenus de publier un état de durabilité (fait donné), nous envoient, pour leur état de l'exercice 2027, des questionnaires sur nos propres données (énergie, émissions, sécurité). L'un d'eux, de 300 questions, demande la liste nominative de nos salariés formés à la sécurité et le détail des émissions de nos fournisseurs.
- **Nos résultats comme preuves** : douze de ces clients utilisent nos résultats d'analyse de leurs rejets et de leurs eaux pour étayer les informations sur la pollution et sur l'eau de leur propre état de durabilité. Ils nous demandent l'historique de trois ans de ces résultats, avec, pour chacun, la méthode, la date, le statut d'accréditation et les corrections éventuelles. Ces résultats leur appartiennent : ils figurent déjà dans les rapports d'essais que nous leur remettons au titre de leurs contrats d'analyse.

**B. Où sont nos données aujourd'hui**

| Données | Où elles se trouvent |
|---|---|
| Énergie | factures des neuf sites, réparties entre les deux progiciels de gestion intégrés et l'outil de facturation propre au laboratoire racheté en 2027 |
| Déchets (solvants, échantillons, consommables) | un tableur par laboratoire, tenu par le responsable de chaque site, sans définition commune |
| Effectif, accidents du travail, formation | fichiers mensuels du prestataire de paie et tableurs des responsables des ressources humaines |
| Résultats d'analyse des clients | trois logiciels de gestion de laboratoire ; corrections plus ou moins tracées selon le logiciel |

**C. Trois questions internes**

- **Inclusion** : le portail clients n'a jamais été évalué au regard d'un référentiel d'accessibilité ; une collectivité cliente demande s'il est utilisable par ses agents en situation de handicap.
- **Éthique** : l'outil d'IA de KALVÉDIS (annexe 3.3) pourrait classer les techniciens ; aucune instance ne valide aujourd'hui les usages de l'intelligence artificielle.
- **Sobriété** : les quelque 450 postes de travail du siège et des laboratoires historiques sont remplacés tous les quatre ans, par lot complet, quel que soit leur état ; dans les cinq laboratoires historiques, chaque rapport d'essais est à la fois publié sur le portail, envoyé par courriel au client et imprimé pour le classeur du laboratoire ; l'outil de KALVÉDIS copierait dix ans d'historique dans un autre centre de données.

« Le fonds attend qu'un membre du comité de direction réponde du numérique responsable. »

Aucun assujettissement n'est à déterminer ; aucun calcul d'empreinte n'est attendu et aucun chiffre d'étude nationale n'est fourni.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom et statut | Ce qu'il faut en retenir |
|---|---|---|
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des contacts des clients, des préleveurs et des salariés (dont l'identifiant du technicien qui a réalisé ou validé une analyse) sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité adaptées ; les personnes en sont informées ; la protection des données est prise en compte dès la conception d'un projet ; le délégué à la protection des données conseille l'organisme et contrôle la conformité ; aucune analyse juridique n'est attendue |
| Intelligence artificielle | règlement (UE) 2024/1689 sur l'intelligence artificielle (AI Act), modifié par le règlement (UE) 2026/1744 du 8 juillet 2026, en vigueur, application échelonnée | approche fondée sur les risques ; depuis le 2 février 2025, les organisations qui utilisent un système d'IA assurent un niveau suffisant de maîtrise de l'IA de leur personnel ; depuis le 2 août 2026, des obligations de transparence s'appliquent (information des personnes qui interagissent avec un système d'IA, marquage des contenus générés) ; aucun système d'IA du cas n'est à classer dans une catégorie de risque |
| Sécurité de l'information | ISO/IEC 27001:2022, en vigueur | norme internationale volontaire qui fixe les exigences d'un système de management de la sécurité de l'information : engagement de la direction, politique de sécurité, rôles et responsabilités, appréciation et traitement des risques, mesure de l'efficacité, revue de direction, amélioration continue ; ses mesures couvrent notamment les relations avec les fournisseurs, le contrôle des accès et la gestion des incidents |
| Gestion des risques | ISO/IEC 27005:2022 (lignes directrices de gestion des risques de sécurité de l'information) ; EBIOS Risk Manager, méthode de l'ANSSI, version 1.5 (2024) | identifier, analyser, évaluer et traiter les risques ; EBIOS Risk Manager procède en cinq ateliers, du cadrage au traitement des risques, et compte parmi les méthodes compatibles avec ISO/IEC 27005 |
| Registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme qui fixe le vocabulaire commun des chaînes de blocs et des registres distribués (bloc, nœud, consensus, registre distribué, contrat intelligent…) ; ce n'est pas une norme d'exigences |
| Information en matière de durabilité | directive (UE) 2022/2464 (CSRD), modifiée en 2025 et par la directive (UE) 2026/470 ; règlement délégué (UE) 2026/1563 du 3 juillet 2026 (ESRS révisées), applicable aux exercices ouverts à compter du 1er janvier 2027 | les entreprises dans le champ de la CSRD publient un état de durabilité selon les normes ESRS, fondé sur la double matérialité (impacts de l'entreprise sur les personnes et l'environnement ; effets des enjeux de durabilité sur l'entreprise) et couvrant sa chaîne de valeur ; les ESRS comprennent des normes transversales et des normes thématiques (environnement : climat, pollution, eau, biodiversité, ressources et économie circulaire ; social ; gouvernance) ; les informations doivent être pertinentes, fidèles, comparables, compréhensibles et vérifiables |
| Norme volontaire | règlement délégué (UE) 2026/1560, norme volontaire de reporting de durabilité pour les PME (VSME), en vigueur | norme que les entreprises qui ne sont pas tenues de publier un état de durabilité, comme VELMORANE Analyses, peuvent appliquer volontairement pour répondre aux demandes des banques, des investisseurs et des entreprises clientes ; un module de base, préalable, et un module complet ; aucun avis d'assurance n'est exigé ; pour les exercices commençant à compter du 1er janvier 2027, une entreprise tenue de publier ne peut exiger, pour son état de durabilité, d'une entreprise de sa chaîne de valeur protégée par ce plafond, ce qui est le cas de VELMORANE Analyses, d'autres informations que celles de la liste fixée par ce règlement ; l'entreprise protégée peut refuser de communiquer davantage ; le plafond ne vise pas les informations demandées à un autre titre |

### Travail à faire

Un client a reçu un résultat modifié sans trace, des rapports d'essais circulent falsifiés, l'exercice sur table d'un rançongiciel a montré que les laboratoires ne sauraient pas fonctionner sans leurs logiciels, la politique de sécurité de 2021 n'est ni appliquée ni pilotée, et le fonds comme les clients demandent des données de durabilité fiables. Mme VARGNOLLE vous demande d'auditer, de sécuriser et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – La méthodologie de l'audit de l'intégrité des résultats (2 points)**

Après avoir précisé ce qu'est un audit du système d'information, présentez, à partir de l'annexe 3.1, la méthodologie de l'audit de l'intégrité des résultats demandé par la présidente : cartographiez le processus, de l'acquisition du résultat par l'instrument à la diffusion du rapport d'essais ; évaluez les risques qui pèsent sur l'intégrité des résultats à chaque étape ; proposez enfin trois contrôles internes à tester, en indiquant pour chacun comment l'auditrice le testera.

Aucune exigence d'accréditation n'est à analyser ; aucun audit légal et aucun test technique de sécurité ne sont attendus.

**3.2 – Le registre distribué des rapports d'essais (2 points)**

Après avoir défini un registre distribué, expliquez, à partir des annexes 3.2 et 3.6, le fonctionnement du dispositif proposé par EMPRÉVIA (empreinte, horodatage, réplication entre les nœuds, consensus, immuabilité). Comparez ensuite la chaîne de blocs publique et le registre de consortium pour cet usage, puis indiquez ce que le registre garantit et ce qu'il ne garantit pas.

Aucun développement, aucun jeton et aucune analyse juridique ne sont attendus.

**3.3 – Le scénario de rançongiciel et l'outil d'IA de détection (3,5 points)**

a) Après avoir précisé ce qu'est une analyse d'impact sur l'activité, conduisez, à partir de l'annexe 3.3 et de l'échelle qu'elle fournit, l'analyse d'impact du scénario de rançongiciel sur les processus, la continuité de service et les états financiers de VELMORANE Analyses, pour un arrêt d'un jour, d'une semaine et de trois semaines ; déduisez-en les activités à rétablir en priorité. (2 points)

b) Appréciez, à partir des annexes 3.3 et 3.6, les apports et les limites de l'outil d'IA proposé par KALVÉDIS pour détecter et prévenir les risques, d'une part sur les résultats, d'autre part sur le réseau, puis indiquez à quelles conditions vous le retiendriez. (1,5 point)

Aucune écriture, aucune règle comptable, aucun paramétrage d'équipement et aucun test technique de sécurité ne sont attendus ; aucun système d'IA n'est à classer dans une catégorie de risque.

**3.4 – La révision et le pilotage de la politique de sécurité (3,5 points)**

a) Après avoir défini une politique de sécurité du système d'information, relevez, à partir de l'annexe 3.4, trois insuffisances de la politique de 2021. Proposez ensuite sa révision fondée sur l'analyse des risques : identifiez trois risques et évaluez-les avec l'échelle de l'annexe 3.4, puis présentez les objectifs, les principes et le périmètre de la politique révisée, étendu aux laboratoires rachetés et aux accès des prestataires. (2 points)

b) Proposez le pilotage de la politique révisée : instances et responsabilités, revue, résilience organisationnelle, et deux indicateurs, chacun défini par sa formule, sa source, sa fréquence, sa cible et son axe. (1,5 point)

Aucun paramétrage d'équipement, aucune démarche de certification et aucun test technique de sécurité ne sont attendus ; NIS 2 n'est pas mobilisé.

**3.5 – Des données de durabilité fiables et une gouvernance responsable du SI (3 points)**

a) Présentez, à partir des annexes 3.5 et 3.6, ce que la CSRD, les ESRS et la norme volontaire VSME impliquent en principe pour VELMORANE Analyses, qui n'est pas tenue de publier un état de durabilité mais est sollicitée par son fonds et par ses clients, puis montrez le rôle de son système d'information pour fiabiliser les données qu'elle leur transmet. (1,5 point)

b) Après avoir précisé ce qu'est une gouvernance du système d'information orientée RSE, proposez-en l'organisation pour VELMORANE Analyses, avec une mesure pour l'inclusion, une pour l'éthique et une pour la sobriété, chacune appliquée au cas. (1,5 point)

Aucun assujettissement n'est à déterminer ; aucun calcul d'empreinte et aucun chiffre d'étude nationale ne sont attendus.
