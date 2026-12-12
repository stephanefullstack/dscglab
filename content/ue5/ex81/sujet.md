# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 81

**DOSSIER 3 – AUDITER, SÉCURISER ET RENDRE PLUS RESPONSABLE LE SYSTÈME D'INFORMATION DES BOULANGERIES (13 points)**

Durée conseillée : 59 min (13 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 27, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en mars 2028. ORBANELLE est une société par actions simplifiée créée en 2004 à Calvagne, une ville moyenne du Centre-Est. Elle anime le réseau de boulangeries-pâtisseries « Les Fournils d'Orbanelle » : 120 boulangeries, toutes franchisées, exploitées par 85 franchisés, entrepreneurs indépendants dont certains possèdent plusieurs magasins. Le franchiseur apporte l'enseigne, les recettes et le savoir-faire, la formation, le référencement des fournisseurs, la communication et le système d'information du réseau ; il est rémunéré par des droits d'entrée et des redevances. En 2027, les boulangeries du réseau ont réalisé 180 M€ de chiffre d'affaires hors taxes et 22 millions de passages en caisse, avec 1 400 personnes ; ORBANELLE a réalisé 19 M€ de chiffre d'affaires avec 150 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Orbanelle 2031 », adopté en novembre 2027, fixe quatre objectifs. Le premier est de passer de 120 à 160 boulangeries, avec un système d'information commun à tous les magasins. Le deuxième est de porter de 4 % à 15 % la part des ventes passées par la commande en ligne et l'application de fidélité. Le troisième est de réduire les invendus de 9 % à 5 % de la production. Le quatrième est de réduire l'empreinte environnementale du réseau, y compris celle de son numérique, et de mieux protéger ses données. Le système d'information du réseau reste hétérogène : une caisse commune installée dans 70 magasins, des caisses d'autres éditeurs dans les 50 autres, une application de fidélité, un extranet de commande vieillissant, des fours connectés dans 40 magasins et de nombreux tableurs.

Vous êtes directeur (directrice) des services aux franchisés et du numérique d'ORBANELLE depuis octobre 2027, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la présidente, Mme Agathe VERNOUILLAC. Elle vous demande trois travaux : aligner le système d'information du réseau sur « Orbanelle 2031 » et préparer ses projets avec les franchisés (dossier 1) ; organiser, analyser et valoriser les données du réseau (dossier 2) ; auditer, sécuriser et rendre plus responsable le système d'information des boulangeries (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation d'ORBANELLE et chiffres clés

ORBANELLE est une société par actions simplifiée créée en 2004 à Calvagne, une ville moyenne du Centre-Est, par Mme Agathe VERNOUILLAC, sa présidente et actionnaire majoritaire ; le reste du capital est détenu par des cadres de la société. Son siège, son laboratoire de recettes et son centre de formation sont installés à Calvagne. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**Le franchiseur et son modèle**

| Élément | Description |
|---|---|
| Enseigne | « Les Fournils d'Orbanelle » : boulangeries-pâtisseries situées dans des villes moyennes et des centres commerciaux |
| Franchisés | entrepreneurs indépendants qui exploitent les boulangeries ; ORBANELLE n'en exploite aucune |
| Services rendus par le franchiseur | enseigne, recettes et savoir-faire, formation, référencement des fournisseurs, communication, système d'information du réseau |
| Rémunération du franchiseur | droits d'entrée ; redevance d'exploitation, proportionnelle au chiffre d'affaires des magasins ; redevance informatique, mensuelle et par magasin ; formation |
| Approvisionnement | chaque franchisé commande lui-même la farine auprès de deux meuniers référencés, les Moulins de TERNAUVE et la Minoterie GERBAUDEL, et les autres produits auprès de fournisseurs référencés, par l'extranet du franchiseur ou directement ; ORBANELLE n'a ni centrale d'achat ni entrepôt |

**Le réseau en 2027**

| Donnée | Valeur |
|---|---|
| Boulangeries franchisées | 120 |
| Franchisés | 85, dont certains possèdent plusieurs magasins |
| Personnes travaillant dans les magasins (salariés des franchisés : boulangers, pâtissiers, vendeurs, apprentis, saisonniers) | 1 400 |
| Passages en caisse | 22 millions |
| Chiffre d'affaires hors taxes des magasins | 180 M€ |
| Invendus | 9 % de la production |
| Part des ventes passées par la commande en ligne et l'application de fidélité | 4 % |
| Clients inscrits au programme de fidélité | 260 000 |

**ORBANELLE en 2027**

| Donnée | Valeur |
|---|---|
| Salariés au 31/12/2027 | 150, dont 14 à la direction des systèmes d'information (DSI) |
| Chiffre d'affaires | 19 M€ |
| Dépenses du système d'information du réseau | environ 2,4 M€ |

**Le système d'information du réseau en quelques lignes**

- **Caisses** : la caisse commune, logiciel accessible en ligne sur abonnement de l'éditeur OPALDIS Logiciels, dans 70 magasins ; des caisses de trois autres éditeurs dans les 50 autres, exploités par des franchisés venus d'autres enseignes. Les ventes remontent au siège chaque jour pour la caisse commune, par un fichier mensuel pour les autres caisses.
- **Commandes** : un extranet de commande développé en 2012.
- **Clients** : une application de fidélité et le site de l'enseigne ; la commande en ligne avec retrait en magasin, en test dans 12 magasins.
- **Fournils et magasins** : des fours connectés dans 40 magasins ; des écrans d'affichage dynamique.
- **Siège** : l'ERP du franchiseur (facturation des redevances, comptabilité) ; la messagerie et la bureautique ; une salle informatique ; de nombreux tableurs, au siège comme dans les magasins.
- **Projet** : généraliser la caisse commune et la commande en ligne aux 120 magasins avec l'ESN SERVALDÈNE Numérique ; le contrat est en négociation au début de 2028.

**Le plan « Orbanelle 2031 » (novembre 2027)**

1. Passer de 120 à 160 boulangeries en 2031, avec un système d'information commun à tous les magasins.
2. Porter de 4 % à 15 % la part des ventes passées par la commande en ligne et l'application de fidélité.
3. Réduire les invendus de 9 % à 5 % de la production.
4. Réduire l'empreinte environnementale du réseau, y compris celle de son numérique, et mieux protéger ses données.

**Organigramme simplifié (mars 2028)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | présidence | Mme Agathe VERNOUILLAC, présidente ; elle réunit chaque mois le comité de direction |
| Présidente | direction administrative et financière | M. Bruno CASTELMORE |
| Présidente | direction du développement du réseau (recrutement des franchisés, ouvertures, animateurs de secteur) | M. Thibault SALVARGUE |
| Présidente | direction des produits et de la formation (laboratoire de recettes, centre de formation) | Mme Élodie MONTRIVEL |
| Présidente | direction du marketing (enseigne, site, application de fidélité) | Mme Camille ROUSTEAUX |
| Présidente | direction des services aux franchisés et du numérique | vous, depuis octobre 2027 ; sous votre autorité, la DSI (14 personnes), dirigée par M. Nicolas BERTHEVAL, responsable de la DSI |
| — | comité des franchisés | huit franchisés élus par leurs pairs, présidé par M. Alain GRESSOUD ; il est consulté sur la vie du réseau et n'a aucun pouvoir de décision sur le système d'information |

Le comité de direction réunit la présidente et les cinq directeurs (directrices).

### ANNEXE 3.1 – Le programme de fidélité et la commande en ligne (demande de Mme Agathe VERNOUILLAC et constats préalables de Mme Camille ROUSTEAUX, directrice du marketing, février 2028)

**A. La demande de la présidente (comité de direction du lundi 7 février 2028)**

« Le programme de fidélité et la commande en ligne doivent porter la part de nos ventes passées par ces canaux de 4 % à 15 % d'ici 2031. Or, en 2027, ils nous ont valu 6 000 réclamations de clients. Je veux savoir s'ils fonctionnent comme prévu, si les points et les commandes sont justes, si les données de nos 260 000 clients sont protégées et si nos propres règles sont respectées, au siège comme dans les magasins. Je confie cette mission à l'auditrice interne, avec l'appui d'un cabinet ; j'attends son rapport au comité de direction de juin 2028. »

**B. Le programme et les constats préalables de Mme ROUSTEAUX**

- **Le fonctionnement** : le client s'inscrit dans l'application de fidélité ou, en magasin, sur un formulaire papier que le vendeur saisit ensuite dans la caisse commune ; il gagne un point par euro dépensé et reçoit un avantage tous les 100 points. Le programme ne fonctionne que dans les 70 magasins à caisse commune : chaque nuit, la caisse transmet les achats des clients fidèles à l'application, gérée par un prestataire, qui calcule les points et adresse les offres. La commande en ligne, avec retrait en magasin, fonctionne depuis l'application dans 12 magasins : la commande s'affiche sur une tablette du magasin, que l'équipe doit consulter.
- **Les inscriptions** : 60 % des inscrits se sont inscrits dans l'application et 40 % sur un formulaire papier. Fin 2027, environ 8 000 formulaires attendaient d'être saisis dans les magasins. Sur le formulaire, le client coche une case s'il accepte de recevoir des offres par SMS ou par courriel ; cette réponse n'est pas saisie dans la caisse, et ORBANELLE ne peut pas dire quels clients inscrits sur papier ont accepté de recevoir des offres.
- **Les points** : des clients constatent que les achats d'un jour ne leur ont pas rapporté de points. D'après le prestataire, les points ne sont pas crédités quand la caisse n'a pas transmis les achats de la nuit, ou quand un ticket a été annulé puis ressaisi.
- **La commande en ligne** : environ 100 000 commandes ont été passées en 2027 ; environ 3 % n'étaient pas prêtes à l'heure de retrait choisie par le client, le plus souvent tôt le matin, quand personne n'avait encore regardé la tablette. Aucune alerte ne signale une commande non consultée.
- **Les réclamations de 2027** :

| Motif | Réclamations |
|---|---|
| Points non crédités ou disparus | 3 000 |
| Commande en ligne non prête ou incomplète | 2 000 |
| Offres reçues sans les avoir demandées, désinscription non prise en compte | 1 000 |
| **Total** | **6 000** |

- **Les fichiers de clients** : l'espace des franchisés de l'application permet à chaque franchisé d'exporter la liste des clients fidèles de ses magasins (nom, téléphone, courriel, achats). En 2027, au moins 15 franchisés l'ont fait, sur des clés USB, pour envoyer leurs propres offres par SMS ; aucune trace des exports n'est conservée et personne ne sait ce que sont devenus ces fichiers.
- **Les accès des prestataires** : le prestataire de l'application, OPALDIS Logiciels et l'agence de communication qui prépare les campagnes disposent de 40 comptes d'administration de l'application ; 12 appartiennent à des personnes qui ne travaillent plus sur le programme. Les accès n'ont jamais été revus.
- **Les règles** : la charte du programme, rédigée en 2022, fixe le barème des points, le délai de crédit des points (48 heures) et la durée de conservation des données des clients inactifs (trois ans) ; personne ne vérifie qu'elle est appliquée.

**C. La mission**

- **L'équipe** : Mme Hélène BRUSSANGE, auditrice interne rattachée à la présidente depuis 2024, a jusqu'ici audité les magasins (respect des recettes, présentation des vitrines), jamais le système d'information. Elle sera appuyée par le cabinet QUARVEL Conseil (cabinet fictif) pour vingt jours de travail.
- **Le calendrier** : trois mois, de mars à fin mai 2028, pour un rapport au comité de direction de juin 2028.
- **La contrainte** : Mme ROUSTEAUX souhaite étendre la commande en ligne à 30 magasins de plus en mai 2028 « sans attendre la fin de l'audit ».

### ANNEXE 3.2 – La caisse et ses chiffres (note de Mme Maud LOUVERCHE, contrôleuse de gestion, et de M. Yannick TALMONDEAU, responsable de la sécurité des systèmes d'information, février 2028)

**A. Les chiffres de caisse (Mme LOUVERCHE)**

- **À quoi ils servent** : chaque mois, chaque franchisé déclare sur l'extranet le chiffre d'affaires hors taxes de ses magasins ; la redevance d'exploitation est calculée sur ce chiffre d'affaires déclaré. Les ventes remontées par les caisses servent aussi aux comparaisons entre magasins et aux analyses des ventes du réseau.
- **Le rapprochement** : une fois par an, je rapproche dans un tableur, magasin par magasin, les ventes hors taxes remontées par les caisses et le chiffre d'affaires déclaré. Les corrections se règlent par courriel avec les franchisés. Pour 2027 :

| Magasins | Remontée des ventes au siège | Écart moyen entre les ventes hors taxes remontées et le chiffre d'affaires déclaré | Magasins dont l'écart dépasse 3 % |
|---|---|---|---|
| 70 magasins à caisse commune | chaque nuit, automatique | 1 % | 6 |
| 50 magasins aux autres caisses | un fichier par mois, envoyé par courriel par le franchisé | 4 % | 14 |

- **Les journées sans remontée** : en 2027, la caisse commune n'a rien transmis pour environ 300 journées-magasins ; personne n'est prévenu et les tickets de ces journées ne sont rattrapés que si quelqu'un s'en aperçoit. Pour les autres caisses, environ 60 fichiers mensuels sur 600 sont arrivés avec plus d'un mois de retard ou ne sont jamais arrivés.
- **Les annulations et les remises** : dans la caisse commune, les tickets annulés après encaissement représentent en moyenne 1 % des tickets, mais plus de 5 % dans 5 magasins ; les remises manuelles représentent en moyenne 2 % des ventes, mais 8 % dans 3 magasins. Tout vendeur peut annuler un ticket ou accorder une remise, sans validation ni motif. Pour les autres caisses, ORBANELLE ne reçoit pas ces informations.

**B. Les incidents et les fragilités (M. TALMONDEAU)**

- **La panne du samedi 18 décembre 2027** : de 7 h à 10 h, la caisse commune, hébergée par OPALDIS Logiciels, a été inaccessible dans les 70 magasins, à la suite d'un incident chez l'éditeur. Certains magasins ont noté les ventes sur un cahier, d'autres n'ont accepté que les espèces, d'autres ont laissé partir des clients sans payer ; les tickets ont été ressaisis le lundi, quand ils l'ont été. OPALDIS Logiciels a mesuré pour décembre une disponibilité de 99,6 %.
- **Le rançongiciel d'octobre 2027** : chez un franchisé de deux magasins équipés des caisses d'un autre éditeur, un vendeur a ouvert la pièce jointe d'un faux courriel de livraison sur l'ordinateur du bureau ; les fichiers de l'ordinateur et le serveur de la caisse ont été chiffrés. Les deux magasins ont encaissé sur papier pendant deux jours. Les ventes de septembre ont été perdues, faute de copie : le franchisé a déclaré un chiffre d'affaires estimé.
- **Les équipements** : les magasins utilisent des caisses de quatre éditeurs, des tablettes de modèles et d'âges très divers (commande en ligne, fours, fiches de recettes) et des terminaux de paiement fournis par six banques différentes. Certaines tablettes ne reçoivent plus de mises à jour de sécurité. Dans 25 magasins, le réseau sans fil proposé aux clients est aussi celui des caisses et des tablettes. La caisse commune affiche, pour chaque client fidèle, son nom, son téléphone et l'historique de ses achats.

**C. L'échelle d'évaluation des risques proposée par M. TALMONDEAU**

| Niveau | Probabilité | Gravité |
|---|---|---|
| 1 | faible : jamais survenu dans le réseau ni dans une autre enseigne, et aucune de ses causes n'est présente aujourd'hui | limitée : gêne dans un magasin, sans perte de ventes ni de données |
| 2 | moyenne : survenu dans le réseau il y a plus d'un an, ou dans une autre enseigne, ou dont une partie des causes seulement est présente aujourd'hui | sérieuse : ventes perdues ou données inexactes dans quelques magasins, données de quelques clients exposées |
| 3 | forte : survenu dans le réseau depuis moins d'un an, ou dont toutes les causes sont présentes aujourd'hui | grave : encaissement arrêté dans de nombreux magasins, chiffres du réseau faussés, données de nombreux clients divulguées |

La criticité est le produit de la probabilité et de la gravité, de 1 à 9 : 6 ou plus, risque prioritaire ; 3 ou 4, risque à traiter ; 1 ou 2, risque à surveiller.

### ANNEXE 3.3 – La sécurité dans un réseau d'indépendants (constats de M. Yannick TALMONDEAU et témoignages, février 2028)

**A. Les constats du responsable de la sécurité**

- **Les règles** : ORBANELLE n'a aucune politique de sécurité du système d'information écrite. Une charte informatique de 2019 s'applique aux 150 salariés du siège ; rien n'est écrit pour les magasins.
- **Ce que le franchiseur peut imposer** : les règles du réseau permettent à ORBANELLE d'imposer aux franchisés les outils communs (caisse commune, application, extranet) et les règles de leur usage. Pour le reste (ordinateur du bureau, messagerie, réseau sans fil, tablettes, copies de sauvegarde des magasins), le franchisé décide seul : ORBANELLE ne peut que recommander. Aucune analyse juridique de ces règles n'est attendue.
- **Les comptes de la caisse commune** : dans 50 des 70 magasins, toute l'équipe utilise le même identifiant et le même mot de passe, souvent écrit sur un papier collé à la caisse. Les comptes ne sont jamais supprimés au départ d'un apprenti ou d'un saisonnier : la caisse commune compte environ 1 300 comptes actifs pour environ 800 personnes travaillant dans ces 70 magasins. Le réseau accueille environ 150 apprentis par an.
- **Les accès à distance** : OPALDIS Logiciels et les trois autres éditeurs se connectent à distance aux caisses pour la maintenance, à tout moment, sans prévenir les magasins ni le siège.
- **Les coupures de la connexion** : en 2027, les magasins ont signalé 180 coupures de la connexion à internet de plus d'une heure. Aucune procédure n'est écrite : certains magasins ferment la caisse et encaissent sur un cahier, d'autres refusent les cartes bancaires. Selon OPALDIS Logiciels, la caisse commune peut enregistrer les ventes sur le terminal pendant une coupure et les transmettre au retour de la connexion, si cette fonction est activée magasin par magasin ; elle ne l'est dans aucun.
- **Les sauvegardes du siège** : les serveurs du siège (ERP, extranet) sont copiés chaque semaine ; aucune copie n'a jamais été restaurée pour vérifier qu'elle est utilisable.
- **La sensibilisation** : aucune formation à la sécurité n'est proposée aux équipes des magasins ; l'hameçonnage n'est abordé ni dans la formation initiale des franchisés ni dans celle des apprentis.

**B. Les témoignages**

- **Mme Sandrine POULVERAC, franchisée de trois magasins à caisse commune** : « Un code par personne, à 6 h, avec la file d'attente, ce n'est pas possible. Et je n'ai pas envie qu'on me dise comment organiser mon équipe. »
- **M. Rémi CHASTELOUP, le franchisé touché par le rançongiciel** : « Personne ne m'avait dit quoi faire. J'ai appelé un informaticien du quartier, qui a tout réinstallé. Je ne savais même pas que mon éditeur pouvait se connecter à ma caisse. »
- **Une vendeuse d'un magasin de centre commercial** : « Quand internet coupe, on sort le cahier ; le lundi, la responsable ressaisit, quand elle a le temps. Les clients fidèles perdent leurs points. »
- **M. Nicolas BERTHEVAL, responsable de la DSI** : « Nous ne sécuriserons pas 120 magasins depuis Calvagne avec 14 personnes. Il nous faut quelques règles simples que les franchisés appliquent, et savoir quoi faire quand la caisse s'arrête. »
- **M. Alain GRESSOUD, président du comité des franchisés** : « Imposez ce qui protège tout le réseau, mais expliquez-le ; pour le reste, aidez-nous. »

### ANNEXE 3.4 – Un réseau plus responsable (note de Mme Camille ROUSTEAUX, directrice du marketing, et demande du comité des franchisés, février 2028)

**A. La note de Mme ROUSTEAUX**

- **Les clients sans application** : depuis septembre 2027, la commande en ligne et les offres de fidélité ne passent plus que par l'application ; la carte de fidélité en papier a été supprimée. Les clients inscrits sur papier (40 % des inscrits) qui n'ont pas installé l'application ne reçoivent plus d'offres. Les clients de plus de 65 ans représentent 25 % des clients fidèles ; plusieurs ont écrit qu'ils « ne peuvent plus profiter du programme », faute de téléphone récent ou parce que l'application est difficile à lire.
- **Le ciblage des offres** : depuis 2027, l'outil du prestataire choisit les offres de chaque client d'après ses habitudes d'achat (produits, jours, heures). Aucune règle n'encadre ce choix ni les données utilisées, et personne ne relit les campagnes. Des collégiens inscrits à l'application reçoivent, à la sortie des cours, des offres de boissons sucrées et de confiseries ; un écho dans la presse locale (fictif) l'a relevé en janvier 2028.
- **Les écrans d'affichage dynamique** : dans les 60 magasins où ils fonctionnent, ils restent allumés jour et nuit, y compris quand le magasin est fermé ; ils diffusent des vidéos en haute définition, renouvelées chaque semaine.
- **Les fours connectés** : dans les 40 magasins équipés, chaque four envoie une mesure de température chaque minute, jour et nuit, à la plateforme du fabricant ; personne ne consulte ces mesures.
- **Les tablettes** : selon un sondage de janvier 2028 auprès de 30 magasins, chaque magasin utilise en moyenne deux tablettes ; elles sont le plus souvent remplacées au bout de deux ans, sur le conseil des animateurs de secteur, alors qu'elles fonctionnent encore. Les anciennes restent dans les réserves ou sont jetées.
- **La mesure** : ORBANELLE ne connaît ni le nombre exact, ni l'âge, ni la consommation des équipements numériques des magasins, ni l'impact environnemental de son système d'information. Le fournisseur des tablettes indique que la fabrication représente l'essentiel de leur impact sur leur durée de vie ; aucun chiffre n'est disponible pour le réseau.

**B. La demande du comité des franchisés (réunion du mardi 15 février 2028)**

« "Orbanelle 2031" veut réduire l'empreinte du numérique du réseau. Avant de nous demander des efforts, mesurez-la, et dites-nous qui décide. Nous ne voulons pas que la commande en ligne laisse de côté nos clients âgés, ni que nos offres choquent les familles. Et nous refusons des indicateurs qui nous demandent du temps de saisie. »

### ANNEXE 3.5 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données des clients du programme de fidélité et de la commande en ligne sont protégées. Elles sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, exactes, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées ; l'organisation doit pouvoir démontrer qu'elle respecte ces règles. Un prestataire qui traite les données pour le compte d'ORBANELLE agit sur ses instructions. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés) est consignée dans un registre et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité. | En vigueur |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |
| Mesure de l'impact environnemental | GHG Protocol, *Corporate Accounting and Reporting Standard* (édition révisée de 2004) et *Scope 3 Standard* (2011) ; méthode Bilan Carbone (ABC, ADEME) ; analyse du cycle de vie ; EcoIndex | Le GHG Protocol et la méthode Bilan Carbone comptabilisent les émissions de gaz à effet de serre, réparties en trois périmètres (*scopes*) : émissions directes, énergie achetée, autres émissions indirectes, dont la fabrication des équipements achetés. L'analyse du cycle de vie mesure plusieurs impacts (climat, ressources, eau, déchets) de la fabrication à la fin de vie. L'EcoIndex note de A à G l'impact d'une page web d'après sa complexité, son poids et le nombre de ses requêtes. | En vigueur |

### Travail à faire

« Orbanelle 2031 » compte sur le programme de fidélité et la commande en ligne pour faire passer les ventes de ces canaux de 4 % à 15 %, veut un système d'information commun à tous les magasins, mieux protéger les données du réseau et réduire l'empreinte de son numérique. Or le programme de fidélité a suscité 6 000 réclamations en 2027, les chiffres de caisse sur lesquels repose la redevance d'exploitation divergent des déclarations, les magasins partagent leurs mots de passe et ne savent pas encaisser quand la connexion tombe, et personne ne mesure l'impact environnemental du numérique des magasins. Mme VERNOUILLAC vous demande de préparer l'audit du programme de fidélité et de la commande en ligne, d'évaluer les risques des caisses et de fiabiliser leurs données, de proposer la politique de sécurité du réseau, puis une gouvernance du système d'information orientée vers la responsabilité sociétale et la mesure de son impact environnemental. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.5 ainsi que vos connaissances professionnelles.

**3.1 – L'audit du programme de fidélité et de la commande en ligne (3 points)**

a) Après avoir défini l'audit du système d'information, présentez, à partir de l'annexe 3.1, la conduite de la mission d'audit du programme de fidélité et de la commande en ligne : ses objectifs, son périmètre, ses étapes et ses livrables dans le délai fixé, en tenant compte du souhait de la directrice du marketing d'étendre la commande en ligne en mai 2028. Aucune note de synthèse n'est à rédiger.

b) Retenez quatre critères de performance et de conformité, la fiabilité, l'efficacité, la sécurité et la conformité au RGPD, et précisez pour chacun un point de contrôle tiré de l'annexe 3.1 et la façon de le vérifier. Le RGPD n'est à mobiliser qu'en principe ; aucune analyse juridique, aucune écriture, aucune règle comptable ni aucun audit légal ne sont attendus.

**3.2 – Les risques des caisses et la fiabilité de leurs données (3,5 points)**

a) Identifiez, à partir de l'annexe 3.2, quatre risques de la caisse commune et des caisses du réseau, formulés chacun comme un événement redouté et rattachés chacun à une catégorie différente de la typologie des risques du système d'information (cybermenace, défaillance opérationnelle, risque réglementaire, risque métier), puis évaluez-les avec l'échelle de l'annexe 3.2 C.

b) Après avoir défini la fiabilisation d'un système d'information comptable et décisionnel, proposez quatre mesures de fiabilisation des données de caisse qui servent au chiffre d'affaires déclaré, à la redevance d'exploitation et aux analyses, chacune reliée à un constat de l'annexe 3.2 et précisée par sa nature (préventive ou détective) et son responsable, puis indiquez l'ordre dans lequel vous les engageriez au vu de votre évaluation. Aucune règle fiscale, aucune écriture ni aucune règle comptable ne sont attendues.

**3.3 – La politique de sécurité du réseau, les accès et la continuité de l'encaissement (3 points)**

a) Après avoir défini la politique de sécurité du système d'information, proposez, à partir de l'annexe 3.3, celle du réseau « Les Fournils d'Orbanelle », fondée sur l'analyse des risques : ses objectifs, son périmètre, son organisation et quatre règles, en distinguant les règles que le franchiseur impose de celles qu'il recommande aux franchisés.

b) Proposez les dispositifs de gestion des identités et des accès des salariés des magasins et des éditeurs, puis l'organisation de la continuité de l'encaissement en cas de coupure de la connexion ou de panne de la caisse commune, en distinguant la continuité de la reprise et en proposant, pour l'encaissement, une durée maximale d'interruption et une perte de données admissibles. Aucun paramétrage d'équipement ni aucune démarche de reconnaissance formelle d'une norme ne sont attendus.

**3.4 – Une gouvernance du système d'information responsable et la mesure de son impact (3,5 points)**

a) Après avoir défini une gouvernance du système d'information orientée vers la responsabilité sociétale, proposez, à partir de l'annexe 3.4, celle du système d'information du réseau : l'instance qui la porte, ses participants et son rôle, puis trois mesures, l'une d'inclusion, une d'éthique et une de sobriété, chacune appuyée sur un fait de l'annexe.

b) Présentez la démarche de mesure de l'impact environnemental du système d'information des magasins et deux outils de mesure adaptés, puis proposez trois indicateurs de cet impact, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte n'est demandé.
