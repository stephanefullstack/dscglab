# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 2 – Finance — Exercice d'entraînement n° 105 — Dossier 3 (17 points)

Le sujet et son corrigé ont été construits sur la base de la réglementation applicable au 31/12/2026, sauf mention contraire.

Textes intégrés (fiches datées) : F01 mathématiques financières et conventions, F06 marchés financiers et innovations, F07 risques de taux et de change, trésorerie, F09 éthique, conformité et réglementation bancaire (Bâle III), F10 auteurs et théories, F99 liste noire (à jour au 23/10/2026). Données structurées : `corrige.yaml`, vérifié par `outils/dscgcheck` (coût et taux effectif du crédit renouvelable et du programme de NEU CP ; annuités et coût actuariel avant impôt des deux financements du site ; cap dans trois scénarios, valeur intrinsèque et valeur temps ; position en couronnes, cours à terme, deux options d'achat de couronnes dans trois scénarios ; barème, liste noire, hors-programme ; besoin moyen d'équilibre, note dégradée, coût de la plateforme, interpolations, ratios de couverture du service de la dette, structure financière, seuils du cap et cours d'indifférence vérifiés par script).

Bien que le corrigé mentionne des textes et des auteurs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte sur la pertinence et la cohérence du raisonnement, la justesse des calculs et la qualité de la rédaction. Toute hypothèse explicite et cohérente avec l'énoncé est acceptée. Une erreur n'est sanctionnée qu'une fois : les calculs qui en découlent sont notés en cohérence avec les résultats antérieurs du candidat (par exemple une annuité erronée reprise dans le ratio de couverture ou dans le compte de réserve, ou un cours à terme erroné repris dans la comparaison des couvertures).

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Financement direct ou intermédié selon la taille et la notation ; principes de Bâle III et conditions des banques ; stratégie de financement | `5.1.a` Appréhender le rôle des sources de financement (direct sur les marchés, indirect avec les intermédiaires) et le rôle des banques dans l'économie réelle ; `2.2.b` Mettre en œuvre la déontologie, la conformité et l'organisation déontologique (réglementation bancaire : principes du comité de Bâle) | 3,5 |
| 3.2 Coût et taux effectif du crédit renouvelable et du programme de NEU CP, besoin moyen d'équilibre, note dégradée, recommandation | `6.1.b` Discerner les différents types de financement et de placement | 3 |
| 3.3 Émission de titres numériques : apport de la blockchain, rôle de la plateforme, limites et risques | `5.4.a` Repérer le rôle du numérique et des algorithmes (IA) dans la finance ; `5.4.b` Comprendre le rôle des nouveaux acteurs | 1,5 |
| 3.4 Prêt classique ou financement de projet : coût actuariel, ratio de couverture du service de la dette, clause financière et DFN consolidée, présentation du financement de projet, recommandation | `7.2.a` Comparer les sources de financement et notamment leurs coûts ; `7.2.b` Estimer l'impact du choix d'une source de financement sur la structure financière et identifier ses déterminants ; `7.2.c` Analyser les nouveaux outils de financement | 3,5 |
| 3.5 Cap : mécanisme, valeur intrinsèque et valeur temps, trois scénarios, comparaison sans couverture | `6.2.b` Maîtriser les principaux instruments de couverture du risque de taux ; `6.2.c` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (taux) | 2,5 |
| 3.6 Position en couronnes, appréciation de 5 %, achat à terme et options d'achat de couronnes dans trois scénarios, choix | `6.3.a` Caractériser la position de change courte ou longue, ouverte ou fermée ; `6.3.b` Comprendre le fonctionnement du marché des changes (comptant et à terme) ; `6.3.d` Maîtriser les contrats à terme et optionnels sur les marchés organisés et de gré à gré (change) | 3 |
| **Total** | | **17** |

Répartition par sous-partie : 5.1 : 1,5 point (5.1.a) ; 2.2 : 2 points (2.2.b) ; 6.1 : 3 points (6.1.b) ; 5.4 : 1,5 point (5.4.a 0,5, 5.4.b 1) ; 7.2 : 3,5 points (7.2.a 1,5, 7.2.b 1, 7.2.c 1) ; 6.2 : 2,5 points (6.2.b 1, 6.2.c 1,5) ; 6.3 : 3 points (6.3.a 1, 6.3.b 0,5 avec l'item 3.6-03, 6.3.d 1,5). Part du calcul : environ 8,5 points (3.2-01 à 3.2-04, 3.3-02 en partie, 3.4-01 à 3.4-04, 3.5-02 à 3.5-04, 3.6-01 à 3.6-05). Part de l'analyse : environ 8,5 points. Les questions 3.4 à 3.6 se traitent sans les résultats des questions 3.1 à 3.3 : elles ne doivent pas être sacrifiées faute de temps (`JUR-T15`).

---

### 3.1 Financement direct ou bancaire, et principes de Bâle III (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.1-01 | Financement intermédié : la banque collecte des ressources et prête ; relation de long terme, information privée sur l'emprunteur, analyse et portage du risque de crédit, contrat négocié (clauses financières, garanties) ; financement direct : l'entreprise émet des titres (actions, obligations, NEU CP) achetés par des investisseurs ; relation anonyme, information publique et notation | 0,5 |
| 3.1-02 | Coûts et conditions : le financement de marché exige une taille minimale (environ 300 M€ pour une émission obligataire publique notée), une information financière régulière, une notation et des frais d'émission (environ 1,5 %, soit 4,50 M€ sur 300 M€) ; en échange, des marges plus basses, des durées plus longues et une diversification des prêteurs ; le crédit bancaire coûte plus en marge mais s'adapte à des montants et à des besoins variables, sans publicité | 0,5 |
| 3.1-03 | Application à CALVENDRE : ETI non cotée (384 M€ de chiffre d'affaires, dettes financières de 520,00 M€), notée BBB−, DFN / EBITDA de 2,90 : la banque reste le socle (prêts amortissables, crédit renouvelable, couvertures) ; accès partiel au marché grâce à la note (programme de NEU CP, obligations non cotées souscrites par des assureurs, déjà 80,00 M€) ; une émission publique de 300 M€ dépasserait ses besoins et l'obligerait à une transparence coûteuse : mix banques et investisseurs | 0,5 |
| 3.1-04 | Fonds propres (Bâle III, dont la finalisation de 2017 s'applique dans l'UE depuis le 1er janvier 2025 par le règlement CRR3) : une banque doit détenir des fonds propres de meilleure qualité, en proportion de ses risques pondérés, et des coussins supplémentaires ; le plancher de fonds propres limite l'avantage des modèles internes ; un prêt long à une entreprise notée BBB− consomme davantage de fonds propres, que les actionnaires de la banque rémunèrent cher : la marge augmente (+ 0,30 à 0,50 point au-delà de cinq ans) | 0,5 |
| 3.1-05 | Liquidité : la banque doit détenir assez d'actifs liquides pour faire face à un mois de sorties en situation de crise et financer ses emplois longs par des ressources stables à plus d'un an, plus coûteuses que les dépôts à vue ; d'où le raccourcissement des prêts à sept ans et le refus de porter seule quinze ans de risque ; les principes suffisent : aucun ratio n'est à calculer | 0,5 |
| 3.1-06 | Notation et relation bancaire : la note (interne à la banque et externe) détermine le risque retenu et donc les fonds propres consommés et la marge ; CALVENDRE est au plus bas de la catégorie « investissement » : une dégradation (DFN / EBITDA durablement supérieur à 3,75) renchérirait tous ses financements ; la banque cherche à rentabiliser ses fonds propres par les services (paiements, couvertures) | 0,5 |
| 3.1-07 | Conclusion pour la stratégie : diversifier les sources (NEU CP pour le court terme, investisseurs institutionnels et financement de projet avec des prêteurs spécialisés pour le long terme), garder les banques du groupe pour le crédit renouvelable, les flux et les couvertures, et protéger la note en maîtrisant le rapport DFN / EBITDA (lien avec la question 3.4) | 0,5 |

**Financement direct et intermédié (items 3.1-01 et 3.1-02).** Dans le financement **intermédié** (indirect), la banque s'interpose entre les épargnants et l'entreprise : elle collecte des ressources, prête, analyse le risque de crédit et le porte à son bilan. Elle produit une information privée sur l'emprunteur grâce à une relation de long terme, ce qui réduit l'asymétrie d'information (Akerlof, 1970) et rend le crédit accessible aux entreprises peu connues des marchés ; en contrepartie, elle impose des clauses (clause financière, garanties, information régulière). Dans le financement **direct** (désintermédié), l'entreprise émet des titres (actions, obligations, NEU CP) que des investisseurs achètent : la relation est anonyme et repose sur l'information publique et sur la notation, qui résume le risque de crédit pour des investisseurs qui ne peuvent pas l'analyser eux-mêmes. Le marché offre des marges plus faibles, des durées plus longues et des prêteurs plus nombreux, mais il exige une taille minimale (environ 300 M€ pour une émission obligataire publique notée, annexe 3.2), une information régulière et des frais d'émission (environ 1,5 %, soit 4,50 M€ sur 300 M€). Le crédit bancaire coûte plus en marge, mais il se négocie sur mesure, se tire selon le besoin et reste confidentiel.

**Application à CALVENDRE (item 3.1-03).** Le groupe est une ETI non cotée : 384 M€ de chiffre d'affaires, 520,00 M€ de dettes financières, une DFN de 2,90 fois l'EBITDA. Sa note BBB− (catégorie « investissement ») lui ouvre une partie du marché : un programme de NEU CP pour le court terme et des obligations non cotées placées auprès d'assureurs (80,00 M€ depuis 2024). Une émission obligataire publique ne se justifierait qu'à partir de 300 M€, plus que ses besoins identifiés, et l'obligerait à une information publique régulière qu'une société familiale non cotée n'a pas l'habitude de produire. La banque reste donc le socle du financement (emprunts bancaires de 321,00 M€, crédit renouvelable de 150,00 M€, couvertures), complété par des financements de marché ciblés : un **mix**, plutôt qu'un basculement.

**Bâle III et conditions des banques (items 3.1-04 à 3.1-06).** Les accords de Bâle III, adoptés après la crise de 2007-2009 et finalisés en 2017 (la finalisation s'applique dans l'Union européenne depuis le 1er janvier 2025, par le règlement CRR3), reposent sur trois piliers : exigences minimales de fonds propres, surveillance prudentielle, discipline de marché. Ils pèsent sur les conditions de crédit par deux canaux :
- **les fonds propres** : chaque crédit doit être couvert par des fonds propres de meilleure qualité, proportionnés au risque de l'emprunteur, auxquels s'ajoutent des coussins ; la finalisation de 2017 impose un plancher qui limite l'économie que les grandes banques tiraient de leurs modèles internes (« les règles qui s'appliquent depuis 2025 », dit M. ROSTAGNE). Un prêt de quinze ans à une entreprise notée BBB− mobilise des fonds propres longtemps, et ces fonds propres coûtent cher : la banque relève sa marge (+ 0,30 à 0,50 point au-delà de cinq ans) ;
- **la liquidité** : la banque doit détenir assez d'actifs liquides pour faire face à un mois de sorties de fonds en situation de crise, et financer ses emplois à plus d'un an par des ressources stables (dépôts stables, émissions longues), plus coûteuses que les dépôts à vue. Un prêt long augmente ce besoin de ressources stables : la banque raccourcit ses durées (sept ans au plus).

La **notation** relie ces exigences au cas : plus l'emprunteur est risqué selon la note interne de la banque (et la note externe), plus le crédit consomme de fonds propres et plus la marge monte. CALVENDRE est au plus bas de la catégorie « investissement » ; si son rapport DFN / EBITDA dépassait durablement 3,75, la note passerait en catégorie spéculative, ce qui renchérirait tous ses financements (question 3.2). Les banques cherchent enfin à rentabiliser les fonds propres consommés par des revenus de services (paiements, couvertures), d'où leur demande de « davantage de services ». Le programme n'attend que les principes : aucun chiffre prudentiel de la banque n'est à reconstituer.

**Conclusion pour la stratégie (item 3.1-07).** CALVENDRE doit réserver le crédit bancaire à ce que les banques font le mieux (crédit renouvelable confirmé, gestion des flux, couvertures de taux et de change, qu'elles souhaitent d'ailleurs développer), financer le court terme sur le marché grâce à sa note (question 3.2), et chercher la durée auprès d'investisseurs de long terme (assureurs) ou de prêteurs spécialisés dans le financement de projet (question 3.4). La condition commune est la note : le groupe doit garder un rapport DFN / EBITDA nettement inférieur à 3,75.

**Réponses tolérées** : vocabulaire « désintermédiation » et « intermédiation » ; référence à la sélection adverse (Akerlof, 1970) ou au rôle de la banque qui contrôle l'emprunteur pour le compte des déposants ; citation des noms des exigences de liquidité en toutes lettres ou des chiffres de Bâle III donnés comme ordres de grandeur, sans calcul ; mention du financement participatif ou des NEU MTN comme autres sources directes, s'ils sont écartés pour un groupe de cette taille.

**Erreurs fréquentes**
- Calculer ou prétendre calculer un ratio prudentiel de la banque (hors programme : « principes, sans calcul »).
- Désigner la finalisation de Bâle III (2017) par une appellation informelle, ou présenter ces accords comme encore en négociation.
- Opposer marché et banque sans relier le choix à la taille, à la note et à la structure financière du groupe (`JUR-T13`).
- Recommander une émission obligataire publique sans voir la taille minimale ni le coût de l'information.

**Références** : F06 § 1 (financement direct et indirect, choix selon la taille, la maturité et la note) [V guide p. 72 ; S] ; F09 § 2 (Bâle III : piliers, chronologie, finalisation de 2017, plancher de fonds propres, CRR3 applicable depuis le 1er janvier 2025 ; effets sur le coût et la durée du crédit, rôle de la notation ; aucun calcul) [V page BIS, CRR3 art. 2 et guide p. 61 ; S pour les mécanismes] ; F10 (Akerlof, 1970) [V programme 5.1] ; F99 (notions bancaires hors programme et appellations à éviter) [V].

---

### 3.2 NEU CP ou crédit renouvelable (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.2-01 | Capitaux-jours : 60 × 92 + 100 × 92 + 140 × 91 + 40 × 91 = **31 100 M€ × jours** (besoin moyen 84,97 M€) ; crédit renouvelable (taux 2,65 % + 1,10 % = 3,75 %) : intérêts **3 239,58 k€** ; commission de non-utilisation 0,35 % × (150 × 366 − 31 100) / 360 = 0,35 % × 23 800 / 360 = **231,39 k€** ; coût **3 470,97 k€** ; taux effectif **4,02 %** | 0,5 |
| 3.2-02 | NEU CP (taux 2,65 % + 0,25 % = 2,90 %) : intérêts **2 505,28 k€** ; ligne de secours non tirée 0,35 % × 150 × 366 / 360 = **533,75 k€** ; frais fixes 100 + 80 + 30 = **210,00 k€** ; coût **3 249,03 k€** ; taux effectif **3,76 %** ; économie **221,94 k€** | 0,5 |
| 3.2-03 | Réponse à Mme VARSIGNAC : l'écart de marge de 0,85 point vaut 734,31 k€, mais la commission de non-utilisation sur les sommes que le crédit renouvelable aurait tirées (302,36 k€) et les frais fixes (210,00 k€) en absorbent l'essentiel : l'écart de taux effectif n'est que de 0,26 point ; besoin moyen d'équilibre : 210,00 k€ / (0,85 % − 0,35 %) = 15 120 M€ × jours, soit **41,31 M€** en moyenne sur l'année | 0,5 |
| 3.2-04 | Note abaissée (marge de 0,55 %) : intérêts 31 100 × 3,20 % / 360 = 2 764,44 k€ ; coût **3 508,19 k€** (taux effectif 4,06 %), soit 37,22 k€ de **plus** que le crédit renouvelable : l'avantage disparaît | 0,5 |
| 3.2-05 | Lecture qualitative : les NEU CP conviennent à un émetteur noté, pour un besoin récurrent et important, à des durées choisies au jour près ; risques : marché qui se ferme ou investisseurs qui ne renouvellent pas les titres (d'où la ligne de secours), dépendance à la note, émissions d'au moins 5,00 M€ ; le crédit renouvelable apporte la certitude et la souplesse et entretient la relation avec le pool | 0,5 |
| 3.2-06 | Recommandation : lancer le programme de NEU CP pour le besoin de l'année, adossé au crédit renouvelable, qui reste la ligne de secours et finance le besoin si le marché se ferme ; la décision dépend du maintien de la note (lien avec la question 3.4) ; commencer par la partie stable du besoin si la direction veut limiter le risque de renouvellement | 0,5 |

**Capitaux-jours et crédit renouvelable (item 3.2-01).** Les intérêts courent sur le besoin de chaque période : Σ besoin × jours = 60,00 × 92 + 100,00 × 92 + 140,00 × 91 + 40,00 × 91 = 5 520 + 9 200 + 12 740 + 3 640 = **31 100 M€ × jours**, soit un besoin moyen de 31 100 / 366 = 84,97 M€.

| k€ | Crédit renouvelable (2,65 % + 1,10 % = 3,75 %) | Programme de NEU CP (2,65 % + 0,25 % = 2,90 %) |
|---|---:|---:|
| Intérêts : 31 100 × taux / 360 | 3 239,58 | 2 505,28 |
| Commission de non-utilisation du crédit renouvelable | 0,35 % × 23 800 / 360 = 231,39 (part non tirée) | 0,35 % × 54 900 / 360 = 533,75 (ligne de secours entièrement non tirée) |
| Frais fixes (arrangement 100,00 ; notation 80,00 ; agent 30,00) | — | 210,00 |
| **Coût total** | **3 470,97** | **3 249,03** |
| Encours financé : 31 100 / 360 | 86,39 M€ sur un an | 86,39 M€ sur un an |
| **Taux effectif** | **4,02 %** | **3,76 %** |

Part non tirée du crédit renouvelable : 150,00 × 366 − 31 100 = 54 900 − 31 100 = 23 800 M€ × jours. Taux effectif = coût / (31 100 / 360) ; par exemple 3 470,97 / 86 388,89 = 4,02 %. Par trimestre, les intérêts du crédit renouvelable valent 575,00 ; 958,33 ; 1 327,08 et 379,17 k€.

**L'économie et sa décomposition (items 3.2-02 et 3.2-03).** Le programme économise **221,94 k€** (0,26 point de taux effectif), loin des 0,85 point annoncés par Mme VARSIGNAC. Trois effets jouent :
- la marge plus faible (1,10 % contre 0,25 %) fait gagner 31 100 × 0,85 % / 360 = 734,31 k€ ;
- mais le crédit renouvelable, devenu ligne de secours, n'est plus tiré : la commission de non-utilisation porte sur toute la ligne, soit 31 100 × 0,35 % / 360 = 302,36 k€ de plus ;
- et le programme coûte 210,00 k€ de frais fixes.

734,31 − 302,36 − 210,00 = 221,94 k€. Chaque M€ × jour financé par le programme fait gagner 0,85 % − 0,35 % = 0,50 % / 360 ; les frais fixes sont couverts à partir de 210,00 / (0,50 % / 360 × 1 000) = **15 120 M€ × jours**, soit un besoin moyen de **41,31 M€** sur l'année. Avec un besoin moyen de 84,97 M€, CALVENDRE est au-dessus, mais l'économie est modeste au regard du risque.

**Note abaissée (item 3.2-04).** Si la note passait à BB+, la marge des émissions monterait à 0,55 % : intérêts 31 100 × 3,20 % / 360 = 2 764,44 k€ ; coût 2 764,44 + 533,75 + 210,00 = **3 508,19 k€** (taux effectif 4,06 %), soit 37,22 k€ de plus que le crédit renouvelable. Une dégradation d'un cran suffit à effacer l'avantage ; en pratique, les fonds monétaires pourraient même cesser d'acheter, et le groupe tirerait sa ligne de secours.

**Lecture et recommandation (items 3.2-05 et 3.2-06).** Les NEU CP sont un financement direct de court terme réservé aux émetteurs notés et d'une taille suffisante : CALVENDRE remplit ces conditions, avec un besoin important et récurrent qui passe de 40 à 140 M€ selon la saison et des émissions de un jour à un an qui suivent ce besoin. Mais ce financement dépend de l'ouverture du marché : si les investisseurs ne renouvellent pas les titres à l'échéance (crise de liquidité, dégradation de la note), il faut rembourser immédiatement ; c'est pourquoi l'agence et les investisseurs exigent une ligne de secours confirmée, dont le coût est inclus ici. Le crédit renouvelable est plus cher mais certain et souple, et il entretient la relation avec le pool, qui souhaite justement des revenus de services.

Recommandation à Mme VARSIGNAC : lancer le programme de NEU CP pour financer les besoins de l'année (221,94 k€ d'économie), en gardant le crédit renouvelable comme ligne de secours, prêt à être tiré si le marché se ferme. Le choix n'est rationnel que si la note est préservée : c'est une raison supplémentaire de ne pas alourdir la dette du groupe (question 3.4). Une variante prudente consiste à n'émettre que la partie stable du besoin (40 à 60 M€) et à tirer le crédit renouvelable pour la pointe d'hiver.

**Réponses tolérées** : capitaux-jours calculés période par période (même résultat) ; frais d'arrangement étalés sur plusieurs années si l'hypothèse est écrite (l'économie augmente) ; taux effectif rapporté au besoin moyen sur 366 jours (31 100 / 366 = 84,97 M€) : 4,08 % et 3,82 %, écart de 0,26 point inchangé, si la base est écrite ; besoin d'équilibre exprimé selon la base de l'annexe 3.7 (15 120 / 360 = 42,00 M€) au lieu de la moyenne sur 366 jours (41,31 M€) ; commission de la ligne de secours comptée comme un coût commun aux deux solutions, à condition de comparer les coûts différentiels (économie identique de 221,94 k€) ; recommandation du crédit renouvelable si elle est argumentée par le risque de marché et la faiblesse de l'économie.

**Erreurs fréquentes**
- Calculer les intérêts sur la pointe de 140 M€ toute l'année, ou sur la somme des besoins.
- Oublier que la ligne de secours reste entièrement non tirée et supporte la commission sur 150,00 M€, ou oublier les frais fixes.
- Comparer les seules marges (0,85 point) sans les commissions ni les frais (`JUR-T04`).
- Désigner les NEU CP par leur ancien nom (ex-billets de trésorerie) comme s'il était encore en usage.
- Recommandation non reliée à la note, à la saisonnalité et au risque de fermeture du marché (`JUR-T13`).

**Références** : F07 § 4.2 (financements à court terme ; NEU CP réservés aux grandes entreprises notées ; coût, souplesse, garanties) [S] ; F01 § 7 (base Exact/360) [S] ; programme 6.1.b, guide p. 77 (choix d'un financement cohérent avec l'horizon et les contraintes de trésorerie ; conditions des supports fournies) [V] ; F99 (NEU CP, ex-billets de trésorerie) [S].

---

### 3.3 L'émission de titres numériques (1,5 pt)

| Item | Attendu | Points |
|---|---|---:|
| 3.3-01 | Apport de la blockchain : registre partagé et synchronisé entre plusieurs établissements, difficile à falsifier, qui enregistre émissions, transferts et remboursements ; règlement-livraison en quelques minutes au lieu d'un jour ouvré ; paiements automatiques à l'échéance par un programme attaché aux titres ; moins d'intermédiaires et de rapprochements, traçabilité | 0,5 |
| 3.3-02 | Rôle de la plateforme, nouvel acteur du financement : elle tient le registre, organise l'émission, met CALVENDRE en relation avec de nouveaux investisseurs (trésoriers d'entreprises moyennes, family offices, caisses de retraite, souscription dès 100 000 €) et remplit une partie des fonctions de l'agent ; coût pour 30,00 M€ : 30,00 × 0,05 % = 15,00 k€ + 40,00 k€ = **55,00 k€** par an, soit **0,18 point** de l'encours : plus du tiers de l'avantage marginal des NEU CP sur le crédit renouvelable (0,50 point) et plus des deux tiers de l'écart moyen de taux effectif (0,26 point) ; l'économie de la question 3.2 est nettement réduite sur la partie émise, sans être annulée | 0,5 |
| 3.3-03 | Limites, risques et avis : pas de marché secondaire ni d'engagement de rachat (liquidité faible pour l'investisseur, qui demandera une prime) ; fonds monétaires, acheteurs actuels, non équipés : basculer tout le programme réduirait la demande ; plateforme jeune (douze émetteurs), risque opérationnel et cyber, dépendance au prestataire ; conditions du cadre des titres numériques non vérifiées (faits d'énoncé) ; avis : un essai limité (une émission de quelques millions) au plus, jamais tout le programme | 0,5 |

**Apport de la blockchain (item 3.3-01).** Une blockchain est un registre distribué : chaque opération est enregistrée dans un registre dont plusieurs participants tiennent une copie synchronisée, ce qui la rend difficile à falsifier et dispense en partie d'un teneur de registre central. Pour des titres de court terme, l'apport est surtout opérationnel : règlement-livraison en quelques minutes au lieu d'un jour ouvré, paiement automatique des intérêts et du capital à l'échéance par un programme attaché aux titres (contrat intelligent), suppression de rapprochements entre intermédiaires, traçabilité complète des détenteurs. Ici, la blockchain est **privée** : seuls TITRALYS et six établissements tiennent le registre ; la confiance repose donc encore sur ces acteurs.

**Rôle de la plateforme (item 3.3-02).** TITRALYS est un **nouvel acteur** du financement des entreprises, comme les plateformes de financement participatif ou les prestataires de services sur crypto-actifs : elle tient le registre, organise l'émission et le paiement, et surtout ouvre l'accès à des investisseurs que le circuit habituel des NEU CP atteint mal (entreprises moyennes, family offices, caisses de retraite, souscription minimale de 100 000 € au lieu de 5,00 M€). Elle se rémunère par une commission et un abonnement : sur 30,00 M€, 30,00 × 0,05 % = 15,00 k€ + 40,00 k€ = **55,00 k€** par an, soit 55,00 / 30 000 = **0,18 point**, à ajouter aux frais du programme. Ce coût (0,18 point) absorbe plus du tiers de l'avantage marginal des NEU CP sur le crédit renouvelable (0,85 % − 0,35 % = 0,50 point) et plus des deux tiers de l'écart moyen de taux effectif (0,26 point) : il réduit nettement l'économie de la question 3.2 sur la partie émise par la plateforme, sans l'annuler (sur 30,00 M€ toute l'année, 30 × 366 × 0,50 % / 360 = 152,50 k€ de gain contre 55,00 k€ de coût).

**Limites, risques et avis (item 3.3-03).** L'offre a plusieurs limites. Les titres n'ont pas de marché secondaire et personne ne s'engage à les racheter : un investisseur qui veut récupérer ses fonds avant l'échéance ne le peut pas, et il exigera une prime ; le taux « identique » annoncé n'est pas garanti. Les fonds monétaires, qui achètent aujourd'hui les NEU CP du groupe, ne sont pas équipés : basculer tout le programme, comme le suggère M. DASTARAC, priverait CALVENDRE de ses principaux acheteurs. La plateforme, créée en 2024, ne compte qu'une douzaine d'émetteurs : risque opérationnel et cyber, risque de défaillance du prestataire, dépendance technique. Les conditions de cette forme d'émission sont des faits d'énoncé ; la direction devrait faire valider par ses conseils que les titres restent des NEU CP pour l'agence et les investisseurs. Avis : la technologie est prometteuse pour le coût et la vitesse de règlement, mais un jour de règlement n'est pas un enjeu pour des titres de un jour à un an ; au plus, un essai limité (une émission de quelques millions d'euros auprès des nouveaux investisseurs), jamais le programme entier.

**Réponses tolérées** : rapprochement avec la tokenisation d'actifs et les marchés de jetons ; avis favorable à un essai plus large si le candidat montre qu'il diversifie les investisseurs et accepte le coût de 0,18 point ; mention de la consommation d'énergie des blockchains publiques, si le candidat note que la blockchain proposée est privée.

**Erreurs fréquentes**
- Présenter la blockchain comme un moyen de supprimer tout risque de défaut de l'émetteur : elle change l'enregistrement des titres, pas la qualité de la signature de CALVENDRE.
- Développer la technique informatique (consensus, clés) au lieu des conséquences financières (relève de l'UE 5).
- Avis sans lien avec le cas : investisseurs actuels, coût de 0,18 point, liquidité (`JUR-T13`, `JUR-M02`).

**Références** : F06 § 6 (blockchain : registre distribué, contrats intelligents, tokenisation, coûts de règlement-livraison ; fintechs et plateformes comme nouveaux acteurs ; approche par les principes, sans technique) [V programme l. 599-604 et guide p. 51 ; S] ; fiche commune Sapin II, LCB-FT et MiCA (définition du registre distribué) [V MiCA art. 3] ; synthèse du jury `JUR-M02` (nouveaux acteurs du financement) [V].

---

### 3.4 Prêt bancaire classique ou financement de projet (3,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.4-01 | Prêt classique : taux 2,80 % + 1,60 % = 4,40 % ; annuité 126,00 × 0,044 / (1 − 1,044⁻⁷) = **21,30 M€** ; flux 125,06 (126,00 − 0,95 de frais) puis − 21,30 pendant sept ans ; valeur actuelle nette − 0,4843 à 4,50 % et + 0,4294 à 4,70 % : taux actuariel avant impôt **4,61 %** ; après impôt ≈ 4,606 % × 0,75 = **3,45 %** | 0,5 |
| 3.4-02 | Financement de projet : taux 2,80 % + 2,40 % = 5,20 % ; annuité **12,30 M€** ; flux 123,48 (126,00 − 2,52) puis − 12,30 pendant quinze ans ; − 0,8451 à 5,40 % et + 0,7964 à 5,60 % : **5,50 %** avant impôt, **4,13 %** après impôt ; écart **0,90 point** avant impôt (0,67 après), auquel s'ajoutent le compte de réserve de **6,15 M€** immobilisé et la prime du cap (question 3.5) | 0,5 |
| 3.4-03 | Ratio de couverture du service de la dette du financement de projet : 17,10 / 12,30 = **1,39** dans le scénario central (au-dessus de 1,30 : distributions possibles) ; 14,60 / 12,30 = **1,19** dans le scénario défavorable (sous 1,30 : distributions bloquées dans la filiale ; au-dessus de 1,10 : pas de défaut) ; prêt classique : les flux du site ne couvrent que **0,80** fois l'annuité de 21,30 M€ (0,69 dans le scénario défavorable) : le groupe complète 4,20 M€ par an | 0,5 |
| 3.4-04 | Structure financière : prêt classique : DFN 456,00 + 126,00 + 54,00 = **636,00 M€**, **4,04** fois l'EBITDA (clause de 3,50 dépassée de 85,10 M€ ; au-delà du seuil de 3,75 de l'agence), 1,08 fois les capitaux propres ; financement de projet : DFN de la clause 456,00 + 54,00 + 6,15 = **516,15 M€**, **3,28** fois l'EBITDA (marge de 34,75 M€) ; DFN consolidée **642,15 M€**, **4,08** fois l'EBITDA et **1,09** fois les capitaux propres | 0,5 |
| 3.4-05 | Présentation du financement de projet : société dédiée (CALVENDRE Norr AB) qui ne porte que le site ; prêt fondé sur les flux futurs du projet, remboursé par eux seuls ; recours limité à la filiale et à ses actifs (actions, contrats des clients, comptes), CALVENDRE ne garantissant que l'achèvement ; protections des prêteurs : ratio de couverture, blocage des distributions, compte de réserve, couverture du taux ; durée calée sur la vie de l'actif et des contrats ; outil nouveau pour CALVENDRE, dont le caractère durable du site (électricité hydraulique et éolienne, refroidissement sans eau, chaleur cédée) est un argument auprès des prêteurs ; coûts : marge, frais, conseils, réserve, couverture ; contraintes : contrôle des prêteurs, rigidité, trésorerie bloquée | 0,5 |
| 3.4-06 | Réponse à Mme MARTIGNAVE : la dette reste dans les comptes consolidés (filiale détenue à 100 %, DFN consolidée 642,15 M€ contre 636,00 M€), mais elle est **sans recours** : en cas d'échec du site après la mise en service, la perte est limitée aux 60,15 M€ apportés (avant, la garantie d'achèvement laisse un recours sur CALVENDRE) ; la clause financière et la note l'excluent ; la durée de quinze ans correspond aux flux du site, alors que le prêt de sept ans crée un besoin de 4,20 M€ par an et un risque de refinancement | 0,5 |
| 3.4-07 | Recommandation : le financement de projet, malgré un surcoût d'environ 0,90 point (1,13 M€ par an avant impôt sur 126,00 M€) : le prêt classique est en pratique impossible sans renégocier la clause financière et ferait perdre la catégorie « investissement » (coût de la question 3.2) ; conditions : commercialiser les 40 % de puissance restants (la baisse des flux tolérée avant blocage n'est que de 6,46 %), acheter le cap, couvrir les couronnes | 0,5 |

**Coût actuariel des deux financements (items 3.4-01 et 3.4-02, M€).** Le coût actuariel est le taux qui égalise le montant reçu net des frais et la valeur actuelle des annuités.

| M€ | Financement A – prêt classique | Financement B – financement de projet |
|---|---:|---:|
| Taux anticipé (2,80 % + marge) | 4,40 % | 5,20 % |
| Durée | 7 ans | 15 ans |
| Annuité : 126,00 × t / [1 − (1 + t)⁻ⁿ] | **21,30** | **12,30** |
| dont intérêts / amortissement de l'année 1 | 5,54 / 15,76 | 6,55 / 5,75 |
| Frais (0,75 % ; 2,00 %) | 0,95 | 2,52 |
| Flux 0 (montant net des frais) | 125,06 | 123,48 |
| Valeur actuelle nette des flux au taux bas de l'annexe | − 0,4843 (4,50 %) | − 0,8451 (5,40 %) |
| Valeur actuelle nette des flux au taux haut de l'annexe | + 0,4294 (4,70 %) | + 0,7964 (5,60 %) |
| **Taux actuariel avant impôt** | **4,61 %** | **5,50 %** |
| **Coût après impôt (approché, × 0,75)** | 4,606 % × 0,75 = **3,45 %** | 5,503 % × 0,75 = **4,13 %** |

Interpolation pour le prêt classique : 4,50 % + 0,20 % × 0,4843 / (0,4843 + 0,4294) = **4,61 %** ; pour le financement de projet : 5,40 % + 0,20 % × 0,8451 / 1,6415 = **5,50 %**. Le candidat peut aussi passer par le coefficient d'annuité : il cherche le taux qui donne 125,06 / 21,30 = 5,87 (7 ans) et 123,48 / 12,30 = 10,04 (15 ans). Les frais pèsent davantage sur le prêt court : ils ajoutent 0,21 point au taux nominal du prêt classique (étalés sur sept ans) et 0,30 point au financement de projet (2,00 % de frais, étalés sur quinze ans). Le financement de projet coûte **0,90 point** de plus avant impôt (0,67 après), soit environ 1,13 M€ par an avant impôt sur 126,00 M€, sans compter le compte de réserve (12,30 / 2 = **6,15 M€** apportés par CALVENDRE et immobilisés, rémunérés au mieux au taux d'un placement) et la prime du cap (0,40 % par an sur 100 M€, question 3.5).

**Couverture du service de la dette (item 3.4-03).** Le ratio de couverture du service de la dette rapporte le flux disponible de l'année à l'annuité :

| Première année pleine | Scénario central | Scénario défavorable |
|---|---:|---:|
| Flux disponible pour le service de la dette (M€) | 17,10 | 14,60 |
| Financement de projet : ratio = flux / 12,30 | **1,39** | **1,19** |
| Lecture | au-dessus de 1,30 : la filiale peut verser des dividendes à CALVENDRE | entre 1,10 et 1,30 : pas de défaut, mais distributions bloquées dans la filiale |
| Prêt classique : flux / 21,30 | 0,80 | 0,69 |
| Manque à combler par le groupe (M€) | 4,20 | 6,70 |

Le blocage commence si le flux tombe sous 1,30 × 12,30 = 15,99 M€, soit une baisse de 6,46 % seulement par rapport au scénario central ; le défaut, sous 13,53 M€. Avec le prêt classique, le site ne rembourse pas seul une dette de sept ans : le groupe doit apporter 4,20 M€ par an dans le scénario central, et refinancer en 2034 un actif qui produira encore des flux pendant longtemps.

**Effets sur la structure financière (item 3.4-04, M€, pro forma 2026).**

| | Avant | A – prêt classique | B – financement de projet |
|---|---:|---:|---:|
| DFN retenue par la clause financière | 456,00 | 456,00 + 126,00 + 54,00 = **636,00** | 456,00 + 54,00 + 6,15 = **516,15** |
| DFN de la clause / EBITDA (157,40) | 2,90 | **4,04** | **3,28** |
| Marge sous la clause de 3,50 (3,50 × 157,40 − DFN) | 94,90 | − 85,10 (clause dépassée) | 34,75 |
| DFN consolidée | 456,00 | 636,00 | 516,15 + 126,00 = **642,15** |
| DFN consolidée / EBITDA | 2,90 | 4,04 | **4,08** |
| DFN consolidée / capitaux propres (590,00) | 0,77 | **1,08** | **1,09** |

Le prêt classique fait dépasser la clause financière de tous les crédits du groupe (4,04 > 3,50) et le seuil de 3,75 au-delà duquel l'agence abaisserait la note. Le financement de projet laisse le rapport de la clause à 3,28 et préserve la note, puisque l'agence retire aussi la dette sans recours. Mais il **n'allège pas** la dette consolidée : la filiale est détenue à 100 %, sa dette figure dans les comptes consolidés, et la DFN consolidée est même un peu plus élevée (642,15 M€), car la trésorerie nantie du compte de réserve n'est pas déduite. L'EBITDA de 2026 est inchangé : le ratio baissera quand le site produira (17,10 M€ de flux disponible dès la première année pleine).

**Le financement de projet, nouvel outil (item 3.4-05).** Le financement de projet finance un actif isolé dans une société dédiée, ici CALVENDRE Norr AB, qui ne porte que le site suédois. Les prêteurs prêtent sur les **flux futurs du projet** (contrats de dix ans à puissance réservée, recettes en euros) et non sur le bilan du groupe : leur recours est limité à la filiale et à ses actifs (actions de la filiale, contrats des clients, comptes bancaires) ; CALVENDRE ne garantit que l'achèvement de la construction, risque qu'elle maîtrise mieux qu'eux. Les prêteurs se protègent par des clauses propres à ce montage : ratio de couverture du service de la dette, blocage des distributions sous 1,30, défaut sous 1,10, compte de réserve de six mois d'annuité, couverture obligatoire du taux. La durée de quinze ans suit la vie économique de l'actif. En contrepartie, l'outil coûte plus cher (marge de 2,40 % contre 1,60 %, 2,00 % de frais, conseils techniques et juridiques des prêteurs, réserve, cap) et il est rigide : les prêteurs contrôlent les décisions importantes de la filiale et la trésorerie peut y rester bloquée. Pour CALVENDRE, l'outil est nouveau : le groupe s'est jusqu'ici financé sur son bilan. Le caractère durable du site (électricité hydraulique et éolienne, refroidissement par l'air sans eau, chaleur cédée au réseau local) est un argument supplémentaire auprès de prêteurs qui cherchent des actifs alignés sur leurs objectifs environnementaux.

**Réponse à Mme MARTIGNAVE et recommandation (items 3.4-06 et 3.4-07).** Mme MARTIGNAVE a raison sur un point : la dette reste dans les comptes consolidés. Mais elle paie, pour 0,90 point de plus, trois protections que le prêt classique n'offre pas :
1. **l'isolement du risque** : si le site échouait après sa mise en service, les prêteurs ne pourraient saisir que la filiale ; la perte du groupe serait limitée à ses 60,15 M€ d'apports (54,00 M€ et 6,15 M€ de réserve) ; pendant la construction, la garantie d'achèvement laisse en revanche un recours sur CALVENDRE ;
2. **la préservation des clauses et de la note** : le prêt classique porterait le rapport de la clause à 4,04, au-delà de 3,50, ce qui imposerait de renégocier tous les crédits du groupe (commissions, marges plus élevées) et ferait passer la note en catégorie spéculative, avec le surcoût des NEU CP de la question 3.2 ;
3. **la durée** : le prêt de sept ans demande 21,30 M€ par an quand le site en dégage 17,10 M€ ; le groupe devrait compléter et refinancer le solde en 2034, exactement ce que les banques ne veulent plus faire (question 3.1).

Recommandation au conseil d'administration : retenir le **financement de projet**. Le surcoût, d'environ 1,13 M€ par an avant impôt, est le prix de la capacité d'endettement préservée pour le reste du groupe. Conditions : commercialiser vite les 40 % de puissance encore libres (une baisse de 6,46 % du flux suffit à bloquer les distributions), acheter le cap exigé (question 3.5) et couvrir les paiements en couronnes (question 3.6).

**Réponses tolérées** : taux actuariels de 4,6 % et 5,5 % selon l'interpolation ; coût après impôt calculé exactement (3,45 % et 4,11 %) au lieu de l'approximation de l'annexe ; 3,46 % pour le prêt classique si le candidat multiplie le taux présenté (4,61 % × 0,75) ; remarque qu'avant la mise en service la garantie d'achèvement laisse un recours sur CALVENDRE, ce qui rend discutable l'exclusion de cette dette par la clause et par l'agence pendant la construction (2027-2029) ; écart de 0,89 point (0,68 après impôt) calculé sur les taux arrondis ; DFN consolidée de 636,00 M€ si le candidat déduit la trésorerie du compte de réserve en le disant ; ratio de couverture du prêt classique présenté pour le groupe (flux du site insuffisants) plutôt que comme un ratio ; recommandation du prêt classique si le candidat propose de renégocier la clause et chiffre la perte de la note.

**Erreurs fréquentes**
- Comparer les taux nominaux (4,40 % et 5,20 %) sans les frais (`JUR-T04`), ou oublier le compte de réserve et le cap dans le coût complet.
- Croire que le financement de projet fait sortir la dette des comptes consolidés d'une filiale détenue à 100 %.
- Calculer l'annuité comme un amortissement constant, ou se tromper de durée (`JUR-I01`).
- Confondre le blocage des distributions (ratio sous 1,30) et le défaut (ratio sous 1,10).
- Conclure sur le seul coût sans parler du recours, de la clause, de la note ni de la durée (`JUR-T13`).

**Références** : F01 § 2 et § 3 (actualisation, annuités constantes, taux actuariel, interpolation) [S] ; programme 7.2.a, guide p. 81-82 (comparaison de financements par le taux actuariel, coût net d'impôt, frais ; comparaison structurée et argumentée) [V] ; programme 7.2.b, guide p. 82 (effets sur le levier, la liquidité, l'autonomie financière et la capacité de remboursement) [V] ; programme 7.2.c, guide p. 82 (identifier un nouvel outil, ses conditions d'accès, avantages, limites et coûts ; caractéristiques fournies) [V] ; F09 § 2.2 (durées courtes et marges des banques après Bâle III) [S].

---

### 3.5 Le cap sur la dette du projet (2,5 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.5-01 | Mécanisme : option de gré à gré sur taux ; l'acheteur paie une prime et reçoit, chaque trimestre où l'Euribor 3 mois dépasse 3,00 %, la différence appliquée au nominal ; le taux de la dette couverte est plafonné, la baisse des taux reste acquise ; différence avec un swap ou un FRA (taux fixé, sans prime, mais baisse abandonnée) | 0,5 |
| 3.5-02 | Prime d'un trimestre : 100 000 000 × 0,40 % × 3/12 = **100 000 €** ; au taux du jour (2,65 % < 3,00 %), le cap est hors de la monnaie : valeur intrinsèque **nulle**, valeur temps **100 000 €** (toute la prime), qui rémunère la probabilité que l'Euribor dépasse 3,00 % pendant cinq ans | 0,5 |
| 3.5-03 | Par scénario : intérêts **1 150 000 €**, **1 425 000 €**, **1 575 000 €** ; versement du cap **0**, **75 000 €**, **225 000 €** ; prime 100 000 € ; coût net **1 250 000 €**, **1 450 000 €**, **1 450 000 €** | 0,5 |
| 3.5-04 | Taux effectifs **5,00 %**, **5,80 %**, **5,80 %**, contre 4,60 %, 5,70 % et 6,30 % sans couverture ; taux maximal 3,00 % + 2,40 % + 0,40 % = **5,80 %** ; le cap ne rapporte plus qu'il ne coûte qu'au-delà d'un Euribor de **3,40 %** (prix d'exercice + prime) | 0,5 |
| 3.5-05 | Réponse à Mme VARSIGNAC : la prime (400 000 € par an, 2 000 000 € sur cinq ans) est le prix d'une assurance qui borne le coût de la dette, exigée par les prêteurs ; elle protège le ratio de couverture du service de la dette, proche du seuil de 1,30 ; elle ne se juge pas au taux du jour mais sur cinq ans ; alternatives : swap (pas de prime, taux fixe, baisse abandonnée) ou tunnel (prime réduite) ; recommandation argumentée | 0,5 |

**Mécanisme (item 3.5-01).** Le cap est une option de taux négociée de gré à gré : CALVENDRE Norr AB paie une prime et reçoit de la Banque LINDSÈVE, à la fin de chaque trimestre, nominal × (Euribor 3 mois − 3,00 %) × 3/12 si l'Euribor dépasse 3,00 % ; sinon, rien. La filiale garde son emprunt à taux variable : quand les taux montent, le versement du cap compense la hausse au-delà de 3,00 % ; quand ils baissent, elle paie moins d'intérêts. Un swap ou un FRA fixeraient le taux sans prime, mais en renonçant à la baisse.

**Valeur intrinsèque et valeur temps (item 3.5-02).** Prime d'un trimestre = 100 000 000 × 0,40 % × 3/12 = **100 000 €**. Au taux du jour, l'Euribor (2,65 %) est inférieur au prix d'exercice (3,00 %) : exercé aujourd'hui, le cap ne rapporterait rien. Sa valeur intrinsèque est **nulle** et la prime n'est faite que de **valeur temps** (100 000 € par trimestre) : elle rémunère la possibilité que l'Euribor dépasse 3,00 % au cours des cinq ans, d'autant plus grande que la durée est longue et les taux volatils.

**Trois scénarios (items 3.5-03 et 3.5-04).** Pour un trimestre, sur le nominal couvert de 100 000 000 € :

| Euribor 3 mois du trimestre | Scénario 1 : 2,20 % | Scénario 2 : 3,30 % | Scénario 3 : 3,90 % |
|---|---:|---:|---:|
| Intérêts : 100 000 000 × (taux + 2,40 %) × 3/12 | 1 150 000,00 | 1 425 000,00 | 1 575 000,00 |
| Versement du cap : 100 000 000 × max (0 ; taux − 3,00 %) × 3/12 | 0 | 75 000,00 | 225 000,00 |
| Prime du trimestre | 100 000,00 | 100 000,00 | 100 000,00 |
| **Coût net** | **1 250 000,00** | **1 450 000,00** | **1 450 000,00** |
| **Taux effectif** : coût net / (100 000 000 × 3/12) | **5,00 %** | **5,80 %** | **5,80 %** |
| Taux sans couverture (taux + 2,40 %) | 4,60 % | 5,70 % | 6,30 % |
| Effet du cap | − 0,40 point (prime) | − 0,10 point | + 0,50 point |

Le taux effectif ne peut pas dépasser 3,00 % + 2,40 % + 0,40 % = **5,80 %**, quel que soit l'Euribor. Le cap coûte sa prime (0,40 point) quand les taux restent bas ; il ne rapporte plus qu'il ne coûte qu'au-delà d'un taux de référence de 3,00 % + 0,40 % = **3,40 %** : dans le scénario 2, il verse 75 000 € mais coûte encore 25 000 € net ; dans le scénario 3, il fait gagner 125 000 € sur le trimestre.

**Réponse à Mme VARSIGNAC (item 3.5-05).** La prime de 400 000 € par an (2 000 000 € sur cinq ans) n'est pas « jetée » : c'est le prix d'une assurance. Le financement de projet est remboursé par les seuls flux du site, avec un ratio de couverture de 1,39 dans le scénario central, déjà proche du seuil de 1,30 ; une hausse des taux augmenterait les intérêts et pourrait bloquer les distributions vers CALVENDRE, voire rapprocher la filiale du défaut. C'est pourquoi les prêteurs exigent la couverture d'au moins 75 % de la dette. Le cap a été choisi parce qu'il borne le taux à 5,80 % tout en laissant profiter d'une baisse ; on ne le juge pas à l'Euribor du jour (2,65 %) mais sur cinq ans. Si la direction trouve la prime trop chère, elle peut comparer un swap (taux fixe, sans prime, mais baisse abandonnée) ou un tunnel (prime réduite en renonçant à la baisse sous un plancher), sans les chiffrer ici. Recommandation : acheter le cap, qui respecte l'exigence des prêteurs avec le moins de rigidité.

**Réponses tolérées** : coûts et taux exprimés sur l'ensemble de la dette de 126,00 M€ si la partie non couverte est traitée sans cap et l'hypothèse écrite ; taux effectif calculé hors marge (2,60 %, 3,40 %, 3,40 %) si la marge est ajoutée ensuite ; recommandation d'un swap si le candidat montre qu'il supprime la prime mais fige le taux.

**Erreurs fréquentes**
- Faire payer la prime seulement quand le cap verse, ou l'oublier dans le coût net.
- Calculer le versement sur l'Euribor entier au lieu de l'écart au-dessus de 3,00 %.
- Prétendre valoriser la prime par un modèle (hors programme : la prime est donnée).
- Confondre valeur intrinsèque nulle et option sans valeur.

**Références** : F07 § 2.3 et § 2.4 (cap : versement N × (taux − prix d'exercice) × durée, prime donnée, taux maximal ; valeur intrinsèque et valeur temps ; grille de choix : coût, protection, souplesse, risque résiduel) [S ; V programme et guide p. 78 pour l'exigence] ; F01 § 7 (base de calcul des intérêts courts) [S].

---

### 3.6 Les paiements en couronnes suédoises (3 pts)

| Item | Attendu | Points |
|---|---|---:|
| 3.6-01 | Position par échéance : **− 414**, **− 621**, **− 621**, **− 414 M SEK** ; total **− 2 070 M SEK** ; position **courte** et **ouverte** (aucun encaissement en couronnes) ; risque : une **appréciation** de la couronne (baisse du cours au certain) renchérit les paiements en euros | 0,5 |
| 3.6-02 | Contre-valeur au comptant : − 36,00, − 54,00, − 54,00, − 36,00, soit **− 180,00 M€** ; appréciation de 5 % : 11,5000 / 1,05 = **10,9524** ; coût 189,00 M€ : effet **− 9,00 M€** ; après la mise en service, exposition durable : environ 230 M SEK de charges par an (20,00 M€ au comptant) contre des recettes en euros | 0,5 |
| 3.6-03 | Cours à terme : 11,5000 × (1 + 1,90 % × 183 / 360) / (1 + 2,70 % × 183 / 360) = **11,4539** ; points de terme **− 461** : la couronne, dont le taux est plus bas, cote en report (l'euro en déport) ; coût de l'achat à terme : 414 000 000 / 11,4539 = **36 144 894 €**, certain (144 894 € de plus qu'au comptant du jour) | 0,5 |
| 3.6-04 | Primes : option 1 : 414 000 000 × 1,80 % / 11,5 = **648 000 €** ; dans la monnaie (11,5000 < 11,6000) : valeur intrinsèque 36 000 000 − 35 689 655 = **310 345 €**, valeur temps **337 655 €** ; option 2 : **216 000 €**, hors de la monnaie : valeur intrinsèque **nulle**, valeur temps **216 000 €** | 0,5 |
| 3.6-05 | Coûts par scénario (10,8000 ; 11,5000 ; 12,2000) : sans couverture 38 333 333, 36 000 000, 33 934 426 € ; achat à terme 36 144 894 € ; option 1 : 36 337 655 (exercée), 36 337 655 (exercée), 34 582 426 € (abandonnée) ; option 2 : 37 180 286 (exercée), 36 216 000, 34 150 426 € (abandonnée) | 0,5 |
| 3.6-06 | Choix : prix ferme et date fixée : l'**achat à terme** donne le coût certain le plus bas en cas de hausse de la couronne ; l'option 1 plafonne le coût à 36 337 655 € et ne bat le terme que si le cours dépasse 11,6630 ; l'option 2, bon marché, protège mal (jusqu'à 37 180 286 €) ; réponse à M. DASTARAC : il a raison pour ce paiement ; les options servent aux échéances incertaines (retard de chantier) ; couvrir aussi les autres échéances et l'exposition d'exploitation | 0,5 |

**Position de change (items 3.6-01 et 3.6-02).** CALVENDRE n'a que des décaissements en couronnes :

| M SEK | 30/11/2027 | 31/05/2028 | 30/11/2028 | 31/05/2029 | Total |
|---|---:|---:|---:|---:|---:|
| Encaissements | 0 | 0 | 0 | 0 | 0 |
| Décaissements | 414 | 621 | 621 | 414 | 2 070 |
| **Position** | **− 414** | **− 621** | **− 621** | **− 414** | **− 2 070** |
| Contre-valeur au comptant (M€) : position / 11,5000 | − 36,00 | − 54,00 | − 54,00 | − 36,00 | **− 180,00** |

La position est **courte** (le groupe doit des couronnes qu'il n'a pas) et **ouverte** (rien ne la compense). Le risque est une **appréciation** de la couronne : au certain, le cours baisse et chaque couronne coûte plus d'euros. Si la couronne s'apprécie de 5 %, le cours devient 11,5000 / 1,05 = **10,9524** : 2 070 / 10,9524 = 189,00 M€, soit **9,00 M€** de coût supplémentaire sur le budget de 180,00 M€, plus de la moitié du flux disponible annuel du site (17,10 M€). Après la mise en service, l'exposition change de nature : le site paiera environ 230 M SEK de charges par an (électricité, personnel, maintenance), soit 20,00 M€ au cours du jour, alors que ses recettes seront en euros. La position courte devient récurrente : risque de change économique à couvrir par un programme d'achats à terme glissants ou par une facturation d'une partie des contrats en couronnes à des clients nordiques.

**Achat à terme (item 3.6-03).** Cours à terme du 30 novembre 2027 (183 jours) = 11,5000 × (1 + 1,90 % × 183 / 360) / (1 + 2,70 % × 183 / 360) = 11,5000 × 1,0096583 / 1,0137250 = 11,453867, arrondi à **11,4539** ; points de terme (11,4539 − 11,5000) × 10 000 = **− 461**. La couronne rapporte moins d'intérêts que l'euro : elle cote en **report** (on obtient moins de couronnes par euro à terme qu'au comptant) et l'euro en déport. L'achat à terme fixe le coût du paiement à 414 000 000 / 11,4539 = **36 144 894 €**, soit 144 894 € de plus qu'au comptant du jour (36 000 000 €) : ce supplément est le différentiel de taux, pas une perte de change.

**Options d'achat de couronnes (items 3.6-04 et 3.6-05).** L'importateur qui craint la hausse de la couronne achète un call SEK / put EUR ; au certain, il l'exerce si le cours de l'échéance est **inférieur** au prix d'exercice.

| Option | Prime en euros | Valeur intrinsèque au cours du jour | Valeur temps | Coût maximal (nominal / prix d'exercice + prime) |
|---|---:|---:|---:|---:|
| 1 – prix d'exercice 11,6000, 1,80 % | 414 000 000 × 1,80 % / 11,5 = **648 000** | 414 000 000 / 11,5 − 414 000 000 / 11,6 = **310 345** (dans la monnaie) | **337 655** | 36 337 655 |
| 2 – prix d'exercice 11,2000, 0,60 % | **216 000** | **0** (hors de la monnaie : 11,5000 > 11,2000) | **216 000** | 37 180 286 |

| Coût du paiement de 414 000 000 SEK (€) | A – 10,8000 | B – 11,5000 | C – 12,2000 |
|---|---:|---:|---:|
| Sans couverture : 414 000 000 / cours | 38 333 333 | 36 000 000 | 33 934 426 |
| Achat à terme à 11,4539 | 36 144 894 | 36 144 894 | 36 144 894 |
| Option 1 (11,6000) : exercice / montant / coût net | exercée : 35 689 655 + 648 000 = **36 337 655** | exercée : **36 337 655** | abandonnée : 33 934 426 + 648 000 = **34 582 426** |
| Option 2 (11,2000) : exercice / montant / coût net | exercée : 36 964 286 + 216 000 = **37 180 286** | abandonnée : 36 000 000 + 216 000 = **36 216 000** | abandonnée : 33 934 426 + 216 000 = **34 150 426** |

**Choix (item 3.6-06).** Le paiement du 30 novembre 2027 est certain : prix ferme, date fixée par le contrat. Une option protège contre la hausse de la couronne tout en laissant profiter de sa baisse, mais elle se paie : l'option 1 plafonne le coût à 36 337 655 €, 192 761 € au-dessus du terme, et ne devient moins chère que lui que si la couronne se déprécie au-delà de 11,6630 ; l'option 2, moins chère (216 000 €), ne protège qu'à partir de 11,2000 et laisse un coût possible de 37 180 286 € (au-delà de 11,5228, elle bat le terme). Pour un paiement certain, sans anticipation forte d'une baisse de la couronne, **l'achat à terme** est la couverture la plus simple et la moins chère dans le pire cas : M. DASTARAC a raison pour ce paiement. Les options gardent leur intérêt pour les échéances incertaines (un retard de chantier peut décaler les paiements de 2028 et 2029), ou si la direction parie sur une baisse de la couronne. Les trois autres échéances (1 656 M SEK) et l'exposition d'exploitation après 2029 restent à couvrir, par exemple par des achats à terme échelonnés.

**Réponses tolérées** : contre-valeurs en euros à l'unité ou en M€ ; effet de l'appréciation calculé avec un cours de 11,5000 × 0,95 = 10,9250 si l'hypothèse est écrite (coût de 189,47 M€, effet − 9,47 M€) ; cours à terme non arrondi (montant de 36 144 893 €) ; choix de l'option 1 si le candidat anticipe une baisse de la couronne et accepte de payer 192 761 € de plus au pire ; primes comparées en pourcentage plutôt qu'en euros.

**Erreurs fréquentes**
- Inverser le sens de lecture au certain : croire qu'une hausse du cours renchérit les paiements en couronnes.
- Qualifier la position de longue parce que le montant est important, ou oublier qu'elle est ouverte.
- Exercer l'option d'achat de couronnes quand le cours dépasse le prix d'exercice.
- Oublier la prime dans le coût de l'option, ou la retrancher au lieu de l'ajouter (importateur).
- Choisir sans relier la décision au caractère certain du paiement (`JUR-T13`).

**Références** : F07 § 3.1 (position courte ou longue, ouverte ou fermée, sens du risque au certain) et § 3.3 (cours à terme par la parité des taux, report et déport, options de change : exercice, prime, valeur intrinsèque et valeur temps ; grille de choix) [S ; V programme et guide p. 78-79 pour l'exigence] ; F99 (aucune valorisation des options : primes données) [V].
