# DSCG UE 5 — Management des systèmes d'information — Exercice d'entraînement n° 84

**DOSSIER 3 – SÉCURISER LES VERSEMENTS AUX AUTEURS ET RENDRE PLUS SOBRE LE TRAITEMENT DES ÉCOUTES (12 points)**

Durée conseillée : 54 min (12 points sur 40, pour une épreuve de 3 heures, coefficient 1 ; environ 4,5 minutes par point).

Réglementation applicable au 31/12/2026, sauf mention contraire.

**Document et matériel autorisés** : aucun document ni aucun matériel n'est autorisé. En conséquence, tout usage d'une calculatrice est interdit et constituerait une fraude.

Ce dossier est l'un des trois dossiers indépendants du sujet d'entraînement complet n° 28, construits sur un même cas : la présentation et l'annexe 1.1 sont communes aux trois dossiers ; chaque dossier comporte en outre ses propres annexes.

### AVERTISSEMENT

Si le texte du sujet, de ses questions ou de ses annexes vous conduit à formuler une ou plusieurs hypothèses, il vous est demandé de la (ou les) mentionner explicitement dans votre copie. Toutes les réponses devront être justifiées.

Il vous est demandé d'apporter un soin particulier à la présentation de votre copie et à la qualité rédactionnelle.

---

## Présentation

Nous sommes en avril 2028. VOXARIANE est une société civile créée en 1998 à Ravelnay, une grande ville de l'Ouest. Organisme de gestion collective, elle gère les droits de 38 000 auteurs d'œuvres sonores, qui en sont les associés : auteurs de fictions et de documentaires sonores, de podcasts et de livres audio, adaptateurs et traducteurs. Elle perçoit les droits auprès des radios, des plateformes d'écoute en ligne, des éditeurs de livres audio et de sociétés sœurs étrangères, identifie les œuvres écoutées, puis répartit les sommes aux auteurs quatre fois par an, après une retenue pour frais de gestion. En 2027, VOXARIANE a perçu 220 M€ de droits, traité 6 milliards de lignes d'écoute déclarées et employé 210 salariés. Les organisations, les personnes, les lieux et les données de ce cas sont fictifs.

Le plan « Cap Écoute 2031 », adopté en décembre 2027, fixe quatre objectifs. Le premier est de porter de 80 % à 95 % la part des écoutes identifiées automatiquement et de répartir les droits trois mois après l'écoute, contre neuf aujourd'hui. Le deuxième est de ramener le taux de frais de gestion de 10 % à 8 % des droits perçus. Le troisième est d'offrir aux auteurs un portail unique pour déclarer leurs œuvres, suivre leurs écoutes et recevoir leurs droits. Le quatrième est de réduire l'empreinte environnementale du numérique et de mieux protéger les données et les versements. Le système d'information reste ancien : une application de gestion des droits développée en interne en 2003, un moteur d'identification des écoutes, un portail des membres, un progiciel de gestion financière et de nombreux tableurs.

Vous êtes directeur (directrice) de la transformation numérique et des données de VOXARIANE depuis janvier 2028, membre du comité de direction, et vous avez autorité sur la direction des systèmes d'information. Vous rendez compte à la directrice générale, Mme Héloïse MARCAVEL. Elle vous demande trois travaux : aligner le système d'information sur « Cap Écoute 2031 » et conduire la refonte de la répartition (dossier 1) ; organiser, analyser et valoriser les données des œuvres et des écoutes, et piloter le coût du SI (dossier 2) ; sécuriser les versements aux auteurs et rendre plus sobre le traitement des écoutes (dossier 3). L'annexe 1.1 est commune aux trois dossiers, qui sont indépendants ; chaque dossier comporte en outre ses propres annexes. Pour conduire ce travail, vous vous appuierez sur les annexes fournies ainsi que sur vos connaissances professionnelles.

### ANNEXE 1.1 – Présentation de VOXARIANE et chiffres clés

VOXARIANE est une société civile créée en 1998 à Ravelnay, une grande ville de l'Ouest, où se trouvent son siège et sa salle informatique. Organisme de gestion collective, elle gère pour le compte de ses associés, les auteurs, les droits dus lorsque leurs œuvres sonores sont diffusées ou écoutées. L'exercice coïncide avec l'année civile : l'exercice 2027 est le dernier exercice clos.

**La gestion collective en quelques lignes**

| Étape | Ce que fait VOXARIANE |
|---|---|
| Percevoir | elle autorise les radios, les plateformes d'écoute en ligne et les éditeurs de livres audio à exploiter les œuvres de son répertoire et perçoit auprès d'eux les droits prévus par les contrats ; elle perçoit aussi les droits collectés à l'étranger par des sociétés sœurs pour les œuvres de ses auteurs |
| Identifier | les utilisateurs (radios, plateformes, éditeurs) déclarent les œuvres diffusées ou écoutées sous forme de lignes d'écoute ; VOXARIANE rapproche chaque ligne d'une œuvre de son répertoire pour savoir à quels auteurs revient le droit |
| Répartir | quatre fois par an, elle calcule la part de chaque auteur selon les règles de répartition votées par l'assemblée générale, retient les frais de gestion, verse les droits et adresse à chaque auteur un relevé |

**Les auteurs et le répertoire**

| Donnée | Valeur |
|---|---|
| Auteurs associés | 38 000 : environ 15 000 auteurs de podcasts, 12 000 auteurs de fictions et de documentaires sonores, 7 000 auteurs de livres audio, 4 000 adaptateurs et traducteurs |
| Répertoire | 1,8 million d'œuvres déclarées par les auteurs |

**L'activité en 2027**

| Donnée | Valeur |
|---|---|
| Droits perçus | 220 M€ : plateformes d'écoute en ligne 110 M€ (50 %), radios 66 M€ (30 %), éditeurs de livres audio 22 M€ (10 %), sociétés sœurs étrangères 22 M€ (10 %) |
| Frais de gestion | 10 % des droits perçus, soit environ 22 M€, qui financent le fonctionnement de VOXARIANE |
| Répartitions | quatre par an, en mars, juin, septembre et décembre |
| Lignes d'écoute déclarées par les utilisateurs | 6 milliards |
| Part des écoutes identifiées automatiquement | 80 % |
| Délai moyen entre l'écoute et le versement des droits à l'auteur | neuf mois |
| Droits en attente d'identification à la fin de 2027 | environ 15 M€ |

**Les instances**

| Instance | Composition et rôle |
|---|---|
| Assemblée générale des associés | les 38 000 auteurs ; elle se réunit chaque année en juin et vote notamment les règles de répartition |
| Conseil d'administration | 18 auteurs élus par l'assemblée générale ; il est présidé par M. Bastien CORVALENNE, auteur de documentaires sonores |
| Directrice générale | Mme Héloïse MARCAVEL ; elle dirige VOXARIANE et rend compte au conseil d'administration |
| Comité de direction | la directrice générale et les cinq directeurs (directrices) de l'organigramme ci-dessous ; il se réunit chaque semaine |

**L'effectif au 31/12/2027 (210 salariés)**

| Direction | Effectif |
|---|---|
| Direction générale (secrétariat général, juridique, communication) | 20 |
| Direction des perceptions | 35 |
| Direction de la documentation et des répartitions | 70 |
| Direction des relations avec les auteurs | 30 |
| Direction administrative et financière | 25 |
| Direction de la transformation numérique et des données | 30, dont la direction des systèmes d'information (DSI) : 26 personnes |

Les dépenses du système d'information se sont élevées à environ 5 M€ en 2027.

**Organigramme simplifié (avril 2028)**

| Rattachement | Fonction | Titulaire |
|---|---|---|
| — | direction générale | Mme Héloïse MARCAVEL, directrice générale |
| Directrice générale | direction des perceptions (relations avec les radios, les plateformes, les éditeurs et les sociétés sœurs) | M. Fabrice LANTHERMOZ |
| Directrice générale | direction de la documentation et des répartitions | Mme Sophie BRESSOLIAC |
| Directrice générale | direction des relations avec les auteurs | Mme Camille ORVENNES |
| Directrice générale | direction administrative et financière | M. Pascal TRÉMOUVILLE |
| Directrice générale | direction de la transformation numérique et des données | vous, depuis janvier 2028 ; sous votre autorité, la DSI (26 personnes), dirigée par M. Julien CASTELBRUNE, responsable de la DSI |

**Le système d'information en quelques lignes**

- **Application de gestion des droits** : développée en interne en 2003 ; elle gère les membres, les œuvres, les contrats avec les utilisateurs et le calcul de la répartition ; elle est maintenue par une petite équipe, dont deux développeurs partent à la retraite en 2029.
- **Moteur d'identification des écoutes** : il rapproche les lignes d'écoute déclarées du répertoire ; les traitements de masse sont exécutés chez un hébergeur en nuage.
- **Portail des membres et application mobile** : déclaration des œuvres, relevés de droits, coordonnées bancaires des auteurs.
- **Progiciel de gestion financière** : versements aux auteurs et comptabilité.
- **Échanges avec l'extérieur** : fichiers échangés avec les utilisateurs et les sociétés sœurs.
- **Autres** : une salle informatique au siège ; de nombreux tableurs.
- **Projet** : refonte du moteur de répartition, préparée avec l'ESN QUERVANT Numérique.

**Le plan « Cap Écoute 2031 » (décembre 2027)**

1. Porter de 80 % à 95 % la part des écoutes identifiées automatiquement et verser les droits trois mois après l'écoute, contre neuf mois en 2027.
2. Ramener le taux de frais de gestion de 10 % à 8 % des droits perçus.
3. Offrir aux auteurs un portail unique pour déclarer leurs œuvres, suivre leurs écoutes et recevoir leurs droits.
4. Réduire l'empreinte environnementale du numérique et mieux protéger les données et les versements.

### ANNEXE 3.1 – Le scénario redouté (note de Mme Aurore LESCAVIN, responsable de la sécurité des systèmes d'information, et de M. Pascal TRÉMOUVILLE, directeur administratif et financier, mars 2028)

**A. L'origine de la note**

Le mardi 14 mars 2028, la veille de la répartition de mars, une gestionnaire de la direction de la documentation et des répartitions a remarqué par hasard qu'un auteur allait recevoir cinquante fois son montant habituel : un paramètre saisi le matin même était faux. Il a été corrigé à temps. Le comité de direction nous a demandé d'analyser ce qui se passerait si une erreur de ce type n'était découverte qu'après le versement.

**B. Le scénario étudié (hypothèse de travail)**

- **La saisie des paramètres** : les paramètres des règles de répartition (pondérations par type de diffusion, par durée écoutée, par source de droits) sont saisis dans l'application de gestion des droits par l'un des deux développeurs qui la connaissent, sans relecture par la direction de la documentation et des répartitions et sans comparaison automatique avec la répartition précédente.
- **L'erreur** : pour la répartition du jeudi 15 juin 2028, qui porte sur environ 50 M€ versés à environ 30 000 auteurs, la pondération des diffusions de nuit des radios est saisie à 1 au lieu de 0,1. Le total versé ne change pas, mais il est mal partagé : environ 4 M€ sont attribués à tort, versés en trop à environ 3 000 auteurs d'œuvres diffusées la nuit et manquant d'autant à environ 9 000 autres auteurs.
- **Les relevés** : le mardi 20 juin, les relevés de droits, faux, sont mis en ligne sur le portail des membres et envoyés par courriel aux auteurs.
- **La découverte** : le jeudi 6 juillet, trois semaines après le versement, des auteurs de documentaires diffusés la nuit signalent des montants dix fois supérieurs à l'habitude ; la DSI confirme l'erreur le lundi 10 juillet. Entre-temps, des auteurs lésés ont commencé à appeler la direction des relations avec les auteurs, qui reçoit d'habitude environ 400 appels par semaine.
- **Le recalcul** : l'application ne conserve ni les données ni les paramètres tels qu'ils étaient le jour du calcul. Pour refaire la répartition de juin, les deux développeurs devraient d'abord reconstituer cet état, ce qu'ils estiment à six semaines de travail, puis préparer la répartition de septembre, qui mobilise les mêmes personnes. La correction ne pourrait donc être versée qu'avec la répartition de septembre, qui serait elle-même retardée d'environ trois semaines.
- **Les trop-perçus** : ils seraient retenus sur les répartitions suivantes des auteurs concernés ; certains d'entre eux ne perçoivent presque plus de droits ou résident à l'étranger.

**C. Les remarques du directeur administratif et financier**

« Les droits perçus et non encore versés figurent dans nos comptes comme des dettes envers les auteurs, de même que les quelque 15 M€ de droits en attente d'identification ; nos frais de gestion, environ 22 M€ par an, financent notre fonctionnement. Une erreur de répartition ne change pas le total versé, mais elle fausse ce que nous devons à chaque auteur. Pour payer sans attendre les 9 000 auteurs lésés, il faudrait avancer environ 4 M€ sur notre trésorerie, puis récupérer les trop-perçus au fil des répartitions ; j'estime à environ 0,5 M€ la part qui ne serait jamais récupérée. La situation au 30 juin est présentée au conseil d'administration en septembre, et les comptes de l'exercice 2028 seront arrêtés au printemps 2029. Je ne demande aucune analyse comptable : je veux savoir quels montants, quelles échéances et quelles informations seraient touchés. »

**D. Les référentiels évoqués en interne**

- **Mme Aurore LESCAVIN** : « ISO/IEC 27001:2022 nous aiderait à traiter ce risque comme nos autres risques de sécurité de l'information. »
- **M. Pascal TRÉMOUVILLE** : « Je pense plutôt à ISO 22301:2019 : c'est la continuité de nos versements qui est en jeu. »
- **Le délégué à la protection des données, juriste au secrétariat général** : « Les relevés et les montants dus à chaque auteur sont des données personnelles : le RGPD s'applique. »

Personne ne sait dire ce que chacun de ces référentiels apporterait.

**E. L'échelle d'impact retenue par le comité de direction**

| Niveau | Processus et auteurs | Continuité de service | États financiers |
|---|---|---|---|
| 1 – Mineur | moins de 100 auteurs touchés ; correction dans le travail courant | aucune répartition fausse ni retardée | moins de 0,1 M€ mal attribué |
| 2 – Significatif | 100 à 1 000 auteurs touchés ; réclamations traitées par la direction des relations avec les auteurs | une répartition retardée d'une semaine au plus | 0,1 à 1 M€ mal attribué, sans perte |
| 3 – Grave | 1 000 à 10 000 auteurs touchés ; relevés à refaire | une répartition fausse, ou retardée de plus d'une semaine | 1 à 5 M€ mal attribués, ou une perte de 0,1 à 1 M€ |
| 4 – Critique | plus de 10 000 auteurs touchés ; conseil d'administration saisi, confiance des associés atteinte | deux répartitions successives fausses ou retardées | plus de 5 M€ mal attribués, ou une perte de plus de 1 M€ |

La perte est la somme versée à tort qui ne serait jamais récupérée. Le niveau d'impact d'un scénario est le plus élevé des niveaux atteints sur les trois axes. Un scénario de niveau 3 ou 4 désigne un processus critique, qui doit disposer de mesures de prévention, de détection et de reprise.

### ANNEXE 3.2 – Les comptes des auteurs (chronologie des incidents établie par Mme Aurore LESCAVIN, responsable de la sécurité des systèmes d'information, et constats de M. Julien CASTELBRUNE, responsable de la DSI, février 2028)

**A. Les trois versements détournés en 2027**

| Répartition | Ce qui s'est passé | Montant détourné |
|---|---|---|
| Mars 2027 | Une autrice de podcasts n'a pas reçu ses droits : ses coordonnées bancaires avaient été remplacées sur le portail huit jours avant la répartition, lors d'une connexion avec son identifiant et son mot de passe depuis un pays où elle ne s'est jamais rendue. En février, elle avait répondu à un faux courriel « VOXARIANE » qui l'invitait à vérifier son relevé. | 5 000 € |
| Juin 2027 | Un traducteur a découvert en juillet que ses droits avaient été versés sur un compte inconnu ; son mot de passe, identique à celui qu'il utilisait sur un site de commerce en ligne piraté en 2026, avait été réutilisé. | 12 000 € |
| Décembre 2027 | Un auteur de fictions sonores âgé n'a pas reçu ses droits : ses coordonnées bancaires avaient été modifiées depuis l'application mobile, trois jours avant la répartition. | 8 000 € |

Dans les trois cas, l'auteur n'a reçu aucun message l'informant du changement, et VOXARIANE lui a versé ses droits une seconde fois.

**B. Les constats de la DSI**

- **La connexion** : les auteurs se connectent au portail et à l'application mobile par un identifiant et un mot de passe seulement ; la même connexion permet de consulter les relevés et de modifier les coordonnées bancaires. Environ 1 500 changements de coordonnées bancaires sont faits chaque année, dont 60 % dans les deux semaines qui précèdent une répartition ; aucun n'est confirmé auprès de l'auteur. Les salariés se connectent à l'application de gestion des droits et au progiciel de gestion financière par un mot de passe seulement.
- **Les coordonnées bancaires** : saisies sur le portail, elles sont copiées chaque nuit dans l'application de gestion des droits de 2003, où elles sont stockées en clair ; tout salarié qui a accès à l'application peut les lire, à la direction de la documentation et des répartitions, à la direction des relations avec les auteurs et à la DSI. Elles figurent aussi dans le fichier des montants à verser, déposé chaque trimestre dans un dossier partagé, puis importé à la main dans le progiciel de gestion financière.
- **Le réseau** : le portail, accessible depuis Internet, l'application de gestion des droits, le progiciel de gestion financière et les postes de travail des salariés sont sur un même réseau ; depuis le serveur du portail, on peut atteindre directement la base de données de l'application de 2003.
- **Les comptes d'administration** : l'application de 2003, le portail et le progiciel ont chacun un compte d'administration unique, dont le mot de passe est connu de 12 personnes de la DSI ; il n'a pas été changé depuis le départ de deux administrateurs en 2026. Depuis mars 2028, QUERVANT Numérique, l'ESN qui prépare la refonte du moteur de répartition, utilise le compte d'administration de l'application de 2003 pour étudier les règles programmées et préparer sa proposition, sans date de fin. Les actions faites avec ces comptes ne sont rattachées à aucune personne.
- **Les traitements chez l'hébergeur** : le contrat de l'hébergeur en nuage, qui exécute les traitements de masse du moteur d'identification des écoutes, ne précise ni qui surveille ces traitements, ni qui prévient VOXARIANE en cas d'incident, ni qui peut accéder aux données.

**C. Les responsabilités (note de Mme LESCAVIN)**

- « Personne n'est désigné responsable du moteur de répartition : la DSI dit que les règles relèvent de la direction de la documentation et des répartitions, qui répond que le calcul est un programme de la DSI. »
- « Le portail a été voulu par la direction des relations avec les auteurs et développé par la DSI ; personne ne valide ses évolutions ni ses règles de connexion. »
- « Le progiciel de gestion financière est utilisé par la direction administrative et financière ; les montants à verser y sont importés sans aucun contrôle des changements de coordonnées bancaires. »
- « Je suis rattachée au responsable de la DSI depuis mon arrivée en 2025 et je consacre la moitié de mon temps à administrer le réseau. Je n'ai jamais présenté la sécurité au comité de direction. »
- « Le délégué à la protection des données n'a été informé d'aucun des trois détournements. »
- « Aucune instance ne suit les risques des systèmes qui portent les versements. »

**D. La demande de la directrice générale**

« Je ne veux plus qu'un auteur puisse être volé avec un simple mot de passe, et je veux savoir qui répond de quoi. Mais les auteurs ne doivent pas renoncer au portail : la moitié d'entre eux s'y connectent depuis leur téléphone, et beaucoup sont âgés. »

### ANNEXE 3.3 – Le coût environnemental des écoutes (note de M. Julien CASTELBRUNE, responsable de la DSI, mars 2028)

- **Les traitements de masse** : chaque mois, le moteur d'identification des écoutes traite les lignes reçues dans le mois, environ 0,5 milliard, et transmet les écoutes identifiées à l'application de gestion des droits. Avant chaque répartition, il retraite en outre toutes les lignes d'écoute reçues depuis 2015, soit près de 30 milliards de lignes, dont environ 1,5 milliard de lignes nouvelles du trimestre, pour rapprocher les lignes encore non identifiées des œuvres déclarées depuis le traitement précédent ; les lignes déjà identifiées, qui ne changent pas, sont recalculées à chaque fois. Ce retraitement dure environ quatre jours chez l'hébergeur en nuage et représente l'essentiel de la puissance de calcul que nous lui louons.
- **Le rythme** : pour verser les droits trois mois après l'écoute, comme le prévoit « Cap Écoute 2031 », nous envisageons de traiter les écoutes chaque semaine. Si le retraitement complet de l'historique était conservé à ce rythme, ces retraitements seraient environ treize fois plus nombreux.
- **Les fichiers des déclarations** : les fichiers bruts reçus des utilisateurs depuis 2015 sont tous gardés, en quatre copies : deux chez l'hébergeur, une à la salle informatique du siège et une sur les disques de l'équipe chargée des échanges, soit environ 800 To, tous sur un stockage immédiatement accessible. Les fichiers des années anciennes ne sont presque jamais ouverts, sauf lors de rares réclamations.
- **La salle informatique du siège** : 40 serveurs physiques, allumés jour et nuit, utilisés en moyenne à environ 10 % de leur capacité ; une dizaine n'hébergent plus aucune application utilisée. La climatisation, installée en 2010, fonctionne toute l'année.
- **Le portail des membres** : la page d'accueil pèse environ 10 Mo ; elle lance une vidéo de présentation et affiche des graphiques animés des écoutes, recalculés à chaque connexion. Elle s'affiche lentement sur les téléphones anciens, alors que la moitié des auteurs se connectent depuis leur téléphone.
- **Les postes de travail** : 240 ordinateurs portables (postes des salariés, des prestataires présents au siège et postes de prêt) et leurs écrans sont renouvelés tous les trois ans, par lots entiers, quel que soit leur état ; les anciens postes sont cédés à un négociant, sans que l'on sache s'ils sont réemployés ou recyclés.
- **L'hébergeur** : il propose d'exécuter nos traitements dans trois régions, toutes situées dans l'Union européenne ; deux d'entre elles sont alimentées par une électricité moins carbonée que celle de la région utilisée aujourd'hui, choisie en 2019 pour son prix. Il ne fournit aucun chiffre de consommation ni d'émissions propre à VOXARIANE, et aucune mesure de l'empreinte du numérique de VOXARIANE n'existe.
- **Mon avis** : « Le plus simple est de déplacer nos traitements dans la région la moins carbonée et de louer davantage de puissance pour tenir le rythme hebdomadaire. Le reste est secondaire. »

### ANNEXE 3.4 – Repères (au 31/12/2026)

| Repère | Nom exact et version | Ce qu'il faut en retenir | Statut au 31/12/2026 |
|---|---|---|---|
| Sécurité de l'information | ISO/IEC 27001:2022, *Sécurité de l'information, cybersécurité et protection de la vie privée — Systèmes de management de la sécurité de l'information — Exigences* | Norme d'exigences d'un système de management de la sécurité de l'information fondé sur l'appréciation et le traitement des risques ; son annexe A énumère 93 mesures, organisationnelles, liées aux personnes, physiques et technologiques. | En vigueur |
| Continuité d'activité | ISO 22301:2019, *Sécurité et résilience — Systèmes de management de la continuité d'activité — Exigences* | Norme d'exigences d'un système de management de la continuité d'activité ; elle s'appuie notamment sur une analyse des impacts sur l'activité. | En vigueur |
| Protection des données personnelles | Règlement (UE) 2016/679 du 27 avril 2016 relatif à la protection des personnes physiques à l'égard du traitement des données à caractère personnel (RGPD) | Les données personnelles des auteurs (identité, coordonnées bancaires, montants des droits) sont collectées pour des finalités déterminées, limitées à ce qui est nécessaire, conservées pendant une durée limitée et protégées par des mesures de sécurité appropriées. Une violation de données (destruction, perte, altération, divulgation ou accès non autorisés, de manière accidentelle ou illicite) est consignée dans un registre et notifiée à l'autorité de contrôle dans les 72 heures si elle présente un risque pour les personnes. Aucune analyse juridique n'est attendue. | Applicable depuis le 25/05/2018 |
| Écoconception | Référentiel général d'écoconception de services numériques (RGESN), version 2 (2024), publié par l'Arcep et l'Arcom en lien avec l'ADEME | Critères d'écoconception des services numériques, regroupés par thèmes (stratégie, contenus, interface, hébergement, algorithmes…) ; il prévoit notamment qu'un service reste utilisable sur des équipements anciens. | Publié le 17/05/2024 |
| Empreinte du numérique | Loi n° 2021-1485 du 15 novembre 2021 visant à réduire l'empreinte environnementale du numérique en France (REEN) | Sensibilisation au numérique responsable ; limitation du renouvellement des terminaux ; écoconception des services numériques ; centres de données et réseaux moins énergivores. | En vigueur |

### Travail à faire

« Cap Écoute 2031 » veut verser les droits plus vite, mieux protéger les données et les versements, et réduire l'empreinte environnementale du numérique. Or une erreur de saisie d'un paramètre de la répartition pourrait fausser les droits de milliers d'auteurs, trois versements ont été détournés en 2027 avec de simples mots de passe, personne ne répond des systèmes qui portent les versements, et le moteur d'identification retraite tout l'historique des écoutes à chaque répartition. Mme MARCAVEL vous demande d'analyser l'impact du scénario redouté et l'apport des référentiels évoqués, de proposer une architecture de confiance et la répartition des responsabilités sur les systèmes critiques, puis de rendre plus sobre le traitement des écoutes. Vous mobiliserez pour cela les annexes 1.1 et 3.1 à 3.4 ainsi que vos connaissances professionnelles.

**3.1 – L'analyse d'impact d'une erreur de répartition et les référentiels (4 points)**

a) Après avoir défini l'analyse d'impact sur l'activité, conduisez, à partir de l'annexe 3.1, l'analyse d'impact du scénario redouté : évaluez avec l'échelle fournie son impact sur les processus, sur la continuité de service et sur les états financiers, en justifiant chaque niveau par des faits de l'annexe, puis concluez sur le niveau d'impact du scénario et sur ce qu'il implique pour le processus de répartition. Aucune écriture, aucune règle comptable et aucun audit légal ne sont attendus, et aucun calcul n'est demandé.

b) Indiquez ce que chacun des trois référentiels évoqués en interne apporte à la maîtrise de ce risque, en précisant sa nature et une mesure à laquelle il conduit, puis indiquez comment vous les combineriez. Ces référentiels ne sont à citer qu'en principe, sans démarche de reconnaissance formelle d'une norme ni analyse juridique.

**3.2 – L'architecture de confiance du portail des membres et la gouvernance des systèmes critiques (4 points)**

a) Après avoir défini l'architecture de confiance, proposez, à partir de l'annexe 3.2, celle du portail des membres et des versements, en trois volets (authentification, chiffrement, segmentation), chacun justifié par des constats de l'annexe, en tenant compte de la demande de la directrice générale. Aucun paramétrage d'équipement ni aucun essai technique de sécurité n'est attendu.

b) Désignez un propriétaire pour chacun des trois systèmes critiques des versements (moteur de répartition, portail des membres, progiciel de gestion financière), puis précisez, dans un tableau, les rôles et les responsabilités de quatre autres acteurs de leur gouvernance, parmi lesquels la responsable de la sécurité, dont vous justifierez le rattachement, et les prestataires.

**3.3 – Le Green IT des traitements de masse et la transition numérique responsable (4 points)**

a) Après avoir distingué le Green IT de la sobriété numérique, proposez, à partir de l'annexe 3.3, quatre bonnes pratiques Green IT : une d'écoconception des traitements de masse, une d'écoconception du portail des membres, une de mutualisation des serveurs du siège et une sur le cycle de vie des postes de travail, chacune appuyée sur un fait de l'annexe.

b) Proposez une stratégie de transition numérique responsable de l'hébergement des calculs des écoutes, en répondant à l'avis du responsable de la DSI, puis indiquez trois limites de cette stratégie et deux indicateurs de suivi, chacun précisé par sa formule, sa source, sa fréquence, sa cible et son axe. Aucun calcul d'empreinte n'est attendu, et le choix de l'hébergeur n'est pas à remettre en cause.
