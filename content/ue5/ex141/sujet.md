# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 141

**DOSSIER 3 – AUDITER, PROTÉGER ET RENDRE RESPONSABLE LE SYSTÈME D'INFORMATION (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 47, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2029. TALVÉRANE Vétérinaires est un réseau de 62 cliniques vétérinaires constitué depuis 2009 par regroupements et rachats successifs. Société d'exercice libéral par actions simplifiée dont le siège et le premier centre hospitalier vétérinaire sont à Brévillange, une ville moyenne du nord-est de la France, elle est détenue par ses 140 vétérinaires associés, qui exercent tous dans les cliniques. Le réseau compte 48 cliniques consacrées aux animaux de compagnie, 10 cliniques mixtes qui suivent aussi des élevages de bovins et d'ovins, et 4 centres hospitaliers vétérinaires qui assurent les urgences jour et nuit, la chirurgie spécialisée et l'imagerie médicale ; 22 cliniques ont été rachetées depuis 2019. Il suit 380 000 animaux pour 260 000 propriétaires et 1 100 élevages. En 2028, son chiffre d'affaires a atteint 128 M€, dont 84 M€ de consultations et d'actes et 44 M€ de ventes de médicaments et d'aliments. TALVÉRANE emploie 1 240 personnes : 140 vétérinaires associés, 280 vétérinaires salariés, 690 auxiliaires spécialisés vétérinaires et agents d'accueil, et 130 personnes au siège. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Réseau 2032 », adopté par les associés en 2028, fixe quatre objectifs : offrir la même qualité de soins dans toutes les cliniques ; développer la prévention et le suivi à distance des animaux ; mieux accompagner les élevages, notamment dans l'usage raisonné des antibiotiques ; sécuriser les soins et réduire l'empreinte environnementale du réseau. La direction des systèmes d'information, de 24 personnes, gère un système d'information hérité des rachats : trois logiciels de gestion vétérinaire différents (dossiers médicaux des animaux, agenda, facturation, pharmacie), utilisés respectivement par 34, 18 et 10 cliniques ; un système d'archivage des images médicales dans chaque centre hospitalier ; un service de prise de rendez-vous en ligne et une application pour les propriétaires ; un progiciel de gestion pour la comptabilité, les achats et la paie ; la centrale d'achat interne et son entrepôt ; un portail des éleveurs. Les dépenses du système d'information se sont élevées à environ 5,2 M€ en 2028.

Vous êtes le directeur (la directrice) de la transformation de TALVÉRANE, recruté(e) en octobre 2028 après huit ans dans le conseil en organisation, et rattaché(e) à la directrice générale, Mme Valérie DROUSSANT. Le président, M. Marc KESSLINGER, vétérinaire associé, est élu par les associés ; le directeur des systèmes d'information, M. Julien HALVERDT, est rattaché à la directrice générale. Celle-ci vous confie trois travaux : orienter, gouverner et organiser le système d'information du réseau (dossier 1) ; organiser, exploiter et valoriser les données et piloter les coûts du SI (dossier 2) ; auditer, protéger et rendre responsable le système d'information (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de TALVÉRANE Vétérinaires et chiffres clés

TALVÉRANE Vétérinaires est une société d'exercice libéral par actions simplifiée fondée en 2009 ; elle a constitué son réseau de cliniques vétérinaires par regroupements et rachats successifs. Son siège et son premier centre hospitalier vétérinaire sont à Brévillange, ville moyenne du nord-est de la France. Son capital est détenu par ses 140 vétérinaires associés, qui exercent tous dans les cliniques. Le président, M. Marc KESSLINGER, vétérinaire associé, est élu par les associés. La directrice générale, Mme Valérie DROUSSANT, n'est pas vétérinaire ; le directeur des systèmes d'information, M. Julien HALVERDT, lui est rattaché et dirige une direction des systèmes d'information de 24 personnes. L'exercice correspond à l'année civile : l'exercice 2028, clos le 31 décembre 2028, est le dernier exercice clos.

**Les cliniques et les animaux suivis**

| Type de clinique | Nombre | Activité |
|---|---|---|
| Cliniques pour animaux de compagnie | 48 | soins des animaux de compagnie |
| Cliniques mixtes | 10 | animaux de compagnie et élevages de bovins et d'ovins |
| Centres hospitaliers vétérinaires | 4 | urgences jour et nuit, chirurgie spécialisée, imagerie médicale |
| Réseau | 62 | dont 22 cliniques rachetées depuis 2019 |

Le réseau suit 380 000 animaux, pour 260 000 propriétaires, et 1 100 élevages.

**Les chiffres clés de 2028**

| Donnée | 2028 |
|---|---|
| Chiffre d'affaires | 128 M€ |
| dont consultations et actes | 84 M€ |
| dont ventes de médicaments et d'aliments | 44 M€ |
| Effectif | 1 240 personnes |
| dont vétérinaires associés | 140 |
| dont vétérinaires salariés | 280 |
| dont auxiliaires spécialisés vétérinaires et agents d'accueil | 690 |
| dont personnes au siège | 130 |
| Dépenses du système d'information | environ 5,2 M€ |

**Le système d'information en quelques lignes**

- Trois logiciels de gestion vétérinaire différents, hérités des rachats (dossiers médicaux des animaux, agenda, facturation, pharmacie), désignés ici logiciel A, logiciel B et logiciel C, utilisés respectivement par 34, 18 et 10 cliniques.
- Un système d'archivage des images médicales dans chaque centre hospitalier.
- Un service de prise de rendez-vous en ligne et une application pour les propriétaires.
- Un progiciel de gestion pour la comptabilité, les achats et la paie.
- La centrale d'achat interne et son entrepôt.
- Un portail des éleveurs.

**Le plan « Réseau 2032 » (adopté par les associés en 2028)**

1. Offrir la même qualité de soins dans toutes les cliniques.
2. Développer la prévention et le suivi à distance des animaux.
3. Mieux accompagner les élevages, notamment dans l'usage raisonné des antibiotiques.
4. Sécuriser les soins et réduire l'empreinte environnementale du réseau.

### ANNEXE 3.1 – L'audit de la chaîne des médicaments (décision de l'assemblée des associés, constats et propos recueillis par la direction de la transformation, mars et avril 2029)

**A. La chaîne des médicaments**

| N° | Étape | Acteurs | Outil |
|---|---|---|---|
| 1 | Prescription : le vétérinaire établit l'ordonnance après l'examen de l'animal ou la visite de l'élevage | vétérinaires | logiciel de gestion vétérinaire de la clinique |
| 2 | Délivrance : au comptoir de la clinique, ou dans l'élevage lors d'une visite | vétérinaires, auxiliaires spécialisés vétérinaires | au comptoir, logiciel de la clinique ; en élevage, carnet à souches, puis saisie dans le logiciel au retour à la clinique |
| 3 | Stock de la clinique : réception, rangement, inventaire annuel au 31 décembre | auxiliaires spécialisés vétérinaires | module de pharmacie du logiciel de la clinique |
| 4 | Réapprovisionnement : commandes regroupées par la centrale d'achat interne et livrées depuis son entrepôt | centrale d'achat | progiciel de gestion (achats) ; les cliniques du logiciel B commandent directement au grossiste depuis leur logiciel, celles du logiciel C par téléphone ou sur le site du grossiste |
| 5 | Registres des médicaments : inscription des entrées et des sorties | auxiliaires spécialisés vétérinaires, vétérinaires | logiciel de la clinique dans 42 cliniques ; registre papier dans 20 cliniques |
| 6 | Déclaration annuelle des cessions d'antibiotiques à une plateforme publique, chaque année en mars | vétérinaires référents des élevages | tableur, à partir des factures |

Les registres et la déclaration annuelle sont des obligations données ici comme des faits.

**B. Les premiers éléments**

- À l'inventaire du 31 décembre 2028, le stock de médicaments des 62 cliniques s'élevait à 5,0 M€ selon les logiciels et à 4,6 M€ selon les comptages : l'écart de 0,4 M€ se répartit entre les cliniques du logiciel A (0,10 M€), du logiciel B (0,15 M€) et du logiciel C (0,15 M€) ; la moitié de l'écart provient des 10 cliniques mixtes. Personne n'analyse les écarts : chaque clinique corrige son stock dans le logiciel après l'inventaire.
- Les quantités d'antibiotiques déclarées pour 2028 à la plateforme publique ne représentent qu'environ 75 % des quantités achetées par les cliniques mixtes la même année ; personne ne sait expliquer la différence. En mars 2029, les vétérinaires référents ont mis trois semaines à reconstituer la déclaration à la main à partir des factures.
- Lors d'un contrôle d'un mois fait en 2028 par une clinique mixte, une délivrance en élevage sur dix notée sur le carnet à souches n'avait jamais été saisie dans le logiciel.
- Un même médicament porte un code différent dans chacun des trois logiciels et à la centrale d'achat.

**C. La décision de l'assemblée des associés du samedi 24 mars 2029**

« L'assemblée des associés, sur proposition du président, demande un audit de la chaîne des médicaments, de la prescription à la déclaration annuelle des cessions d'antibiotiques. Il est conduit par le directeur (la directrice) de la transformation, avec l'appui d'un cabinet spécialisé dans l'audit des systèmes d'information, sur un échantillon de cliniques. Le rapport sera présenté à l'assemblée des associés du jeudi 28 juin 2029. »

Les premiers éléments de préparation, en avril 2029 :
- le cabinet propose deux auditeurs, spécialistes des progiciels de gestion et du contrôle interne, pour 25 jours ; aucun ne connaît le métier vétérinaire ni les médicaments vétérinaires ;
- l'échantillon proposé par le président réunit les 12 cliniques dont les directeurs se sont portés volontaires : toutes utilisent le logiciel A, et aucune n'est une clinique mixte ;
- la mission doit commencer le lundi 16 avril 2029 ; les campagnes de vaccination de printemps occupent les vétérinaires des cliniques mixtes jusqu'à la fin de mai.

**D. Ce que disent les intéressés**

- **M. Thierry MERLAUDIN, vétérinaire associé, directeur d'une clinique mixte** : « C'est un audit de contrôle : on cherche qui se sert dans les stocks. Je n'ouvrirai pas mes registres à des consultants qui ne distinguent pas un vaccin d'un antibiotique. »
- **M. Julien HALVERDT, directeur des systèmes d'information** : « Les données sont dans trois logiciels qui n'ont pas les mêmes codes ; pour le logiciel C, seul l'éditeur sait faire une extraction, en trois semaines et contre facture. Je n'ai personne de disponible avant juillet : toute mon équipe prépare le logiciel unique. Je peux vous prêter l'ingénieur qui a paramétré le module de pharmacie du logiciel A : il connaît tout. »
- **Le responsable de la centrale d'achat** : « Je vous enverrai mes propres tableaux des écarts ; inutile d'aller chercher dans le progiciel. »
- **Mme Valérie DROUSSANT, directrice générale** : « Je ne veux ni d'un rapport qui finisse dans un tiroir, ni d'un audit qui braque les associés un an avant le logiciel unique. »

Aucune norme d'audit, aucun audit légal, aucune écriture, aucune règle comptable et aucune règle de la pharmacie vétérinaire au-delà des faits donnés ne sont attendus.

### ANNEXE 3.2 – Les propositions de CERTAVÈLE (faits rassemblés par la direction de la transformation, extrait de la note de la société et réactions, mars 2029)

CERTAVÈLE est une jeune entreprise de services fondés sur les registres distribués ; elle a présenté trois propositions à M. Marc KESSLINGER, président.

**A. Les faits**

- Les 10 cliniques mixtes délivrent des antibiotiques aux 1 100 élevages suivis ; les médicaments viennent du grossiste, directement ou par la centrale d'achat. Chaque éleveur tient son propre registre d'élevage, le plus souvent sur papier.
- En 2028, les cliniques ont établi environ 30 000 certificats de vaccination, demandés par les propriétaires pour une pension, un voyage ou une exposition, sur papier signé ou en PDF. Deux pensions pour animaux ont signalé trois faux certificats portant l'en-tête d'une clinique du réseau.
- Des propriétaires d'animaux de race demandent à garder des souvenirs numériques de leur animal (photos, origines, prix d'exposition).

**B. Extrait de la note de CERTAVÈLE**

« **Proposition 1 – Tracer les antibiotiques, du grossiste à l'élevage.** Le grossiste, la centrale d'achat, la clinique et l'éleveur inscrivent chacun chaque lot à son passage sur une blockchain de consortium, dont nous faisons fonctionner les nœuds. La déclaration annuelle des cessions se fera toute seule. Abonnement : 60 k€ par an.

**Proposition 2 – Des certificats de vaccination infalsifiables.** Chaque certificat est inscrit sur une blockchain publique, avec le nom de l'animal, son numéro d'identification, le nom du propriétaire, le vaccin et la date ; une pension ou une compagnie aérienne le vérifie en lisant un code imprimé sur le certificat.

**Proposition 3 – Des jetons de collection pour les animaux de race.** Nous émettons pour chaque animal un jeton non fongible unique (photo, origines, prix d'exposition), vendu 30 € au propriétaire et revendable sur une place de marché ; nous reversons au réseau 10 % de chaque revente. C'est une nouvelle source de revenus et un lien fort avec vos clients.

Nos registres sont conformes à la norme ISO 22739 : nous vous en fournirons le certificat. »

**C. Les réactions**

- **Mme Isabelle TRENVAULT, directrice administrative et financière** : « Une blockchain, n'est-ce pas simplement une base de données partagée ? Pourquoi payer 60 k€ par an ? »
- **M. Yannick SOLBREUX, vétérinaire associé, référent des élevages des cliniques mixtes** : « Si l'éleveur doit inscrire lui-même ses lots, la moitié ne le fera pas. »
- **M. Marc KESSLINGER** : « Les jetons de collection plairaient aux jeunes propriétaires. »

Aucun développement, aucune fiscalité, aucune écriture et aucune analyse juridique ne sont attendus ; aucun cryptoactif n'est à étudier.

### ANNEXE 3.3 – Les processus et leur dépendance au SI (entretiens avec des directeurs de clinique, le directeur du centre hospitalier de Brévillange et la directrice administrative et financière, mars 2029)

**A. Les cinq processus**

| Processus | Systèmes utilisés | Solution de repli aujourd'hui | Périodes critiques | Ordre de grandeur |
|---|---|---|---|---|
| Urgences et hospitalisation (quatre centres hospitaliers, jour et nuit) | logiciel A (dossier de l'animal, prescriptions et soins des animaux hospitalisés) ; système d'archivage des images et appareils d'imagerie ; réseau local et téléphone des urgences | aucune : il n'existe pas de dossier papier et les images ne sont lisibles qu'à travers le système d'archivage ; les urgences sont envoyées vers un autre centre, souvent hors du réseau | toute l'année ; nuits et week-ends, qui concentrent environ 60 % des urgences | environ 80 k€ de chiffre d'affaires par jour pour les quatre centres ; une centaine d'animaux hospitalisés en permanence |
| Consultations (58 autres cliniques) | logiciel de la clinique (agenda, dossier médical) ; prise de rendez-vous en ligne | dans une partie des cliniques du logiciel A, agenda du lendemain imprimé chaque soir ; aucun accès au dossier médical | samedis ; saisons des vaccinations des animaux de compagnie (printemps, rentrée) | environ 200 k€ de consultations et d'actes par jour ouvré ; les rendez-vous manqués sont en grande partie reportés |
| Délivrance des médicaments (comptoir et élevages) | module de pharmacie du logiciel (ordonnance, stock, registre) | ventes au comptoir notées sur papier, puis ressaisies ; en élevage, carnet à souches | campagnes de vaccination de printemps en élevage (de mars à mai) | environ 130 k€ de ventes de médicaments et d'aliments par jour ouvré |
| Facturation et encaissement | logiciel de la clinique (factures) ; terminaux de paiement du prestataire de paiement ; progiciel de gestion, qui reçoit chaque nuit les ventes des cliniques | factures manuscrites sur carnet ; les terminaux de paiement fonctionnent seuls | fins de mois ; clôture annuelle : les ventes et les stocks de l'exercice doivent être dans le progiciel au plus tard le 10 janvier | environ 400 k€ facturés par jour ouvré pour tout le réseau |
| Approvisionnement par la centrale d'achat | progiciel de gestion (achats) ; logiciel de l'entrepôt | commandes par téléphone au grossiste | campagnes de vaccination de printemps (vaccins) ; inventaire de fin d'année | environ 30 M€ d'achats par an, soit environ 100 k€ par jour ouvré ; environ deux mois de stock de médicaments en moyenne dans les cliniques, mais une à deux semaines seulement de vaccins pendant les campagnes de printemps |

Les cliniques sont ouvertes environ 300 jours par an ; les centres hospitaliers, tous les jours. Les montants sont des ordres de grandeur en sommes rondes, à lire seulement.

**B. Les sauvegardes**

- Logiciel A : serveurs au siège, sauvegardés chaque nuit.
- Logiciels B et C : un serveur dans chaque clinique, sauvegardé chaque semaine sur un disque.
- Systèmes d'archivage des images : hébergés par un prestataire, sauvegardés chaque nuit.
- Progiciel de gestion : hébergé par son éditeur, sauvegardé chaque nuit.

**C. Ce que disent les intéressés**

- **M. Patrice LAUDREMONT, vétérinaire associé, directeur du centre hospitalier de Brévillange** : « Sans le dossier, l'équipe de nuit ne sait pas ce que l'animal a reçu dans la journée ; sans les images, un chirurgien n'opère pas une fracture. Une heure sans le système, c'est déjà trop. »
- **Une directrice de clinique pour animaux de compagnie** : « Si le logiciel s'arrête une matinée, nous vaccinons et nous notons tout sur papier ; au-delà, nous ne retrouvons plus les traitements en cours et les propriétaires partent. »
- **M. Thierry MERLAUDIN** : « Au printemps, nos dix cliniques mixtes vaccinent jusqu'à trente élevages par jour : si la centrale ne livre pas les vaccins, la campagne s'arrête. »
- **Mme Isabelle TRENVAULT, directrice administrative et financière** : « En janvier 2028, le serveur d'une clinique du logiciel C est resté en panne quatre jours : ses ventes de fin décembre ne sont arrivées dans le progiciel qu'après le 10 janvier, et l'inventaire de ses médicaments a dû être refait. »

**D. L'échelle proposée par la direction générale (impact d'une journée d'interruption)**

| Niveau | Soins | Financier (chiffre d'affaires perdu ou décalé par jour) | Image | Réglementaire |
|---|---|---|---|---|
| 1 | aucun effet sur les soins | moins de 10 k€ | aucun effet visible hors du réseau | aucun effet |
| 2 | soins courants retardés | de 10 à 50 k€ | quelques propriétaires ou éleveurs mécontents | saisie en retard, rattrapable sans perte |
| 3 | soins dégradés ou reportés | de 50 à 150 k€ | plaintes nombreuses, avis négatifs en ligne | traçabilité des médicaments incomplète |
| 4 | vie ou sécurité d'animaux en jeu | plus de 150 k€ | réputation du réseau durablement atteinte | registres ou déclaration annuelle impossibles à tenir de façon exacte |

Un montant seulement décalé, c'est-à-dire rattrapé dans les jours qui suivent, est coté un niveau en dessous d'un montant perdu.

Aucune règle comptable, aucune écriture et aucun calcul ne sont attendus au-delà de la lecture des ordres de grandeur.

### ANNEXE 3.4 – L'interruption de l'archivage des images au centre hospitalier de Brévillange (chronologie établie par la direction de la transformation, organisation actuelle et propos recueillis, mars 2029)

**A. La chronologie**

- **Samedi 10 février 2029, 22 h** : Mme Chloé ARVENIER, vétérinaire salariée de garde, ne peut plus afficher ni enregistrer les radiographies d'un chien accidenté. Le numéro d'assistance de la DSI ne répond pas le week-end ; elle laisse un message et envoie un courriel au DSI et au directeur du centre.
- **Dimanche 11 février, 9 h** : un technicien de la DSI lit le message. Le système d'archivage des images est hébergé depuis 2026 dans le centre de données de STOLVÈRE ; STOLVÈRE répond que ses serveurs fonctionnent et renvoie vers l'éditeur du logiciel d'archivage, dont l'assistance n'ouvre que du lundi au vendredi.
- **Lundi 12 février, 11 h** : M. HALVERDT informe Mme DROUSSANT. L'éditeur constate qu'une mise à jour de sécurité installée par STOLVÈRE le samedi soir sur ses serveurs empêche le logiciel d'archivage de fonctionner. STOLVÈRE accepte de revenir à la version précédente sur demande écrite du « client », mais le contrat ne désigne aucun interlocuteur pour une crise : la DSI estime que la décision revient au directeur du centre, qui estime qu'elle revient à la DSI.
- **Mardi 13 février, 15 h** : Mme DROUSSANT signe la demande ; le système est rétabli à 22 h.
- **Conséquences** : trois jours d'interruption ; 14 opérations programmées reportées ; 35 examens d'imagerie refaits, dont 6 sous anesthésie ; 4 animaux transférés vers un autre centre hospitalier du réseau ; 20 images prises pendant la panne perdues.
- **Mardi 20 février** : M. Hugo BERTILLAC, personne chargée de la protection des données, apprend l'incident par un courriel ; le système d'archivage contient aussi le nom et les coordonnées des propriétaires.

**B. L'organisation actuelle**

- TALVÉRANE n'a pas de responsable de la sécurité des systèmes d'information : un ingénieur système de la DSI s'en occupe « quand il a le temps ». M. BERTILLAC est rattaché à la directrice administrative et financière.
- Le contrat de STOLVÈRE prévoit l'hébergement, les sauvegardes et une disponibilité mensuelle de 99,5 % ; il ne prévoit ni délai de rétablissement, ni interlocuteur joignable la nuit et le week-end, ni information du réseau avant une mise à jour. L'éditeur du logiciel d'archivage en assure la maintenance aux heures ouvrées.
- Aucune liste des systèmes critiques n'existe, et aucune règle ne dit qui décide pendant une crise.

**C. Les systèmes jugés critiques par les uns et les autres**

| Interlocuteur | Systèmes jugés critiques |
|---|---|
| M. Julien HALVERDT, directeur des systèmes d'information | progiciel de gestion (comptabilité, achats, paie) ; logiciel A ; messagerie ; réseau du siège |
| M. Patrice LAUDREMONT, directeur du centre hospitalier de Brévillange | système d'archivage des images ; appareils d'imagerie ; logiciel A ; réseau local et téléphone des urgences |
| Mme Isabelle TRENVAULT, directrice administrative et financière | progiciel de gestion ; facturation des trois logiciels ; terminaux de paiement |
| Le responsable de la centrale d'achat | progiciel de gestion (achats) ; logiciel de l'entrepôt |
| M. Yannick SOLBREUX, référent des élevages | portail des éleveurs ; module de pharmacie des trois logiciels |

**D. Ce que disent les intéressés**

- **Mme Chloé ARVENIER** : « J'ai donné l'alerte, mais je ne savais pas à qui. Pendant trois jours, nous avons soigné sans images. »
- **M. Julien HALVERDT** : « La sécurité, c'est mon équipe qui s'en charge : nous installons les correctifs et nous surveillons les serveurs. »
- **M. Patrice LAUDREMONT** : « Personne ne m'a jamais dit que j'étais responsable de quoi que ce soit en informatique. »
- **Mme Valérie DROUSSANT** : « J'ai appris la panne trente-sept heures après la première alerte. »

Aucune qualification pénale, aucun test technique de sécurité, aucun paramétrage d'équipement, aucune démarche de certification et aucune sanction ne sont attendus ; le choix de l'hébergeur et l'analyse du contrat ne sont pas à traiter.

### ANNEXE 3.5 – Le SI et l'environnement (constats de la DSI et de la direction de la transformation, et demande de la directrice générale, mars 2029)

**A. Les constats**

| Domaine | Constats |
|---|---|
| Images médicales | conservées sans limite de durée depuis la mise en service des systèmes d'archivage, examens complets compris (séries ratées, doublons) ; 120 To d'images (comptées en un exemplaire) à la fin de 2025, 240 To à la fin de 2028 ; chaque image est en outre conservée en trois exemplaires chez STOLVÈRE ; selon l'éditeur, moins de 5 % des images de plus de deux ans sont rouvertes |
| Postes de travail | 1 300 postes (ordinateurs et écrans des cliniques, des centres et du siège), remplacés par lots tous les quatre ans, qu'ils fonctionnent ou non ; 320 postes retirés en 2028, stockés ou cédés sans suivi |
| Impression | ordonnances, comptes rendus d'examen et factures imprimés systématiquement, les ordonnances en deux exemplaires dont un est classé, alors que tous ces documents sont aussi conservés dans les logiciels ; environ 3 millions de pages imprimées en 2028 sur 180 imprimantes |
| Serveurs | 16 serveurs anciens des cliniques rachetées restent allumés jour et nuit pour quelques consultations d'archives par an |
| Application des propriétaires | utilisée par 90 000 propriétaires ; environ 60 Mo à l'installation et 8 Mo à chaque ouverture, des vidéos de conseils se lançant automatiquement ; elle ne fonctionne pas sur les téléphones de plus de cinq ans ; la page d'accueil du service de prise de rendez-vous en ligne obtient la note F à l'EcoIndex |
| Objets connectés | « Réseau 2032 » prévoit de proposer aux propriétaires des colliers et des capteurs connectés pour le suivi à distance de 20 000 animaux en 2032 ; le modèle envisagé transmet une mesure par minute, conservée sans limite, et sa batterie, qui ne peut pas être remplacée, oblige à changer le collier tous les deux ans |
| Pilotage et achats | aucune politique, aucun responsable et aucun indicateur environnemental ; les postes, les imprimantes et l'hébergement sont achetés au meilleur prix, sans critère environnemental |

**B. La demande de Mme Valérie DROUSSANT**

« Le quatrième objectif de « Réseau 2032 » nous engage à réduire l'empreinte environnementale du réseau. Les associés me parlent d'éteindre les lumières et de trier le papier. Je veux une stratégie pour notre système d'information, intégrée à nos décisions et à nos achats, avec deux indicateurs que le comité de direction suivra chaque année. »

Aucun calcul d'émissions, aucun facteur d'émission et aucun chiffre d'étude nationale ne sont attendus ; aucun assujettissement à un cadre de durabilité n'est à déterminer ; la durée de conservation des dossiers médicaux n'est pas à traiter.

### ANNEXE 3.6 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir |
|---|---|---|
| Gouvernance du SI | COBIT 2019 (ISACA), en vigueur | référentiel de gouvernance et de management de l'information et des technologies, organisé en 40 objectifs ; utilisable comme grille d'audit ; ce n'est ni une norme ni un logiciel |
| Contrôle interne | COSO, *Internal Control — Integrated Framework* (2013), en vigueur | cadre de contrôle interne en cinq composantes (environnement de contrôle, évaluation des risques, activités de contrôle, information et communication, pilotage) et dix-sept principes ; les activités de contrôle comprennent des contrôles généraux sur la technologie |
| Vocabulaire des registres distribués | ISO 22739:2024, *Chaînes de blocs et technologies de registres distribués — Vocabulaire* (2e édition), en vigueur | norme de terminologie (bloc, nœud, consensus, jeton, contrat intelligent…) ; elle ne fixe aucune exigence et ne donne lieu à aucune certification |
| Management du risque | ISO 31000:2018, *Management du risque — Lignes directrices*, en vigueur | lignes directrices générales : principes, cadre et processus de management du risque (identification, analyse, évaluation et traitement des risques) |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences*, en vigueur | norme d'exigences d'un système de management de la continuité d'activité : analyse des impacts sur l'activité, stratégies de continuité, plans, exercices et amélioration ; son application est volontaire |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences*, en vigueur | norme d'exigences d'un système de management de la sécurité de l'information, fondé sur l'appréciation et le traitement des risques ; la direction s'y implique et les rôles et responsabilités en matière de sécurité sont définis et attribués ; son application est volontaire |
| Gestion des services informatiques | ITIL 4 (PeopleCert), en vigueur | cadre de bonnes pratiques de gestion des services informatiques (incidents, changements, niveaux de service) |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), Arcep, Arcom et ADEME, en vigueur depuis le 17/05/2024 | critères d'écoconception des services numériques, regroupés par thèmes (stratégie, spécifications, architecture, contenus, hébergement…), dont la compatibilité des services avec des équipements anciens |
| Mesure d'une page web | EcoIndex (Collectif Conception Numérique Responsable), outil en ligne | note de A à G d'une page web, calculée à partir de la complexité de la page, du poids des données transférées et du nombre de requêtes ; indicateur relatif, qui ne mesure pas l'empreinte complète d'un service |
| Données personnelles | règlement (UE) 2016/679 du 27 avril 2016 (RGPD), applicable depuis le 25 mai 2018 | les données personnelles des propriétaires (identité, coordonnées, animaux, factures), des éleveurs et des salariés sont protégées : collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; la personne chargée de la protection des données conseille et contrôle ; les données médicales des animaux ne sont pas des données de santé de personnes ; aucune analyse juridique n'est attendue |

### Travail à faire

L'assemblée des associés a décidé un audit de la chaîne des médicaments ; une jeune entreprise propose trois usages d'un registre distribué ; personne n'a mesuré ce qu'une interruption du système d'information coûterait à chaque processus ; l'archivage des images d'un centre hospitalier s'est arrêté trois jours sans que personne sache qui devait décider ; le système d'information n'a aucune politique environnementale. Mme DROUSSANT vous demande d'auditer, de protéger et de rendre responsable le système d'information. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.6 ainsi que vos connaissances professionnelles.

**3.1 – Les conditions de réussite de l'audit de la chaîne des médicaments (2,5 points)**

Présentez les facteurs de succès et les points de vigilance propres à un audit du système d'information. Appliquez-les ensuite, à partir des annexes 3.1 et 3.6, à l'audit décidé par l'assemblée des associés : présentez trois facteurs de succès à réunir et trois points de vigilance, en proposant pour chacun la réponse à apporter. Aucune démarche complète de la mission, aucune lettre de mission, aucune norme d'audit, aucun audit légal et aucune écriture ne sont attendus.

**3.2 – Les trois usages proposés par CERTAVÈLE (1 point)**

Situez, à partir des annexes 3.2 et 3.6, les trois usages proposés dans la typologie des applications des registres distribués (traçabilité, certification, finance décentralisée, jetons non fongibles), en précisant ce qu'un registre distribué apporte par rapport à une base de données partagée. Appréciez ensuite la pertinence de chacun pour le réseau et formulez votre recommandation. Aucun développement, aucune fiscalité et aucune analyse juridique ne sont attendus.

**3.3 – L'analyse d'impact sur les processus (3 points)**

Présentez la méthode d'une analyse d'impact sur les processus. Établissez ensuite, à partir des annexes 3.3 et 3.6, la grille d'impact des cinq processus selon l'échelle de la direction générale (soins, financier, image, réglementaire), en fixant pour chacun une durée maximale d'interruption admissible et une perte de données maximale admissible, puis classez les processus par ordre de criticité. Montrez enfin deux conséquences qu'une interruption du système d'information peut avoir sur les états financiers du réseau. Aucune règle comptable, aucune écriture et aucun calcul ne sont attendus.

**3.4 – Les rôles et les responsabilités autour des systèmes critiques (3 points)**

Présentez les rôles et les responsabilités des acteurs dans la gouvernance des systèmes critiques. Proposez ensuite, à partir des annexes 3.4 et 3.6, une liste commune des systèmes critiques du réseau, puis une matrice des responsabilités (réalise, rend compte, consulté, informé) pour trois activités : la tenue de la liste des systèmes critiques, les changements apportés à un système critique et la conduite d'une crise. Vous y ferez figurer la direction générale, la DSI, un responsable de la sécurité des systèmes d'information à créer, dont vous justifierez le rattachement, la personne chargée de la protection des données, les directeurs de centre et de clinique, les vétérinaires, les prestataires et les éditeurs. Proposez enfin un indicateur de suivi, précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucune qualification pénale, aucun test technique de sécurité, aucun paramétrage d'équipement et aucune démarche de certification ne sont attendus.

**3.5 – Une stratégie SI responsable pour le réseau (3,5 points)**

Présentez les principes d'une stratégie SI responsable (durabilité, sobriété numérique, exigences RSE et environnementales). Proposez ensuite, à partir des annexes 3.5 et 3.6, la stratégie du réseau sous la forme de quatre actions (conservation des images, durée de vie des postes, impression, services aux propriétaires et objets connectés), puis montrez comment l'intégrer à la gouvernance du système d'information et aux achats. Proposez enfin deux indicateurs, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'émissions et aucun assujettissement à un cadre de durabilité ne sont attendus.
