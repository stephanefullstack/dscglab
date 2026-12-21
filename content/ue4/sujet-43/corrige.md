# ÉLÉMENTS INDICATIFS DE CORRIGÉ ET DE BARÈME

## UE 4 – Comptabilité et audit — Sujet d'entraînement complet n° 43

Le sujet et son corrigé ont été construits sur la base d'une réglementation au 31/12/2026.

Textes intégrés (fiches datées) : F01 à F05 et F09 à F14 (`ue4/fiches/`, à jour entre le 22/10 et le 21/12/2026). Données structurées et écritures : `corrige.yaml`, vérifié par `outils/ue4check` (périmètre, goodwill, fusion, impôts différés, partage, écritures, barème 45/25/30, liste noire, hors-programme).

Bien que le corrigé mentionne des textes juridiques et normatifs, il n'est pas attendu des candidats qu'ils en citent précisément les références. L'évaluation porte avant tout sur la pertinence et la cohérence des réponses.

| Dossier | Points | Questions | Exercice d'origine |
|---|---:|---|---|
| 1 – Comptes de groupe | 45 | 1.1 à 1.12 | `exercices/ex124_consolidation_ifrs_introduction_bourse_controle_fait_change_latent_cout_amorti_goodwill_complet` |
| 2 – Opérations de restructuration | 25 | 2.1 à 2.10 | `exercices/ex125_apport_partiel_controle_commun_valeur_comptable_filiale_75_derogatoire` |
| 3 – Audit (dont durabilité : 12 pts) | 30 | 3.1 à 3.15 | `exercices/ex126_audit_immobilisations_sa_euronext_growth_padel_refus_durabilite_vsme` |
| **Total** | **100** | | |

---

## DOSSIER 1 – COMPTES DE GROUPE (45 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 1.1 IFRS obligatoires pour 2026 malgré une admission en cours d'exercice ; comparatif ; comptes annuels ; MOSANDRE | `2.1.b` Contexte réglementaire et légal de la consolidation | 2 |
| 1.2 Écarts de conversion et provision pour perte de change confrontés aux définitions d'un actif et d'un passif | `2.1.a` Cadre conceptuel de l'IASB | 2 |
| 1.3 Contrôle de MOSANDRE avec 44 % des droits de vote, influence notable sur LUDÉRAC, périmètre | `2.1.c` Périmètre de consolidation | 2,5 |
| 1.4 Lecture de l'intégration globale de MOSANDRE ; ce qu'aurait montré la mise en équivalence | `2.1.d` Conséquences des méthodes sur l'information financière | 2 |
| 1.5 Travaux de la première intégration de MOSANDRE | `2.2.a` Processus d'élaboration d'une consolidation | 1,5 |
| 1.6 a Dérogatoires sur frais d'acquisition des titres : nature, traitement, écritures | `2.2.b` Élimination des écritures fiscales | 2 |
| 1.6 b Frais d'acquisition des titres MOSANDRE en charges, impôt différé, écritures | `2.2.c` Retraitements communs (frais d'acquisition) | 2,5 |
| 1.7 Pertes et gains de change latents | `2.2.d` Retraitements propres aux IFRS (change latent) | 3 |
| 1.8 a Emprunt : catégorie, valeur initiale, principe du taux effectif fourni | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 1,5 |
| 1.8 b Emprunt : comparaison, incidence, écritures | `2.2.d` Retraitements propres aux IFRS (instruments financiers) | 2 |
| 1.9 a Centre d'essais produit par SOLTRAVÈS Chantiers | `2.2.f` Comptes réciproques et résultats internes | 2,5 |
| 1.9 b Solde réciproque et dividendes | `2.2.f` Comptes réciproques et résultats internes | 1 |
| 1.10 a Actif net identifiable ; goodwill partiel et complet | `2.2.g` Écarts d'évaluation et goodwill | 2,5 |
| 1.10 b Écart d'évaluation de la ligne de recyclage : écritures | `2.2.g` Écarts d'évaluation et goodwill | 1,5 |
| 1.10 c Effets et justification de l'option pour le goodwill complet | `2.2.g` Écarts d'évaluation et goodwill | 1 |
| 1.11 a Partage des capitaux propres de MOSANDRE | `2.2.h` Partage des capitaux propres | 5 |
| 1.11 b Mise en équivalence de LUDÉRAC | `2.2.h` Partage des capitaux propres (mise en équivalence) | 2 |
| 1.11 c SOLTRAVÈS Chantiers ; capitaux propres consolidés | `2.2.h` Partage des capitaux propres | 3 |
| 1.12 a État de la situation financière consolidé | `2.3.a` Documents de synthèse consolidés | 4 |
| 1.12 b Note sur les jugements relatifs au contrôle de MOSANDRE | `2.3.a` Documents de synthèse consolidés (notes) | 1,5 |
| **Total** | | **45** |

Comptes de consolidation utilisés dans les écritures : `RSV` / `RST` = réserves / résultat de l'entité avant partage ; `RSV_G` / `RST_G` = réserves / résultat consolidés, part du groupe ; `RSV_M` / `RST_M` = participations ne donnant pas le contrôle (PNC) ; `CAP_ELIM` = capital de la filiale éliminé ; `EA` = goodwill ; `TME` = titres mis en équivalence ; `QP_MEE` = quote-part du résultat net des entités mises en équivalence ; `IDA` / `IDP` = impôt différé actif / passif ; `CH_ID` = charge ou produit d'impôt différé ; `RES_CR` = contrepartie au compte de résultat de l'écriture de bilan. Un suffixe désigne la société concernée (`RST.SOLTRAVES`, `261.SOLTRAVES` : titres détenus par la SA SOLTRAVÈS ; `CHANTIERS` : SOLTRAVÈS Chantiers ; `MOSANDRE` : MOSANDRE).

---

### 1.1 Introduction en Bourse en juin : quel référentiel pour 2026 ? (2 pts)

**La règle s'apprécie à la clôture (0,75 pt).** Pour chaque exercice commençant depuis le 01/01/2005, les sociétés régies par le droit d'un État membre établissent leurs comptes consolidés selon les normes comptables internationales **adoptées** si, **à la date de clôture de leur bilan**, leurs titres sont admis à la négociation sur le marché réglementé d'un État membre [V règlement (CE) n° 1606/2002, art. 4 ; F03 § 1.2, § 24.1]. Le texte ne regarde ni la date d'ouverture de l'exercice ni la durée de la cotation (0,25 pt). Au 31/12/2026, les actions de la SA SOLTRAVÈS sont admises sur Euronext Paris, marché réglementé : ses comptes consolidés de 2026 relèvent **obligatoirement** des IFRS adoptées par l'Union, dès cet exercice ; l'option pour le règlement ANC n'existe plus (0,25 pt). Le Code de commerce en tire les conséquences en dispensant les sociétés qui appliquent ces normes de ses règles comptables propres aux comptes consolidés [V L. 233-24]. L'argument de M. ARVÉLOT (admission en juin, exercice ouvert en janvier) est donc inopérant [application, S ; F03 § 24.1] (0,25 pt).

**Les chiffres de 2025 (0,5 pt).** Les états financiers présentent des **informations comparatives** de la période précédente pour tous les montants de la période [V IAS 1 § 38 ; F14 § 2.1]. Les colonnes de 2025 qui accompagnent les comptes de 2026 doivent donc être établies selon les mêmes normes que ceux-ci, faute de quoi la comparaison n'aurait pas de sens : c'est le comparatif retraité qu'a préparé la direction financière. Les comptes consolidés de 2025, publiés selon le règlement ANC, ne sont pas modifiés pour autant : ils restent ceux qui ont été arrêtés et publiés [application, S ; F03 § 24.1].

**Comptes annuels de la SA SOLTRAVÈS (0,5 pt).** L'obligation du règlement ne vise que les **comptes consolidés** ; il laissait aux États membres la faculté d'autoriser ou d'imposer les normes internationales pour les comptes annuels [V art. 5], faculté que le droit français lu n'a pas utilisée : le plan comptable général s'applique à toute personne tenue d'établir des comptes annuels et L. 233-24 ne vise que les comptes consolidés [V PCG art. 111-1 ; F03 § 27.1]. Les comptes annuels restent donc établis selon le PCG ; les retraitements de consolidation (questions 1.6 à 1.10) font chaque année passer des uns aux autres.

**MOSANDRE (0,25 pt).** Euronext Growth est un système multilatéral de négociation, non un marché réglementé (annexe 1.1) : l'art. 4 du règlement ne s'applique pas à MOSANDRE, qui n'a d'ailleurs aucune filiale et n'établit pas de comptes consolidés. Ses comptes annuels restent établis selon le PCG ; c'est le groupe qui les retraite aux IFRS pour les intégrer (question 1.5) [application, S ; F03 § 24.1].

**Réponses tolérées** : mention du « règlement IAS » ou du « règlement européen de 2002 » sans numéro ; comparatif justifié par la seule comparabilité, sans référence à la norme de présentation.

**Erreurs fréquentes** : IFRS repoussées à 2027 parce que l'exercice était ouvert avant l'admission ; comptes de 2025 publiés présentés comme à republier ; comptes annuels de la SA SOLTRAVÈS déclarés établis selon les IFRS « puisqu'elle est cotée » ; MOSANDRE soumise aux IFRS parce que ses actions sont négociées sur Euronext Growth (`JUR-F07`).

**Références normatives (1.1)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règlement (CE) n° 1606/2002, art. 4 et 5 ; C. com. L. 233-24 ; PCG art. 111-1 | IFRS adoptées pour les comptes consolidés des sociétés dont les titres sont admis sur un marché réglementé à la clôture ; comptes annuels selon le PCG | [V] (admission en cours d'exercice, MOSANDRE : S) | F03 § 1.2, § 24.1, § 27.1 |
| IAS 1 § 38 | Informations comparatives de la période précédente | [V] (application au premier exercice en IFRS : S) | F14 § 2.1 |

---

### 1.2 Les trois postes de change au regard du cadre conceptuel (2 pts)

**Définitions (0,75 pt).**
- **Actif** : ressource économique **actuelle**, **contrôlée** par l'entité **du fait d'événements passés** ; une ressource économique est un **droit** qui a le potentiel de produire des avantages économiques [V cadre de 2018, résumé officiel, p. 8 ; F03 § 29.1] (0,25 pt).
- **Passif** : « une obligation actuelle qu'a l'entité de transférer une ressource économique du fait d'événements passés » [V cadre conceptuel, cité par IFRS 3 § 21B ; F03 § 27.3] (0,25 pt).
- Le cadre n'est pas une norme adoptée ; il guide l'IASB et sert de référence en l'absence de norme ; la norme sur les effets des variations des cours des monnaies étrangères en applique ici la logique [F03 § 24.2] (0,25 pt).

**Application aux trois postes (1 pt).**
- **Écart de conversion actif de 50 000 € (compte 4762)** : il ne représente aucun droit. La dette envers le fournisseur américain est déjà inscrite pour 1 650 000 €, sa contre-valeur au cours de clôture ; le compte 4762 n'est que la contrepartie de cette augmentation, c'est-à-dire une **perte** dont le PCG diffère la constatation. Ce n'est pas un actif (0,25 pt).
- **Provision pour perte de change de 50 000 € (compte 1515)** : la seule obligation actuelle est de payer 1 848 000 USD au fournisseur ; elle figure déjà au passif pour sa valeur au cours de clôture. La provision la compterait une seconde fois : elle ne répond pas à la définition d'un passif (0,25 pt).
- **Écart de conversion passif de 60 000 € (compte 4771)** : aucune obligation de transférer quoi que ce soit à qui que ce soit ; c'est un **gain** que le PCG inscrit au passif par exception aux règles de comptabilisation des passifs [V PCG art. 322-6, p. 35] et qu'il ne reconnaît qu'au règlement, par prudence. Ce n'est pas un passif (0,25 pt).
- **Conséquence** : dans les comptes consolidés, la créance (1 760 000 €) et la dette (1 650 000 €) sont des **éléments monétaires** évalués au **cours de clôture**, et les écarts de change sont comptabilisés **en résultat** de la période [V IAS 21 § 23 a), § 28 ; F04 R12, § 11] : gain de 60 000 €, perte de 50 000 €, sans provision (question 1.7) (0,25 pt).

**Conclusion (0,25 pt).** Aucun des trois postes ne subsiste dans l'état de la situation financière consolidé. L'asymétrie du PCG (pertes provisionnées, gains différés) disparaît au profit d'une représentation fidèle et neutre de la position de change à la clôture.

**Réponses tolérées** : définition de l'actif du cadre antérieur (ressource dont des avantages économiques futurs sont attendus), si la conclusion est juste ; argument tiré du principe de neutralité pour le gain latent.

**Erreurs fréquentes** : provision maintenue « par prudence » ; écart de conversion actif conservé comme une charge constatée d'avance ; gain latent laissé en capitaux propres ou en produits différés (`JUR-F01`, `JUR-G08`).

**Références normatives (1.2)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Cadre conceptuel de 2018 (résumé officiel, p. 8) ; IFRS 3 § 21B | Définitions d'un actif et d'un passif | [V] (résumé officiel ; application : S) | F03 § 24.2, § 27.3, § 29.1 |
| PCG art. 322-6 et 420-5 ; IAS 21 § 23 a) et 28 | Écarts de conversion et provision du PCG ; éléments monétaires au cours de clôture, écarts en résultat | [V] | F04 R12, § 11 |

---

### 1.3 Contrôle de MOSANDRE avec 44 % des droits de vote ; LUDÉRAC (2,5 pts)

**Les critères (0,5 pt).** Un investisseur contrôle une entité s'il a le **pouvoir** sur elle, s'il est **exposé ou a droit à des rendements variables** en raison de ses liens avec elle et s'il a la **capacité d'utiliser son pouvoir** pour influer sur ces rendements [V IFRS 10 § 7]. Sans la majorité des droits de vote, il a le pouvoir lorsque ses droits lui donnent la **capacité pratique de diriger unilatéralement les activités pertinentes** ; il tient compte du nombre de ses droits par rapport à ceux des autres détenteurs et de leur **dispersion**, des droits de vote potentiels, des autres accords et de la **structure des votes aux assemblées précédentes** [V B38, B41, B42 ; F03 § 25.1].

**MOSANDRE (1 pt).**
- **Dispersion** : les 56 % restants sont répartis entre environ 2 300 actionnaires, dont aucun ne dépasse 3 % ; pour réunir plus de 44 % des voix, il faudrait qu'au moins **15** d'entre eux, détenant chacun 3 %, agissent de concert, alors qu'aucun accord ne les lie. Aucun droit de vote potentiel ni droit de veto (0,25 pt).
- **Votes aux assemblées** : avec une participation de 56 % à 61 % des droits de vote, le bloc de 44 % a représenté entre **72,1 %** (44 / 61) et **78,6 %** (44 / 56) des voix exprimées, et toutes les résolutions qu'il soutenait ont été adoptées. La SA SOLTRAVÈS fait donc seule nommer les administrateurs [V B42 d), B45] (0,25 pt).
- **Faits confirmatifs** : quatre administrateurs sur sept nommés sur sa proposition, dont deux de ses salariés, l'un d'eux directeur général ; le conseil approuve le budget et les investissements, fixe les prix de reprise des gazons usagés et autorise les emprunts, qui sont les activités pertinentes [V B18 ; F03 § 25.1] (0,25 pt).
- **Rendements et lien** : la SA SOLTRAVÈS reçoit 44 % des dividendes (352 000 € en 2026) et tire de MOSANDRE des synergies (recyclage des gazons remplacés) ; elle oriente par son pouvoir les décisions qui les déterminent. Elle **contrôle** MOSANDRE, qui est **intégrée globalement**, avec **56 % de participations ne donnant pas le contrôle**, à compter du 01/01/2026 (hypothèse du sujet) (0,25 pt).

**LUDÉRAC (0,5 pt).** Avec 30 % des droits de vote, l'influence notable est présumée [V IAS 28 § 5] ; elle est attestée par la représentation au comité stratégique (deux membres sur six) et la participation aux décisions sur le budget, les investissements et les financements [V § 6 a) et b) ; F03 § 2, § 31.2]. Ni contrôle (deux voix sur six, les autres associés détenant 70 %), ni contrôle conjoint (aucune décision n'exige l'unanimité, aucun accord contractuel) : **influence notable**, **mise en équivalence** [V IAS 28 § 16 ; F03 § 3].

**Périmètre au 31/12/2026 (0,5 pt : 0,25 pt pour MOSANDRE, 0,25 pt pour les deux autres lignes).**

| Société | % de contrôle | Nature du lien | Méthode | % d'intérêt du groupe | % des PNC |
|---|---:|---|---|---:|---:|
| SOLTRAVÈS Chantiers | 100 % | Contrôle exclusif | Intégration globale | 100 % | 0 % |
| MOSANDRE | 44 % | Contrôle (pouvoir sans la majorité des droits de vote) | Intégration globale | 44 % | 56 % |
| LUDÉRAC | 30 % | Influence notable | Mise en équivalence | 30 % | – |

**Réponses tolérées** : conclusion fondée sur la présomption du règlement ANC (désignation de la majorité des membres des organes, plus de 40 % des droits sans associé détenant davantage), si les critères des IFRS sont ensuite appliqués ; prise de contrôle datée du 20/01/2026 si le candidat l'explique et retient ensuite l'hypothèse du sujet.

**Erreurs fréquentes** : MOSANDRE mise en équivalence « parce que 44 % est inférieur à 50 % » ; contrôle déduit de la seule nomination des administrateurs, sans examen de la dispersion ni des votes ; LUDÉRAC traitée comme une coentreprise ; pourcentage des PNC appliqué à LUDÉRAC (`JUR-F07`).

**Références normatives (1.3)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 7, B18, B38, B41, B42, B45 | Contrôle ; pouvoir sans la majorité des droits de vote | [V] (application : S) | F03 § 2, § 25.1 |
| IAS 28 § 5, 6, 16 | Influence notable, mise en équivalence | [V] | F03 § 2, § 3, § 31.2 |

---

### 1.4 Ce que montre l'intégration globale de MOSANDRE ; et avec une influence notable (2 pts)

**Intégration globale (1 pt).**
- Les comptes consolidés combinent **100 %** des actifs, des passifs, des produits et des charges de MOSANDRE avec ceux des autres sociétés, après élimination des opérations internes ; les titres détenus par la SA SOLTRAVÈS sont éliminés contre sa part des capitaux propres [V IFRS 10 B86 ; F03 § 21.2]. Le chiffre d'affaires consolidé de 118,4 M€ comprend donc les 21,3 M€ de MOSANDRE, l'endettement consolidé ses 5,9 M€ de dettes financières, et l'état de la situation financière fait apparaître la ligne de recyclage réévaluée et le goodwill nés de l'acquisition (0,5 pt).
- La part des autres actionnaires (56 %) est présentée en **participations ne donnant pas le contrôle**, **dans les capitaux propres**, séparément des capitaux propres attribuables aux propriétaires de la SA SOLTRAVÈS [V IFRS 10 § 22] ; le résultat net est réparti entre les propriétaires de la mère et les PNC (1 050 000 € pour celles de MOSANDRE en 2026, question 1.11 a). Le groupe présente ainsi un ensemble économique dont il dirige l'activité, mais dont il ne possède que 44 % (0,5 pt).

**Avec une seule influence notable (1 pt).**
- MOSANDRE serait **mise en équivalence** [V IAS 28 § 16] : une **seule ligne** à l'actif (participations mises en équivalence, goodwill compris dans leur valeur) et une **seule ligne** de quote-part de résultat ; le dividende reçu réduirait la valeur des titres [V IAS 28 § 10 ; F05 § 4] (0,5 pt).
- Lecture (0,5 pt) : le chiffre d'affaires consolidé n'inclurait pas les 21,3 M€ de MOSANDRE (environ 97,1 M€), l'endettement ne comprendrait pas ses 5,9 M€ de dettes financières, le total de l'état de la situation financière serait plus faible et il n'y aurait pas de PNC ; le résultat attribuable aux propriétaires de la SA SOLTRAVÈS resterait en principe le même (44 % du résultat retraité de MOSANDRE dans les deux cas). Le jugement porté sur le contrôle (question 1.3) commande donc la taille apparente du groupe et ses ratios d'endettement, sans changer le résultat qui revient à ses actionnaires.

**Réponses tolérées** : présentation des effets sous forme de tableau ; mention d'un goodwill partiel inclus dans la valeur d'équivalence.

**Erreurs fréquentes** : PNC présentées hors des capitaux propres ; résultat attribuable aux propriétaires annoncé plus élevé en intégration globale ; intégration proportionnelle (référentiel français) ; calcul détaillé non demandé (`JUR-F01`).

**Références normatives (1.4)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86 ; IAS 28 § 10, 16 | Intégration globale et PNC ; mise en équivalence | [V] (effets sur la lecture : S) | F03 § 3, § 21.2 ; F05 § 4 |

---

### 1.5 Intégrer MOSANDRE pour la première fois (1,5 pt)

0,25 pt par étape bien placée et justifiée, six étapes attendues.

1. **Date d'entrée** : MOSANDRE est consolidée à compter du 01/01/2026, date d'obtention du contrôle ; ses produits et ses charges entrent dans les comptes consolidés à partir de cette date, d'après les montants des actifs et passifs comptabilisés à la date d'acquisition [V IFRS 10 B88 ; F05 § 13].
2. **Liasse de consolidation** : MOSANDRE établit, à partir de ses comptes annuels selon le PCG, la liasse prévue par le manuel du groupe (annexe 1.3, point 2), avec son bilan d'acquisition au 01/01/2026 et ses comptes au 31/12/2026. Société cotée intégrée dans un groupe coté, elle doit la remettre selon un calendrier resserré, compatible avec la date d'arrêté des comptes consolidés.
3. **Homogénéisation** : retraitements nécessaires pour appliquer les méthodes du groupe [V IFRS 10 § 19 ; F04 § 1] et élimination des écritures passées pour la seule application de la législation fiscale (annexe 1.3, point 3) ; ici, les méthodes de MOSANDRE sont déjà conformes à celles du groupe, sauf pour la ligne de recyclage.
4. **Évaluation à la date d'acquisition** des actifs identifiables et des passifs repris à leur juste valeur (ligne de recyclage), avec l'impôt différé correspondant, puis amortissement de l'écart d'évaluation (question 1.10) [V IFRS 3 § 18, § 24 ; F05 § 2, § 11].
5. **Cumul et éliminations** : intégration ligne à ligne, élimination du dividende versé à la SA SOLTRAVÈS (question 1.9 b).
6. **Élimination des titres, goodwill complet et partage** 44 / 56 (questions 1.10 et 1.11), puis états de synthèse et notes (dont les jugements sur le contrôle, question 1.12 b, et les informations sur le regroupement).

**Réponses tolérées** : cumul placé avant les retraitements, si ceux-ci sont faits société par société ; écart d'évaluation rattaché à l'étape d'élimination des titres.

**Erreurs fréquentes** : comptes annuels de MOSANDRE intégrés sans retraitement ; résultat de toute l'année 2025 intégré ; partage avant les retraitements (`JUR-G01`).

**Références normatives (1.5)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 19, B86, B88 ; IFRS 3 § 18, 24 | Méthodes uniformes ; procédures de consolidation ; date d'entrée ; évaluation à la juste valeur | [V] (ordre des étapes : S) | F03 § 21.2 ; F04 § 1 ; F05 § 2, § 11, § 13 |

---

### 1.6 a Dérogatoires sur frais d'acquisition des titres MOSANDRE (2 pts)

**Nature et traitement (0,5 pt).** Les frais d'acquisition de titres de participation ne sont pas déductibles l'année où ils sont engagés ; ils sont incorporés au prix de revient des titres, et leur fraction peut être amortie sur cinq ans [V CGI art. 209, VII ; F04 § 15]. Les titres n'étant pas amortis, cet amortissement n'a pas d'objet comptable : il est enregistré en **amortissements dérogatoires**, provision réglementée passée pour la seule application de la législation fiscale. Aucune norme IFRS ne prévoit de provision réglementée, qui ne traduit ni une obligation actuelle ni la consommation d'un actif : elle est **éliminée** (annexe 1.3, point 3) [V F04 R1].

**Calcul et incidence (0,5 pt).** 255 000 / 5 = **51 000 €**, dotés en 2026 ; l'acquisition datant du 01/01/2026, il n'y a pas de stock d'ouverture.

| | Résultat 2026 | Bilan au 31/12/2026 |
|---|---:|---:|
| Annulation de la dotation | + 51 000 | – 51 000 (compte 145) |
| Impôt différé passif (25 %) | – 12 750 | IDP 12 750 |
| **Net** | **+ 38 250** | |

La dotation a été déduite fiscalement : son élimination fait naître un impôt différé passif, présenté net avec l'impôt différé actif sur les frais (question 1.6 b). L'effet revient en totalité au groupe.

**C1 – Bilan, 31/12/2026 – Élimination des amortissements dérogatoires** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires (255 000 / 5) | 51 000 | |
| IDP | Impôt différé passif (51 000 × 25 %) | | 12 750 |
| RST.SOLTRAVES | Résultat SA SOLTRAVÈS (51 000 × 75 %) | | 38 250 |

**C1R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CH_ID | Charge d'impôt différé (51 000 × 25 %) | 12 750 | |
| RES_CR | Résultat | 38 250 | |
| 68725 | Dotations aux provisions réglementées – amortissements dérogatoires | | 51 000 |

**Erreurs fréquentes** : dérogatoires maintenus en capitaux propres consolidés ; impôt différé actif sur leur élimination ; écriture limitée au bilan (`JUR-F05`, `JUR-G06`).

### 1.6 b Frais d'acquisition des titres MOSANDRE (2,5 pts)

**Traitement (0,75 pt).** Les coûts connexes à l'acquisition (honoraires de conseil, commissions, droits d'enregistrement) sont comptabilisés **en charges** de la période au cours de laquelle ils sont engagés ; ils ne font pas partie de la contrepartie transférée [V IFRS 3 § 53 ; F04 R4 ; F05 § 2] (annexe 1.3, point 6). Le coût retenu pour le goodwill est donc **16 720 000 €** (1 760 000 × 9,50), et non le montant de 16 975 000 € inscrit au compte 261 ; les 255 000 € sont une charge de 2026. Le PCG permet au contraire de les incorporer au coût des titres, ce qu'a fait la SA SOLTRAVÈS.

**Impôt différé (0,75 pt).** Dans les comptes consolidés, les frais sont des charges : leur valeur comptable est nulle. Leur base fiscale est la fraction qui reste à déduire, 255 000 – 51 000 = **204 000 €** : différence temporelle déductible, **impôt différé actif de 51 000 €** (204 000 × 25 %, hypothèse du groupe, annexe 1.3, point 7). Dans les écritures, il se décompose en un impôt différé actif de 63 750 € sur la totalité des frais (écriture C2) et l'impôt différé passif de 12 750 € sur les dérogatoires éliminés (écriture C1), présentés pour leur solde net (manuel, point 1).

| | Résultat 2026 |
|---|---:|
| Frais en charges | – 255 000 |
| Impôt différé actif sur la totalité des frais | + 63 750 |
| Effet net du retraitement des frais | **– 191 250** |
| Effet net avec l'élimination des dérogatoires (+ 38 250) | **– 153 000** |

Contrôle : sur cinq ans, l'économie d'impôt totale est de 63 750 € (255 000 × 25 %) ; 12 750 € ont été obtenus en 2026 par l'impôt exigible (dotation de 51 000 € déduite), 51 000 € restent à obtenir.

**C2 – Bilan, 31/12/2026 – Frais d'acquisition des titres MOSANDRE en charges** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| IDA | Impôt différé actif (255 000 × 25 %) | 63 750 | |
| RST.SOLTRAVES | Résultat SA SOLTRAVÈS (255 000 × 75 %) | 191 250 | |
| 261.SOLTRAVES | Titres de participation MOSANDRE (frais incorporés) | | 255 000 |

**C2R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 6226 | Honoraires (conseil et commissions) | 220 000 | |
| 6354 | Droits d'enregistrement et de timbre | 35 000 | |
| CH_ID | Produit d'impôt différé (255 000 × 25 %) | | 63 750 |
| RES_CR | Résultat | | 191 250 |

**Réponses tolérées** : impôt différé actif net de 51 000 € comptabilisé directement dans C2 (et IDP de C1 omis en conséquence), si le raisonnement est exposé ; charges regroupées sur un seul compte de services extérieurs.

**Erreurs fréquentes** : frais maintenus dans le coût des titres, ce qui gonfle le goodwill (règle du règlement ANC appliquée en IFRS) ; impôt différé actif de 51 000 € dans C2 cumulé avec l'impôt différé passif de 12 750 € de C1 (impôt différé net de 38 250 € : la déduction de 2026 est comptée deux fois) ; impôt différé actif de 63 750 € retenu sans l'impôt différé passif sur les dérogatoires éliminés ; frais nets d'impôt ajoutés au coût d'acquisition (`JUR-G02`, `JUR-G06`).

**Références normatives (1.6)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| CGI art. 209, VII | Frais d'acquisition de titres incorporés au prix de revient, amortissables sur cinq ans | [V] (traduction comptable : S) | F04 § 15 |
| IFRS 3 § 53 ; élimination des provisions réglementées | Frais connexes en charges ; dérogatoires éliminés | [V] | F04 R1, R4 ; F05 § 2 |

---

### 1.7 Pertes et gains de change latents (3 pts)

**Calculs (1 pt).**

| Élément | Cours de l'opération | Montant initial | Cours de clôture | Montant au 31/12/2026 | Écart |
|---|---|---:|---|---:|---:|
| Créance de 1 496 000 GBP | 0,8800 | 1 700 000 | 0,8500 | 1 760 000 | gain 60 000 |
| Dette de 1 848 000 USD | 1,1550 | 1 600 000 | 1,1200 | 1 650 000 | perte 50 000 |

- **Comptes individuels (PCG)** : la créance et la dette sont déjà inscrites au cours de clôture ; le gain est différé au compte 4771, la perte inscrite au compte 4762 et couverte par une provision de 50 000 € (charge) [V PCG art. 420-5 ; F04 R12] (0,25 pt).
- **Comptes consolidés (IFRS)** : éléments monétaires au cours de clôture, écarts en résultat [V IAS 21 § 23 a), § 28 ; F04 § 11] : produit de 60 000 €, charge de 50 000 €, annulation de la provision (0,5 pt).
- **Effet sur le résultat avant impôt : + 60 000 €** (+ 60 000 – 50 000 + 50 000) (0,25 pt).

**Impôt différé (0,5 pt).** Les écarts de conversion des créances et dettes en devises sont pris en compte dans le résultat imposable de l'exercice [V CGI art. 38, 4 ; F04 § 17] : le gain latent a été imposé et la perte latente déduite par l'impôt exigible de 2026. La base fiscale de la créance (1 760 000 €) et celle de la dette (1 650 000 €) égalent leur valeur IFRS : **aucune différence temporelle**. La provision n'étant pas déductible (hypothèse du sujet), son annulation n'a pas d'effet fiscal. **Aucun impôt différé.**

**C3 – Bilan, 31/12/2026 – Écarts de change latents en résultat, provision annulée** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4771 | Différences de conversion – Passif : augmentation des créances (créance en livres) | 60 000 | |
| 1515 | Provisions pour pertes de change | 50 000 | |
| 4762 | Différence de conversion – Actif : augmentation des dettes (dette en dollars) | | 50 000 |
| RST.SOLTRAVES | Résultat SA SOLTRAVÈS (60 000 – 50 000 + 50 000) | | 60 000 |

**C3R – Compte de résultat** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 656 | Pertes de change sur créances et dettes commerciales (dette en dollars) | 50 000 | |
| RES_CR | Résultat | 60 000 | |
| 756 | Gains de change sur créances et dettes commerciales (créance en livres) | | 60 000 |
| 6865 | Dotations aux provisions financières (provision pour perte de change) | | 50 000 |

La créance et la dette étant commerciales, les écarts sont portés aux comptes 656 et 756 de la liste des comptes du PCG 2026.

**Réponses tolérées** : écarts portés aux comptes 666 et 766 ; effet net présenté sur une seule ligne de résultat de change, si les deux écarts sont expliqués ; impôt différé calculé puis annulé par le raisonnement sur la base fiscale.

**Erreurs fréquentes** : provision maintenue ; seul le gain retraité ; impôt différé passif de 15 000 € sur le gain ; créance et dette « reconverties » alors qu'elles sont déjà au cours de clôture dans les comptes individuels (`JUR-F05`, `JUR-F07`).

**Références normatives (1.7)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 420-5 ; IAS 21 § 23 a), 28 | Écarts de conversion et provision ; écarts en résultat en IFRS | [V] | F04 R12, § 11 |
| CGI art. 38, 4 | Écarts de conversion compris dans le résultat imposable | [V] (non-déductibilité de la provision : hypothèse du sujet) | F04 § 17 |

---

### 1.8 a Emprunt bancaire : catégorie, valeur initiale, taux effectif (1,5 pt)

**Catégorie et valeur initiale (0,5 pt).** L'emprunt n'est ni détenu à des fins de transaction ni désigné à la juste valeur : c'est un **passif financier évalué au coût amorti** [V IFRS 9 § 4.2.1] (annexe 1.3, point 4). Lors de sa comptabilisation initiale, il est évalué à sa juste valeur **minorée des coûts de transaction** directement attribuables [V § 5.1.1 ; F04 § 19.3] : 10 000 000 – 182 000 = **9 818 000 €**.

**Principe du taux effectif (0,75 pt).** Le taux d'intérêt effectif est le taux qui **actualise exactement** les sorties de trésorerie futures de l'emprunt (quatre versements d'intérêts de 360 000 € puis 10 360 000 € le 31/12/2030) pour obtenir le **montant net reçu** de 9 818 000 € ; il inclut les commissions et frais payés [V IFRS 9, appendice A ; F04 R11, § 19.3]. Appliqué chaque année au coût amorti d'ouverture, il donne la charge d'intérêts : l'écart entre cette charge et les intérêts versés augmente la dette jusqu'à la ramener à 10 000 000 € à l'échéance. Les frais de dossier sont ainsi répartis sur la durée de l'emprunt, au lieu d'être des charges de 2026. Le calcul du taux n'est pas demandé : il est fourni par la banque.

**Pourquoi 4,0089 % (0,25 pt).** Les frais réduisent la somme effectivement reçue sans réduire les sommes à payer : le coût réel du financement dépasse le taux nominal de 3,60 %.

### 1.8 b Comparaison, incidence et écritures (2 pts)

**Comparaison au 31/12/2026 (0,75 pt).**

| | Comptes individuels (PCG) | Comptes consolidés (coût amorti) | Écart |
|---|---:|---:|---:|
| Dette au 31/12/2026 | 10 000 000 | 9 851 596 | – 148 404 |
| Charges de 2026 | 542 000 (intérêts 360 000 + frais de dossier 182 000) | 393 596 | – 148 404 |

**Incidence (0,5 pt).** Résultat avant impôt **+ 148 404 €**. Les frais et les intérêts ayant été déduits fiscalement, la base fiscale de la dette est 10 000 000 € ; sa valeur consolidée est inférieure : différence temporelle imposable, **impôt différé passif de 37 101 €** (148 404 × 25 %). Résultat net **+ 111 303 €**. L'écart se résorbera de 2027 à 2030, chaque charge au taux effectif dépassant les intérêts versés.

**C4 – Bilan, 31/12/2026 – Emprunt au coût amorti** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 164 | Emprunts auprès des établissements de crédit (10 000 000 – 9 851 596) | 148 404 | |
| IDP | Impôt différé passif (148 404 × 25 %) | | 37 101 |
| RST.SOLTRAVES | Résultat SA SOLTRAVÈS (148 404 – 37 101) | | 111 303 |

**C4R – Compte de résultat** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 66116 | Intérêts des emprunts – complément au taux effectif (393 596 – 360 000) | 33 596 | |
| CH_ID | Charge d'impôt différé (148 404 × 25 %) | 37 101 | |
| RES_CR | Résultat | 111 303 | |
| 627 | Services bancaires et assimilés (frais de dossier) | | 182 000 |

**Réponses tolérées** : charge de 2026 présentée en une ligne d'intérêts de 393 596 € (annulation des 360 000 € puis constatation) ; écart de résultat justifié par l'étalement des frais (182 000 – part des frais comprise dans la charge au taux effectif, 33 596), si le montant est juste.

**Erreurs fréquentes** : emprunt évalué à la juste valeur ; frais laissés en charges de 2026 ; impôt différé actif ; taux effectif recalculé alors qu'il est fourni ; tableau du coût amorti non utilisé (`JUR-G05`, `JUR-G07`, `JUR-G08`).

**Références normatives (1.8)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 9 § 4.2.1, 5.1.1, appendice A | Passif au coût amorti ; évaluation initiale nette des coûts de transaction ; taux d'intérêt effectif | [V] (application : S) | F04 R11, § 19.3 |

---

### 1.9 a Centre d'essais produit par SOLTRAVÈS Chantiers (2,5 pts)

**Calcul (1 pt).**

| | Comptes de la SA SOLTRAVÈS | Comptes consolidés | Écart |
|---|---:|---:|---:|
| Valeur d'entrée | 1 500 000 | 1 140 000 | 360 000 |
| Amortissement 2026 (÷ 15 × 9 / 12) | 75 000 | 57 000 | 18 000 |
| Valeur nette au 31/12/2026 | 1 425 000 | 1 083 000 | **342 000** |

- Marge interne de **360 000 €**, réalisée par SOLTRAVÈS Chantiers ; l'excédent d'amortissement de **18 000 €** (neuf mois, du 01/04 au 31/12) est annulé chez la SA SOLTRAVÈS : résultat interne restant **342 000 €** (0,5 pt).
- La base fiscale du centre est sa valeur chez la SA SOLTRAVÈS (1 425 000 €) ; sa valeur consolidée est inférieure : **impôt différé actif de 85 500 €** (342 000 × 25 %). Effet net sur le résultat de SOLTRAVÈS Chantiers, à qui le résultat interne et la correction de l'amortissement sont imputés (annexe 1.3, point 8) : **– 256 500 €**, entièrement au groupe (filiale à 100 %) (0,5 pt).

**Présentation au compte de résultat par nature (0,5 pt).** Le coût d'un actif produit par le groupe pour lui-même est déterminé comme celui d'un actif acquis, en éliminant tous les profits internes [V IAS 16 § 22 ; F04 § 17.3]. Vu du groupe, le centre n'a pas été acheté mais **produit** : les travaux facturés (1 500 000 €, compte 704) disparaissent du chiffre d'affaires consolidé ; les charges engagées par SOLTRAVÈS Chantiers restent dans les charges par nature et sont compensées par une **production immobilisée** de 1 140 000 € (compte 722) ; la dotation aux amortissements est ramenée à 57 000 €.

**C5 – Bilan, 31/12/2026 – Résultat interne sur le centre d'essais** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2812 | Amortissements des agencements de terrains (75 000 – 57 000) | 18 000 | |
| IDA | Impôt différé actif (342 000 × 25 %) | 85 500 | |
| RST.CHANTIERS | Résultat SOLTRAVÈS Chantiers (342 000 × 75 %) | 256 500 | |
| 212 | Agencements et aménagements de terrains (1 500 000 – 1 140 000) | | 360 000 |

**C5R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 704 | Travaux (SOLTRAVÈS Chantiers) | 1 500 000 | |
| 722 | Production immobilisée – immobilisations corporelles (coût de production) | | 1 140 000 |
| 68112 | Dotations aux amortissements des immobilisations corporelles (SA SOLTRAVÈS) | | 18 000 |
| CH_ID | Produit d'impôt différé | | 85 500 |
| RES_CR | Résultat | | 256 500 |

**Réponses tolérées** : marge et amortissement en deux écritures distinctes ; amortissement calculé en jours, si le prorata est expliqué ; charges de production éliminées et remplacées par la variation de production, si le résultat est le même.

**Erreurs fréquentes** : marge éliminée sans correction de l'amortissement ; amortissement sur douze mois ; impôt différé passif ; ventes internes maintenues dans le chiffre d'affaires (`JUR-G01`, `JUR-G06`).

### 1.9 b Solde réciproque et dividendes (1 pt)

**C6 – Bilan – Solde réciproque des travaux** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 404 | Fournisseurs d'immobilisations (SA SOLTRAVÈS) | 300 000 | |
| 411 | Clients (SOLTRAVÈS Chantiers) | | 300 000 |

**Dividendes (0,75 pt).** Les dividendes versés à la SA SOLTRAVÈS par des entités consolidées sont éliminés de son résultat et reclassés en réserves (0,25 pt) :
- celui de **MOSANDRE** (352 000 €) est une distribution interne au groupe. Prélevé sur le résultat de 2025, antérieur à l'acquisition, il réduit les capitaux propres de MOSANDRE ; sa part revenant aux autres actionnaires (448 000 €) diminue les PNC (question 1.11 a) ;
- celui de **LUDÉRAC** (72 000 €) réduit la valeur d'équivalence des titres [V IAS 28 § 10 ; F05 § 4] : la mise en équivalence (question 1.11 b) est calculée sur les capitaux propres de LUDÉRAC après distribution.

**C7 – Bilan – Élimination des dividendes reçus** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RST.SOLTRAVES | Résultat SA SOLTRAVÈS (352 000 + 72 000) | 424 000 | |
| RSV.SOLTRAVES | Réserves SA SOLTRAVÈS | | 424 000 |

**C7R – Compte de résultat** (0,25 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 7611 | Revenus des titres de participation (SA SOLTRAVÈS) | 424 000 | |
| RES_CR | Résultat | | 424 000 |

**Erreurs fréquentes** : dividende de LUDÉRAC maintenu en résultat en plus de la quote-part de résultat ; dividende de MOSANDRE éliminé pour 800 000 € ; solde réciproque oublié (`JUR-G01`).

**Références normatives (1.9)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 16 § 22 ; IFRS 10 B86 c) | Coût d'un actif produit par l'entité, profits internes éliminés ; opérations intragroupe éliminées | [V] (présentation par nature : S) | F04 R14, § 17.3 |
| IAS 28 § 10 | Distributions reçues d'une entité mise en équivalence | [V] | F05 § 4 |

---

### 1.10 a Actif net identifiable et goodwill de MOSANDRE (2,5 pts)

**Actif net identifiable au 01/01/2026 (0,75 pt).** Les actifs identifiables et les passifs repris sont évalués à leur juste valeur à la date d'acquisition [V IFRS 3 § 18 ; F05 § 11], et les impôts différés qui s'y rapportent comptabilisés selon la norme sur l'impôt sur le résultat [V IFRS 3 § 24 ; IAS 12 § 66 ; F05 § 2].

| | Montant |
|---|---:|
| Capitaux propres de MOSANDRE au 01/01/2026 (4 000 000 + 3 200 000 + 9 700 000 + 1 700 000) | 18 600 000 |
| Écart d'évaluation de la ligne de recyclage | 2 400 000 |
| Impôt différé passif (2 400 000 × 25 %) | – 600 000 |
| **Actif net identifiable à la juste valeur** | **20 400 000** |

**Contrepartie transférée (0,25 pt).** 1 760 000 × 9,50 = **16 720 000 €**, hors frais (question 1.6 b).

**Goodwill partiel (0,5 pt).** PNC évaluées à leur quote-part de l'actif net identifiable : 56 % × 20 400 000 = 11 424 000 €. Goodwill = 16 720 000 – 44 % × 20 400 000 = 16 720 000 – 8 976 000 = **7 744 000 €** [V IFRS 3 § 19, § 32 ; F05 § 2.1].

**Goodwill complet, option retenue (1 pt).** PNC évaluées à leur juste valeur, le cours de Bourse de leurs actions : 2 240 000 × 9,00 = **20 160 000 €**.

| | Montant |
|---|---:|
| Contrepartie transférée | 16 720 000 |
| + Participations ne donnant pas le contrôle à la juste valeur | 20 160 000 |
| – Actif net identifiable | – 20 400 000 |
| **Goodwill complet** | **16 480 000** |
| dont part du groupe (16 720 000 – 8 976 000) | 7 744 000 |
| dont part des PNC (20 160 000 – 11 424 000) | 8 736 000 |

La part du groupe est égale au goodwill partiel. Le groupe a payé 9,50 € par action, les PNC sont évaluées à 9,00 € : le prix payé comprend une **prime de contrôle** que la juste valeur des actions des autres actionnaires ne comporte pas, ce qui explique que la part des PNC dans le goodwill soit, par action, plus faible que celle du groupe.

**Réponses tolérées** : impôt différé passif omis dans l'actif net, s'il est expressément écarté par une hypothèse (0,25 pt retiré) ; présentation du goodwill complet en ajoutant la part des PNC au goodwill partiel.

**Erreurs fréquentes** : frais d'acquisition inclus dans la contrepartie ; PNC évaluées à 9,50 € ; actif net de 18 600 000 € (écart d'évaluation oublié) ; capitaux propres au 31/12/2026 retenus pour le goodwill ; résultat de 2025 exclu des capitaux propres d'acquisition (`JUR-G02`, `JUR-G03`).

### 1.10 b Écart d'évaluation de la ligne de recyclage (1,5 pt)

L'écart d'évaluation est inscrit dans les comptes retraités de MOSANDRE, avec son impôt différé, puis amorti sur la durée d'utilité résiduelle de la ligne : 2 400 000 / 8 = **300 000 €** en 2026 ; l'impôt différé passif diminue de 75 000 € (300 000 × 25 %) et s'établit à 525 000 € au 31/12/2026. La charge d'amortissement consolidée repose sur la juste valeur de la ligne à la date d'acquisition [V IFRS 10 B88 ; F05 § 13] (0,25 pt).

**C8 – Bilan de MOSANDRE retraité, 31/12/2026** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 2154 | Matériels industriels – écart d'évaluation de la ligne de recyclage | 2 400 000 | |
| RST.MOSANDRE | Résultat MOSANDRE (300 000 × 75 %) | 225 000 | |
| 2815 | Amortissements des installations et matériels industriels (2 400 000 / 8) | | 300 000 |
| IDP | Impôt différé passif ((2 400 000 – 300 000) × 25 %) | | 525 000 |
| RSV.MOSANDRE | Réserves MOSANDRE – écart d'évaluation net à l'acquisition (2 400 000 × 75 %) | | 1 800 000 |

**C8R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 68112 | Dotations aux amortissements des immobilisations corporelles | 300 000 | |
| CH_ID | Produit d'impôt différé (300 000 × 25 %) | | 75 000 |
| RES_CR | Résultat | | 225 000 |

**Erreurs fréquentes** : écart d'évaluation non amorti ; amortissement passé en réserves ; impôt différé maintenu à 600 000 € (`JUR-G03`, `JUR-G06`).

### 1.10 c Effets et justification du goodwill complet (1 pt)

**Effets (0,5 pt).**

| Au 31/12/2026 | Goodwill complet (retenu) | Goodwill partiel | Écart |
|---|---:|---:|---:|
| Goodwill | 16 480 000 | 7 744 000 | + 8 736 000 |
| Participations ne donnant pas le contrôle | 20 762 000 | 12 026 000 | + 8 736 000 |
| Total de l'état de la situation financière | 136 323 399 | 127 587 399 | + 8 736 000 |
| Résultat attribuable aux propriétaires de la SA SOLTRAVÈS | 9 394 803 | 9 394 803 | 0 |

Le goodwill n'étant pas amorti et n'ayant pas perdu de valeur en 2026, le résultat n'est pas touché ; seule une perte de valeur, répartie entre le groupe et les PNC selon la base du résultat, différencierait à l'avenir les deux méthodes [V F05 § 13].

**Justification (0,5 pt).** Le choix est ouvert regroupement par regroupement [V IFRS 3 § 19]. Le goodwill complet présente l'entreprise acquise de façon homogène (100 % des actifs, des passifs **et** du goodwill, comme l'intégration globale intègre 100 % des autres éléments) ; il est ici aisé à mettre en œuvre parce que la juste valeur des PNC est **observable** (cours de Bourse sur Euronext Growth) ; il renforce les capitaux propres totaux et améliore la présentation de l'endettement relatif. En contrepartie, le total du bilan s'accroît d'un actif non amorti, exposé à une perte de valeur future.

**Erreurs fréquentes** : résultat attribuable aux propriétaires annoncé différent ; goodwill complet présenté comme imposé par les IFRS ; effet chiffré sur les seuls capitaux propres du groupe (`JUR-F02`).

**Références normatives (1.10)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 3 § 18, 19, 24, 32 ; IAS 12 § 66 | Juste valeur des actifs et passifs ; option d'évaluation des PNC ; goodwill ; impôts différés du regroupement | [V] | F05 § 2, § 2.1, § 11 |
| IFRS 10 B88 | Amortissement fondé sur la juste valeur à la date d'acquisition | [V] | F05 § 13 |

---

### 1.11 a Partage des capitaux propres de MOSANDRE (5 pts)

**Capitaux propres retraités au 31/12/2026 (1 pt).** Capital 4 000 000 + prime 3 200 000 + réserves 10 600 000 (après le dividende de 800 000 € prélevé sur le résultat de 2025) + écart d'évaluation net à l'acquisition 1 800 000 = **19 600 000 €** hors résultat ; résultat retraité 2 100 000 – 300 000 + 75 000 = **1 875 000 €**.

**Tableau de partage (2 pts).**

| | Total | Groupe (44 %) | PNC (56 %) |
|---|---:|---:|---:|
| Capitaux propres retraités hors résultat | 19 600 000 | 8 624 000 | 10 976 000 |
| Élimination des titres (hors frais) | – 16 720 000 | – 16 720 000 | |
| Goodwill complet | 16 480 000 | 7 744 000 | 8 736 000 |
| **Réserves** | 19 360 000 | **– 352 000** | **19 712 000** |
| **Résultat retraité** | 1 875 000 | **825 000** | **1 050 000** |
| **Total** | 21 235 000 | 473 000 | **20 762 000** |

Contrôle des PNC : juste valeur à l'acquisition 20 160 000 + résultat 1 050 000 – part du dividende 448 000 (56 % × 800 000) = 20 762 000 €.

**Lecture des réserves du groupe (0,5 pt).** Les réserves du groupe issues de MOSANDRE sont négatives de 352 000 € : c'est la part du groupe (44 %) dans le dividende prélevé sur des résultats antérieurs à l'acquisition, qui a réduit les capitaux propres de MOSANDRE après la date d'acquisition. Elle est exactement compensée par le dividende de 352 000 € reclassé en réserves chez la SA SOLTRAVÈS (écriture C7) : la distribution n'enrichit pas le groupe.

**C9 – Bilan, 31/12/2026 – Élimination des titres MOSANDRE, goodwill complet et partage** (1,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.MOSANDRE | Capital MOSANDRE | 4 000 000 | |
| 1041.MOSANDRE | Primes d'émission MOSANDRE | 3 200 000 | |
| RSV.MOSANDRE | Réserves MOSANDRE retraitées (10 600 000 + 1 800 000) | 12 400 000 | |
| RST.MOSANDRE | Résultat MOSANDRE retraité (2 100 000 – 225 000) | 1 875 000 | |
| EA | Goodwill complet de MOSANDRE | 16 480 000 | |
| RSV_G | Réserves consolidées – part du groupe (44 % × 19 600 000 – 16 720 000 + 7 744 000) | 352 000 | |
| 261.SOLTRAVES | Titres MOSANDRE (16 975 000 – 255 000) | | 16 720 000 |
| RST_G | Résultat consolidé – part du groupe (44 % × 1 875 000) | | 825 000 |
| RSV_M | Participations ne donnant pas le contrôle – réserves (56 % × 19 600 000 + 8 736 000) | | 19 712 000 |
| RST_M | Participations ne donnant pas le contrôle – résultat (56 % × 1 875 000) | | 1 050 000 |
| | **Totaux** | **38 307 000** | **38 307 000** |

**Réponses tolérées** : goodwill partiel puis complément de 8 736 000 € dans une écriture distincte (débit goodwill, crédit PNC) ; tableau présenté en partant des capitaux propres sociaux, avec une ligne de retraitements.

**Erreurs fréquentes** : titres éliminés pour 16 975 000 € ; PNC limitées à 56 % des capitaux propres retraités (oubli de leur part du goodwill) ; réserves du groupe calculées sur les capitaux propres à l'acquisition ; dividende compté deux fois (`JUR-G04`, `JUR-G01`).

### 1.11 b Mise en équivalence de LUDÉRAC (2 pts)

**Calcul (1 pt).** Capitaux propres de LUDÉRAC au 31/12/2026 : 4 100 000 – 240 000 + 640 000 = 4 500 000 €. Constituée en 2021 avec une souscription au pair, elle ne donne lieu à aucun goodwill ni écart d'évaluation.

| | Montant |
|---|---:|
| Valeur d'équivalence (30 % × 4 500 000) | **1 350 000** |
| – Coût des titres | – 840 000 |
| = Variation des capitaux propres depuis la constitution | 510 000 |
| dont réserves consolidées (30 % × (4 100 000 – 240 000) – 840 000) | 318 000 |
| dont quote-part du résultat de 2026 (30 % × 640 000) | 192 000 |

Avec le dividende de 72 000 € reclassé en réserves (écriture C7), la contribution de LUDÉRAC aux réserves consolidées est de 390 000 €, soit 30 % des 1 300 000 € de résultats accumulés au 31/12/2025.

**C10 – Bilan – Mise en équivalence de LUDÉRAC** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| TME | Titres mis en équivalence LUDÉRAC | 1 350 000 | |
| 261.SOLTRAVES | Titres de participation LUDÉRAC | | 840 000 |
| RSV_G | Réserves consolidées – part du groupe (30 % × 3 860 000 – 840 000) | | 318 000 |
| RST_G | Résultat consolidé – part du groupe (30 % × 640 000) | | 192 000 |

**C10R – Compte de résultat** (0,5 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| RES_CR | Résultat | 192 000 | |
| QP_MEE | Quote-part du résultat net des entités mises en équivalence | | 192 000 |

**Erreurs fréquentes** : valeur d'équivalence calculée avant le dividende (1 422 000 €) alors que le dividende a été reclassé en réserves ; dividende laissé en résultat ; PNC calculées sur LUDÉRAC (`JUR-G03`).

### 1.11 c SOLTRAVÈS Chantiers et capitaux propres consolidés (3 pts)

**C11 – Bilan – Élimination des titres SOLTRAVÈS Chantiers** (0,75 pt)

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| CAP_ELIM.CHANTIERS | Capital SOLTRAVÈS Chantiers | 2 500 000 | |
| RSV.CHANTIERS | Réserves SOLTRAVÈS Chantiers | 6 840 000 | |
| RST.CHANTIERS | Résultat SOLTRAVÈS Chantiers retraité (1 620 000 – 256 500) | 1 363 500 | |
| 261.SOLTRAVES | Titres SOLTRAVÈS Chantiers | | 2 500 000 |
| RSV_G | Réserves consolidées – part du groupe | | 6 840 000 |
| RST_G | Résultat consolidé – part du groupe | | 1 363 500 |

**Capitaux propres consolidés au 31/12/2026 (2,25 pts).**

| | Réserves | Résultat |
|---|---:|---:|
| SA SOLTRAVÈS : comptes individuels | 38 900 000 | 7 420 000 |
| C1 dérogatoires éliminés | | + 38 250 |
| C2 frais d'acquisition des titres en charges | | – 191 250 |
| C3 change latent | | + 60 000 |
| C4 emprunt au coût amorti | | + 111 303 |
| C7 dividendes de MOSANDRE et de LUDÉRAC | + 424 000 | – 424 000 |
| **SA SOLTRAVÈS retraitée** | **39 324 000** | **7 014 303** |
| SOLTRAVÈS Chantiers (C5, C11) | 6 840 000 | 1 363 500 |
| MOSANDRE (C9) | – 352 000 | 825 000 |
| LUDÉRAC (C10) | 318 000 | 192 000 |
| **Total part du groupe** | **46 130 000** | **9 394 803** |

| Capitaux propres consolidés | Montant |
|---|---:|
| Capital | 12 000 000 |
| Primes d'émission | 2 600 000 |
| Réserves consolidées | 46 130 000 |
| Résultat de l'exercice attribuable aux propriétaires de la SA SOLTRAVÈS | 9 394 803 |
| **Capitaux propres attribuables aux propriétaires de la SA SOLTRAVÈS** | **70 124 803** |
| **Participations ne donnant pas le contrôle** (dont résultat 1 050 000) | **20 762 000** |
| **Total des capitaux propres** | **90 886 803** |

Le capital et les primes consolidés sont ceux de la société mère ; ceux de SOLTRAVÈS Chantiers et de MOSANDRE sont éliminés avec les titres. Résultat de l'ensemble consolidé : 9 394 803 + 1 050 000 = 10 444 803 €.

**Contrôle global.** Capitaux propres individuels de la SA SOLTRAVÈS (60 920 000), de SOLTRAVÈS Chantiers (10 960 000) et de MOSANDRE (19 900 000) = 91 780 000 ; + retraitements de la SA SOLTRAVÈS (C1 à C4) 18 303 ; – centre d'essais 256 500 ; + écart d'évaluation net 1 575 000 ; – titres SOLTRAVÈS Chantiers 2 500 000 ; – titres MOSANDRE hors frais 16 720 000 ; + goodwill complet 16 480 000 ; + (valeur d'équivalence 1 350 000 – titres LUDÉRAC 840 000) 510 000 = **90 886 803 €**.

**Réponses tolérées** : résultat de chaque société présenté après partage, sans détail des retraitements de la mère, si les montants sont justes ; dividendes reclassés directement dans la ligne de chaque filiale.

**Erreurs fréquentes** : capital de MOSANDRE ajouté à celui de la mère ; PNC présentées hors des capitaux propres ; dividendes maintenus dans le résultat ; goodwill du groupe oublié dans les réserves (`JUR-G04`).

**Références normatives (1.11)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IFRS 10 § 22, B86, B94 ; IFRS 3 § 19, 32 | Élimination des titres, goodwill complet, PNC dans les capitaux propres | [V] | F03 § 3 ; F05 § 2.1, § 3 |
| IAS 28 § 10 | Valeur d'équivalence, quote-part de résultat, distributions | [V] | F05 § 4 |

---

### 1.12 a État de la situation financière consolidé au 31/12/2026 (4 pts)

**Impôts différés, compensés par société (0,5 pt).**

| Société | Éléments | Solde |
|---|---|---:|
| SA SOLTRAVÈS | IDA frais 63 750 + IDA centre d'essais 85 500 – IDP dérogatoires 12 750 – IDP emprunt 37 101 | actif 99 399 |
| MOSANDRE | IDP ligne de recyclage 525 000 | passif 525 000 |

L'impôt différé actif du centre d'essais relève de la SA SOLTRAVÈS, qui détient le centre et en déduira les amortissements ; l'imputation du résultat interne à SOLTRAVÈS Chantiers (annexe 1.3, point 8) ne concerne que le partage du résultat. Les impôts différés de sociétés différentes, imposées séparément, ne se compensent pas : actifs d'impôt différé 99 399 €, passifs d'impôt différé 525 000 €.

**État de la situation financière (3,5 pts : actif 1,25 pt ; capitaux propres 1 pt ; passifs 1,25 pt).**

| ACTIF | 31/12/2026 |
|---|---:|
| Goodwill | 16 480 000 |
| Autres immobilisations incorporelles | 2 340 000 |
| Immobilisations corporelles (50 260 000 + centre d'essais 1 083 000 + écart d'évaluation net 2 100 000) | 53 443 000 |
| Participations mises en équivalence | 1 350 000 |
| Actifs financiers non courants | 620 000 |
| Actifs d'impôt différé | 99 399 |
| **Actifs non courants** | **74 332 399** |
| Stocks | 14 870 000 |
| Clients et autres débiteurs | 26 940 000 |
| Trésorerie et équivalents de trésorerie | 20 181 000 |
| **Actifs courants** | **61 991 000** |
| **TOTAL DE L'ACTIF** | **136 323 399** |

| CAPITAUX PROPRES ET PASSIFS | 31/12/2026 |
|---|---:|
| Capital | 12 000 000 |
| Primes d'émission | 2 600 000 |
| Réserves consolidées | 46 130 000 |
| Résultat de l'exercice | 9 394 803 |
| **Capitaux propres attribuables aux propriétaires de la SA SOLTRAVÈS** | **70 124 803** |
| **Participations ne donnant pas le contrôle** | **20 762 000** |
| **Total des capitaux propres** | **90 886 803** |
| Emprunt bancaire (au coût amorti) | 9 851 596 |
| Autres emprunts et dettes financières | 7 380 000 |
| Provisions | 1 460 000 |
| Passifs d'impôt différé | 525 000 |
| **Passifs non courants** | **19 216 596** |
| Emprunts et dettes financières | 2 150 000 |
| Fournisseurs et autres créditeurs | 22 610 000 |
| Dettes d'impôt exigible | 940 000 |
| Provisions | 520 000 |
| **Passifs courants** | **26 220 000** |
| **TOTAL DES CAPITAUX PROPRES ET DES PASSIFS** | **136 323 399** |

Commentaires attendus : classement courant / non courant obligatoire, les actifs et passifs dont la réalisation ou le règlement est attendu dans les douze mois étant courants [V IAS 1 § 60, 66, 69 ; F14 § 2.2] ; l'emprunt bancaire, remboursable en 2030 et dont les intérêts sont payés au 31 décembre, est entièrement non courant ; les impôts différés ne sont jamais courants [V IAS 1 § 56] ; les PNC figurent **dans les capitaux propres**, séparément de ceux attribuables aux propriétaires de la mère [V IFRS 10 § 22 ; IAS 1 § 54] ; le goodwill peut figurer sur une ligne distincte ou dans les immobilisations incorporelles [V IAS 1 § 54, 55].

**Réponses tolérées** : goodwill inclus dans les immobilisations incorporelles (18 820 000 €) ; impôt différé actif du centre d'essais présenté au titre de SOLTRAVÈS Chantiers, totaux identiques ; ordre inverse des rubriques ; impôts différés compensés globalement si le candidat le justifie par une hypothèse d'intégration fiscale qu'il écarte ensuite (0,25 pt retiré).

**Erreurs fréquentes** : PNC présentées entre les capitaux propres et les dettes ; emprunt bancaire au nominal ; écarts de conversion ou dérogatoires maintenus ; état déséquilibré faute d'avoir repris les soldes de l'annexe (`JUR-F04`, `JUR-F07`).

### 1.12 b Note sur les jugements relatifs au contrôle de MOSANDRE (1,5 pt)

**Exigence (0,5 pt).** L'entité fournit des informations sur les **hypothèses et jugements importants** sur lesquels elle s'est fondée pour déterminer qu'elle contrôle une autre entité, notamment lorsqu'elle la contrôle **en détenant moins de la moitié des droits de vote** [V IFRS 12 § 7, § 9 b) ; F03 § 25.3].

**Note proposée (1 pt : 0,25 pt par élément).**

> **Note X – Jugements importants : contrôle de MOSANDRE**
>
> Le 01/01/2026, la SA SOLTRAVÈS a acquis 44 % du capital et des droits de vote de MOSANDRE, société dont les actions sont admises aux négociations sur Euronext Growth. Bien qu'elle ne détienne pas la majorité des droits de vote, le groupe a conclu qu'il contrôle MOSANDRE et l'intègre globalement à compter de cette date.
>
> Ce jugement repose sur les éléments suivants : les autres actions (56 %) sont réparties entre environ 2 300 actionnaires, dont aucun ne détient plus de 3 % et qui ne sont liés par aucun accord ; aux trois dernières assemblées générales, 56 % à 61 % des droits de vote ont été exercés, de sorte que la participation du groupe a représenté plus de 72 % des voix exprimées ; quatre des sept administrateurs, qui approuvent le budget et les investissements, fixent les prix de reprise des gazons usagés, autorisent les emprunts et choisissent le directeur général, ont été nommés sur proposition du groupe. Aucun autre actionnaire ne détient de droit de veto ni de droit de vote potentiel.
>
> Les participations ne donnant pas le contrôle (56 %) ont été évaluées à la date d'acquisition à leur juste valeur, d'après le cours de Bourse de l'action MOSANDRE (20 160 000 €) ; elles s'élèvent à 20 762 000 € au 31/12/2026. Le groupe réexamine ce jugement à chaque clôture : une participation plus forte des autres actionnaires aux assemblées ou un accord entre eux pourrait le conduire à une conclusion différente.

Éléments notés : participation détenue et conclusion ; dispersion et absence d'accord ; votes aux assemblées et composition du conseil ; réexamen et montant des PNC.

**Réponses tolérées** : note rédigée en style télégraphique, si les éléments y figurent ; mention complémentaire des informations sur le regroupement (contrepartie, base d'évaluation des PNC).

**Erreurs fréquentes** : note limitée au pourcentage de détention ; note qui justifie le contrôle par la seule prime payée ; confusion avec la note sur les méthodes comptables (`JUR-F10`).

**Références normatives (1.12)**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| IAS 1 § 54 à 56, 60, 66, 69 ; IFRS 10 § 22 | Postes minimaux, impôts différés non courants, classement courant / non courant, PNC dans les capitaux propres | [V] | F14 § 2.2 |
| IFRS 12 § 7, 9 b) | Jugements importants sur le contrôle | [V] (rédaction de la note : S) | F03 § 25.3 |

---

## DOSSIER 2 – OPÉRATIONS DE RESTRUCTURATION (25 points)

| Question | Compétence visée | Points |
|---|---|---:|
| 2.1 Qualification, différence avec une vente, régime juridique, référentiel | `1.1.a` Définir les opérations de restructuration et identifier le référentiel comptable applicable | 2 |
| 2.2 Régime de faveur : conditions, plein droit, conséquences pour TALBRESSE, engagements de BÉRANCE | `1.1.b` Maîtriser le régime fiscal de droit commun et le régime de faveur | 2,5 |
| 2.3 Contrôle, mode d'évaluation des apports, incidence du sens | `1.2.c` Déterminer le mode de valorisation des apports (valeur comptable ou réelle) | 1,5 |
| 2.4 a) Nombre d'actions à émettre, augmentation de capital | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1,5 |
| 2.4 b) Répartition du capital, équité pour DORVÉNIS | `1.2.a` Déterminer la parité d'échange et le nombre d'actions à créer | 1,5 |
| 2.5 Somme demandée : limite légale, condition fiscale, équité, conseil | `1.2.b` Déterminer une soulte simple et vérifier sa légalité ; `1.1.b` | 1,5 |
| 2.6 Valeur et composition des apports, libération, prime d'apport | `1.2.d` Calculer et composer les apports, y compris la fiscalité différée | 3 |
| 2.7 a) TALBRESSE : apport et réception des actions | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2 |
| 2.7 b) BÉRANCE : augmentation de capital et réalisation des apports | `1.3.a` Passer les écritures de base chez l'absorbante (bénéficiaire) et l'absorbée (apporteuse) | 2,5 |
| 2.8 Détention préalable de TALBRESSE dans BÉRANCE | `1.3.b` Adapter les écritures aux détentions préalables entre sociétés participantes | 2 |
| 2.9 a) Amortissements dérogatoires chez BÉRANCE et chez TALBRESSE | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) ; `1.1.b` | 1,25 |
| 2.9 b) Frais de l'opération, prime d'apport définitive | `1.3.c` Passer les écritures complémentaires (régime fiscal, situations particulières) | 0,75 |
| 2.10 Note à M. TALBRESSE | `1.4.a` Restituer au dirigeant les impacts de l'opération sur les documents de synthèse | 3 |
| **Total** | | **25** |

---

### 2.1 Qualification et référentiel (2 pts)

- *Qualification (0,75 pt).* Le projet de traité décrit un **apport partiel d'actif** : TALBRESSE transmet à BÉRANCE, société existante, l'ensemble des actifs et des passifs de sa branche de Brionne, qui forme une **branche autonome** (site, matériel, stocks, clientèle, onze salariés, dettes fournisseurs), et c'est **TALBRESSE elle-même** qui reçoit en échange des actions nouvelles de BÉRANCE [V PCG art. 710-2, F01 § 1]. TALBRESSE **n'est pas dissoute** : elle garde les aliments, et la branche est remplacée à son actif par des titres BÉRANCE. L'opération se distingue ainsi d'une scission, où la société disparaît et où ce sont ses associés qui reçoivent les titres.
- *Différence avec une vente (0,75 pt).*
  - Pour **BÉRANCE** : une vente l'obligerait à payer comptant la valeur de la branche, 2 850 000 € (annexe 2.4), alors qu'elle n'a que 250 000 € de disponibilités et 400 000 € d'emprunts : il faudrait s'endetter fortement. L'apport est payé en **actions émises**, sans sortie de trésorerie, et renforce ses capitaux propres.
  - Pour **TALBRESSE** : la vente lui procurerait de la trésorerie, mais la plus-value serait **imposée immédiatement** : 2 850 000 – 1 670 000 (valeur fiscale de l'actif net de la branche, 2.2) = 1 180 000 €, soit un IS de **295 000 €**. Dans l'apport, elle ne reçoit pas d'argent, mais des actions qui portent sa participation dans BÉRANCE à 84,31 % (2.4), et la plus-value est placée en sursis (2.2).
- *Régime juridique (0,25 pt).* La société qui apporte une partie de son actif et la bénéficiaire peuvent, d'un commun accord, soumettre l'apport au **régime juridique des scissions** [V C. com. L. 236-27, al. 1, F01 § 4] : l'opération reste un apport partiel d'actif, mais elle suit les règles des scissions, dont la limite de la soulte (2.5).
- *Référentiel (0,25 pt).* L'opération est enregistrée dans les **comptes individuels** des deux sociétés selon le **PCG, livre II, titre VII** (règlement ANC n° 2014-03 modifié), qui vise les apports partiels d'actif rémunérés par des titres et retracés dans un traité et fixe le mode d'évaluation des apports [V PCG art. 710-1, 720-1, F01 § 1].

---

### 2.2 Régime fiscal de faveur (2,5 pts)

- *Conditions (1 pt).*
  - Les deux sociétés sont **soumises à l'impôt sur les sociétés** [V CGI art. 210 C-1, F02 § 1].
  - L'apport porte sur une **branche complète d'activité** [V CGI art. 210 B-1, F02 § 1], c'est-à-dire un ensemble capable de fonctionner par ses propres moyens, apprécié selon l'organisation de l'apporteuse [V BOI-IS-FUS-20-20 § 10 à 90, F02 § 1] : activité réellement exercée depuis 2014, site distinct de l'usine de Bernay, matériel utilisé par la seule branche, onze salariés affectés qui la suivent, clientèle propre, stocks et dettes fournisseurs ; les services communs de TALBRESSE (comptabilité, paie, trésorerie) peuvent rester chez elle. Ce ne sont pas des éléments isolés.
  - L'opération repose sur un **motif économique** valable [V CGI art. 210-0 A, III, F02 § 1] : regrouper dans BÉRANCE deux activités qui ont les mêmes clients et les mêmes fournisseurs, recentrer TALBRESSE sur les aliments.
  - La définition fiscale de l'apport partiel d'actif vise un apport rémunéré par des **titres** de la bénéficiaire et ne mentionne pas de soulte [V CGI art. 210-0 A, I, 4°, F02 § 1] : l'apport ne doit procurer **aucune liquidité** à TALBRESSE (condition examinée en 2.5).
- *Plein droit (0,5 pt).* L'apport d'une branche complète bénéficie du régime **de plein droit** : **aucun agrément** n'est nécessaire et, depuis le 01/01/2018, TALBRESSE n'a **aucun engagement de conservation** des actions reçues [V CGI art. 210 B-1 ; BOI-IS-FUS-20-40, F02 § 1]. L'agrément, avec un engagement de conservation de trois ans, ne serait exigé que si les biens apportés ne formaient pas une branche complète [V CGI art. 210 B-3, F02 § 1].
- *Conséquences pour TALBRESSE (0,5 pt).* Les plus-values latentes de la branche ne sont **pas imposées** en 2027 [V CGI art. 210 A-1 et 210 B-1, F02 § 2] : 2 850 000 – 1 750 000 = 1 100 000 € par rapport à l'actif net comptable, 2 850 000 – 1 670 000 = 1 180 000 € par rapport à l'actif net fiscal. L'imposition est **reportée** : la plus-value de cession future des actions reçues sera calculée par référence à la **valeur fiscale des biens apportés** dans les écritures de TALBRESSE [V CGI art. 210 B-2, F02 § 1], soit l'actif net fiscal de la branche : 1 750 000 – 80 000 (dérogatoires, annexe 2.6) = **1 670 000 €**, et non les 1 750 000 € inscrits en comptabilité (2.7).
- *Engagements de BÉRANCE (0,5 pt)* [V CGI art. 210 A-3, F02 § 2 et § 4] : reprendre à son passif les provisions dont l'imposition est différée, ici les **amortissements dérogatoires** du matériel, qu'elle reconstitue et réintégrera dans les mêmes conditions que TALBRESSE (2.9 a) ; calculer la plus-value de cession future du **terrain** d'après sa valeur fiscale chez TALBRESSE ; inscrire les **stocks** à leur valeur fiscale. Les apports étant inscrits à la valeur comptable (2.3), aucune plus-value n'est constatée sur les biens amortissables : BÉRANCE poursuit les amortissements sur les valeurs de TALBRESSE et n'a aucune plus-value à réintégrer [V F01 § 3.2, F02 § 2 ter].

---

### 2.3 Contrôle et mode d'évaluation des apports (1,5 pt)

- *Situation de contrôle (0,75 pt).* Avant l'opération, TALBRESSE détient **75 %** des droits de vote de BÉRANCE et désigne seule son président : elle en a le **contrôle exclusif** (majorité des droits de vote), sans pacte qui le partagerait [V PCG art. 741-2, F01 § 2.1]. L'une des sociétés participantes contrôle préalablement l'autre : l'opération est réalisée sous **contrôle commun** [V PCG art. 741-1, F01 § 2.1]. Le contrôle s'apprécie entre les personnes morales TALBRESSE et BÉRANCE.
- *Mode d'évaluation (0,5 pt).* Sous contrôle commun, les apports sont évalués à la **valeur comptable**, quel que soit le sens de l'opération [V PCG art. 743-1, cas 1 et 2, F01 § 2.3] : l'opération ne fait que réorganiser des actifs qui restent sous le contrôle de TALBRESSE, et il n'y a pas lieu de les réévaluer. La plus-value latente de la branche et son fonds commercial non inscrit ne sont donc pas comptabilisés ; ils servent seulement au calcul de la rémunération (2.4).
- *Sens (0,25 pt).* TALBRESSE, qui contrôlait déjà BÉRANCE, **renforce** son contrôle (75 % → 84,31 %, 2.4) : l'apport est à l'envers au sens du PCG [V PCG art. 742-2, F01 § 2.2]. Mais le sens est **sans incidence** sous contrôle commun : la valeur comptable s'impose dans les deux cas.

---

### 2.4 Rémunération de l'apport (3 pts)

**a) Nombre d'actions et augmentation de capital (1,5 pt)**

- *Valeur réelle de la branche (0,5 pt).* 300 000 + 1 200 000 + 650 000 + 330 000 + 520 000 – 150 000 = **2 850 000 €**, fonds commercial non inscrit compris. Dans un apport partiel d'actif, le nombre d'actions se calcule directement à partir de la valeur de la branche et de celle d'une action de la bénéficiaire, même si les apports sont inscrits à la valeur comptable [V PCG art. 740-1, F01 § 1 et § 4].
- *Nombre d'actions (0,5 pt).* 2 850 000 / 600 = **4 750 actions** nouvelles, nombre entier.
- *Augmentation de capital (0,5 pt).* 4 750 × 100 = **475 000 €** ; capital après l'opération : 800 000 + 475 000 = 1 275 000 € (12 750 actions).

**b) Répartition du capital et équité (1,5 pt)**

- *Répartition (0,75 pt).*

| Associé | Actions avant | % avant | Actions émises | Actions après | % du capital et des droits de vote après |
|---|---:|---:|---:|---:|---:|
| SAS TALBRESSE | 6 000 | 75 % | 4 750 | 10 750 | 84,31 % |
| SARL DORVÉNIS | 2 000 | 25 % | | 2 000 | 15,69 % |
| **Total** | **8 000** | **100 %** | **4 750** | **12 750** | **100 %** |

- *Équité pour DORVÉNIS (0,75 pt).* Après l'opération, BÉRANCE vaut 4 800 000 + 2 850 000 = 7 650 000 €, soit 7 650 000 / 12 750 = **600 €** par action : la valeur unitaire est **inchangée**. Les 2 000 actions de DORVÉNIS valent 2 000 × 600 = **1 200 000 €** avant comme après. DORVÉNIS est **diluée** (25 % → 15,69 %) **sans perte de valeur** : BÉRANCE a reçu en apports exactement la valeur des actions qu'elle émet. De même, TALBRESSE détenait 6 000 × 600 + 2 850 000 = 6 450 000 € et détient 10 750 × 600 = 6 450 000 € : la rémunération est équitable [V F01 § 4 ; BOI-IS-FUS-30-20 § 20 et 30, F02 § 1].

---

### 2.5 Somme demandée en plus des actions (1,5 pt)

- *Limite légale (0,5 pt).* L'apport étant soumis au régime juridique des scissions, une soulte en espèces est permise dans la limite de **10 % de la valeur nominale des actions attribuées** [V C. com. L. 236-27, al. 1, et L. 236-18, al. 3, F01 § 4] : 10 % × 475 000 = **47 500 €**. La somme de 30 000 € respecterait cette limite. Elle n'est pourtant ni nécessaire ni sans danger : cette limite propre aux fusions et aux scissions n'est pas la contrainte décisive ici.
- *Condition fiscale (0,5 pt).* Le régime de faveur de l'apport partiel d'actif est réservé aux apports qui ne dégagent **aucune liquidité** pour l'apporteuse ; il n'est toléré qu'une somme **inférieure à la valeur d'une action** de la bénéficiaire, soit 600 € (annexe 2.6) [V BOI-IS-FUS-20-20 § 130, F02 § 1]. Le plafond de 10 % du nominal ne vaut pas pour l'apport d'une branche d'exploitation [V F02 § 1]. Avec 30 000 €, l'apport **sortirait de la tolérance** et serait **exposé à la perte du régime de faveur** : la plus-value de 1 180 000 € deviendrait imposable chez TALBRESSE (IS de 295 000 €, 2.1).
- *Équité et conseil (0,5 pt).* Aucun arrondi n'est nécessaire : la valeur de la branche correspond à un **nombre entier** d'actions (4 750, 2.4 a). Versés **en plus** des 4 750 actions, les 30 000 € sortiraient de BÉRANCE sans contrepartie : sa valeur tomberait à 7 620 000 €, soit 597,65 € par action, et DORVÉNIS perdrait 30 000 × 2 000 / 12 750 = **4 706 €**, que TALBRESSE gagnerait. Pour rester équitable, la somme devrait remplacer 30 000 / 600 = 50 actions (4 700 actions et 30 000 €), ce qui laisserait entier le problème fiscal. Il faut donc conseiller à M. TALBRESSE d'**y renoncer** et de retenir 4 750 actions sans soulte.

---

### 2.6 Valeur et composition des apports, prime d'apport (3 pts)

- *Valeur des apports (0,75 pt).* Actif net comptable de la branche à la date d'effet : actifs 1 900 000 – dettes fournisseurs 150 000 = **1 750 000 €** [V PCG art. 744-2, F01 § 3.2], sur la situation arrêtée au 31 mars 2027.
- *Valeurs brutes et amortissements (0,5 pt).* BÉRANCE reprend les **valeurs brutes** (bâtiment 1 500 000 €, matériel 1 200 000 €) et les **amortissements** de TALBRESSE (600 000 € et 700 000 €), et non les seules valeurs nettes (annexe 2.7) [V F01 § 3.2] : le plan d'amortissement se poursuit chez BÉRANCE.
- *Amortissements dérogatoires (0,5 pt).* Les 80 000 € d'amortissements dérogatoires sont des **provisions réglementées**, donc des **capitaux propres** de TALBRESSE, et non un passif [V PCG art. 214-8 et 313-1, F01 § 8] : ils ne sont **pas déduits** de l'actif net apporté. Les 1 750 000 € comprennent ces 80 000 €, qui seront reconstitués chez BÉRANCE par prélèvement sur la prime (2.9 a).
- *Éléments non inscrits (0,5 pt).* À la valeur comptable, le **fonds commercial** de la branche (520 000 €), qui n'est pas inscrit au bilan de TALBRESSE, et les plus-values latentes sur le terrain, le matériel et les stocks ne sont **pas comptabilisés** chez BÉRANCE, et aucune provision pour impôts n'est intégrée aux apports : il n'y a pas de fiscalité différée à constater [V PCG art. 743-1 et 744-2, F01 § 2.3 et § 3.2]. Ces valeurs n'ont servi qu'à fixer la rémunération ; de même, le bâtiment, qui vaut 1 200 000 €, est repris pour sa valeur nette de 900 000 €.
- *Libération (0,25 pt).* 1 750 000 € ≥ 475 000 € : l'actif net comptable suffit à libérer l'augmentation de capital, et l'exception qui imposerait les valeurs réelles ne joue pas [V PCG art. 743-3, F01 § 2.4].
- *Prime d'apport (0,5 pt).* 1 750 000 – 475 000 = **1 275 000 €**, avant reconstitution des dérogatoires et frais.

---

### 2.7 Écritures du 1er avril 2027 (4,5 pts)

**a) Chez TALBRESSE (2 pts)**

*S1 – Apport de la branche (1,25 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 467 | Divers comptes débiteurs – BÉRANCE, compte d'apport | 1 750 000 | |
| 2813 | Amortissements des constructions (bâtiment de Brionne) | 600 000 | |
| 2815 | Amortissements des installations, matériel et outillage industriels | 700 000 | |
| 401 | Fournisseurs (branche de Brionne) | 150 000 | |
| 211 | Terrains | | 200 000 |
| 2131 | Bâtiments (atelier et hangar de Brionne) | | 1 500 000 |
| 2154 | Matériels industriels | | 1 200 000 |
| 31 | Matières premières (copeaux et paille de lin bruts) | | 120 000 |
| 355 | Produits finis (litières ensachées) | | 180 000 |

*S2 – Réception des actions (0,5 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 261 | Titres de participation BÉRANCE (4 750 actions) | 1 750 000 | |
| 467 | Divers comptes débiteurs – BÉRANCE, compte d'apport | | 1 750 000 |

- *Aucun résultat d'apport (0,25 pt).* La branche sort pour sa valeur comptable, qui est sa valeur d'apport, et les titres reçus sont inscrits pour cette valeur d'apport [V PCG art. 1212-26, annexe 2.7, F01 § 9] : ni plus-value ni moins-value, et aucun impôt. Les 4 750 actions figurent pour 1 750 000 €, et non pour leur valeur réelle (2 850 000 €).

**b) Chez BÉRANCE (2,5 pts)**

*S3 – Augmentation de capital (1 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 4561 | Associés – Comptes d'apport en société (TALBRESSE) | 1 750 000 | |
| 101 | Capital (4 750 actions × 100 €) | | 475 000 |
| 1043 | Primes d'apport (1 750 000 – 475 000) | | 1 275 000 |

*S4 – Réalisation des apports (1,5 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 211 | Terrains | 200 000 | |
| 2131 | Bâtiments (atelier et hangar de Brionne) | 1 500 000 | |
| 2154 | Matériels industriels | 1 200 000 | |
| 31 | Matières premières (copeaux et paille de lin bruts) | 120 000 | |
| 355 | Produits finis (litières ensachées) | 180 000 | |
| 2813 | Amortissements des constructions | | 600 000 |
| 2815 | Amortissements des installations, matériel et outillage industriels | | 700 000 |
| 401 | Fournisseurs (branche de Brionne) | | 150 000 |
| 4561 | Associés – Comptes d'apport en société (TALBRESSE) | | 1 750 000 |

---

### 2.8 Détention préalable de TALBRESSE dans BÉRANCE (2 pts)

- *Effet sur la rémunération et les écritures (0,5 pt).* Les 6 000 actions BÉRANCE que détient TALBRESSE ne font pas partie des biens apportés et ne sont **ni annulées ni échangées** : dans un apport partiel d'actif, l'apporteuse subsiste et garde ses titres, et la bénéficiaire rémunère seulement la branche reçue. Le nombre d'actions nouvelles se calcule sur la valeur de la branche, sans tenir compte de la détention préalable (2.4) ; il n'y a **ni renonciation, ni boni, ni mali**, et les écritures S1 à S4 n'en dépendent pas.
- *Comparaison avec une absorption (0,5 pt).* Si TALBRESSE absorbait BÉRANCE, BÉRANCE disparaîtrait et TALBRESSE recevrait tout son patrimoine ; TALBRESSE ne pourrait pas se remettre ses propres titres : ses 6 000 actions BÉRANCE seraient **annulées**, seule la quote-part de DORVÉNIS (25 %) serait rémunérée par des titres TALBRESSE, et la comparaison entre 75 % de l'actif net reçu et la valeur des titres annulés (1 260 000 €) ferait apparaître un **boni ou un mali** [V C. com. L. 236-3, II, 1° ; PCG art. 745-1, F01 § 5.1]. Ici, au contraire, BÉRANCE subsiste et la participation de TALBRESSE **augmente**.
- *Titres et participation après l'opération (0,5 pt).*

| Titres BÉRANCE à l'actif de TALBRESSE | Nombre d'actions | Montant |
|---|---:|---:|
| Actions acquises en 2021 | 6 000 | 1 260 000 |
| Actions reçues en rémunération de l'apport (S2) | 4 750 | 1 750 000 |
| **Total** | **10 750** | **3 010 000** |

  TALBRESSE détient **84,31 %** du capital et des droits de vote de BÉRANCE (10 750 / 12 750) et en conserve le contrôle exclusif. Les deux lots restent inscrits à leur valeur d'entrée respective ; leur valeur réelle totale est de 10 750 × 600 = 6 450 000 €.
- *Valeur fiscale des titres (0,5 pt).* Les 6 000 actions anciennes ont pour valeur fiscale leur coût d'acquisition (1 260 000 €). Les 4 750 actions reçues ont pour valeur fiscale celle des biens apportés dans les écritures de TALBRESSE, soit l'actif net fiscal de la branche (1 670 000 €, 2.2), et non leur valeur comptable (1 750 000 €) [V CGI art. 210 B-2, F02 § 1]. Le poste a donc une valeur fiscale de **2 930 000 €**, inférieure de 80 000 € à sa valeur comptable (3 010 000 €) : TALBRESSE suit cet écart hors comptabilité jusqu'à la cession des actions reçues.

---

### 2.9 Écritures complémentaires du 1er avril 2027 (2 pts)

**a) Amortissements dérogatoires (1,25 pt)**

*S5 – Chez BÉRANCE : reconstitution (0,5 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1043 | Primes d'apport | 80 000 | |
| 145 | Amortissements dérogatoires (matériel de Brionne) | | 80 000 |

*S6 – Chez TALBRESSE : reprise (0,5 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 145 | Amortissements dérogatoires (matériel de Brionne) | 80 000 | |
| 78725 | Reprises sur provisions réglementées – amortissements dérogatoires | | 80 000 |

- *Justification (0,25 pt).* BÉRANCE reconstitue les amortissements dérogatoires par **prélèvement sur la prime d'apport** (annexe 2.6) pour les réintégrer dans les mêmes conditions que TALBRESSE ; c'est l'engagement pris sous le régime de faveur [V CGI art. 210 A-3 a ; BOI-IS-FUS-30-20 § 10, F01 § 8, F02 § 1]. Prime après reconstitution : 1 275 000 – 80 000 = **1 195 000 €**. Chez TALBRESSE, le matériel est sorti : les dérogatoires ne sont plus justifiés et sont repris en résultat ; ce produit de 80 000 € est **déduit extra-comptablement** de son résultat fiscal de 2027, puisqu'ils sont reconstitués chez BÉRANCE (annexe 2.6). Les capitaux propres de TALBRESSE ne changent pas : la baisse du poste 145 est compensée par le résultat.

**b) Frais de l'opération chez BÉRANCE (0,75 pt)**

*S7 (0,5 pt)*

| Compte | Intitulé | Débit | Crédit |
|---|---|---:|---:|
| 1043 | Primes d'apport (24 000 × 75 %) | 18 000 | |
| 444 | État – Impôts sur les bénéfices (24 000 × 25 %) | 6 000 | |
| 512 | Banques | | 24 000 |

- *Prime définitive (0,25 pt).* Les frais sont imputés sur la prime pour leur montant net d'impôt, option retenue par BÉRANCE [V PCG art. 212-9 ; avis CU CNC n° 2000-D, F01 § 7] ; l'économie d'impôt de 6 000 € diminue l'IS de 2027. Prime d'apport définitive : 1 275 000 – 80 000 – 18 000 = **1 177 000 €**.

---

### 2.10 Note à M. TALBRESSE (3 pts)

> **Objet : conséquences de l'apport de la branche de Brionne à BÉRANCE**
>
> *Bilan de TALBRESSE (1 pt).* L'opération remplace, à l'actif, les immobilisations nettes (1 600 000 €) et les stocks (300 000 €) de la branche par **3 010 000 €** de titres BÉRANCE (1 260 000 € pour les actions anciennes et 1 750 000 € pour les 4 750 actions reçues) ; au passif, les dettes fournisseurs de la branche (150 000 €) disparaissent. Le total du bilan passe de 8 400 000 € à **8 250 000 €**. L'apport ne dégage **aucun résultat d'apport** et **aucun impôt** : la branche est transmise pour sa valeur comptable. Le total des capitaux propres reste de **5 350 000 €** : les amortissements dérogatoires (80 000 €) sont repris en résultat, mais ce produit est déduit du résultat fiscal. TALBRESSE devient une société d'aliments pour chevaux qui détient 84,31 % de BÉRANCE.
>
> *Bilan de BÉRANCE (1 pt).*
>
> | Capitaux propres | Avant | Après |
> |---|---:|---:|
> | Capital (12 750 actions de 100 €) | 800 000 | 1 275 000 |
> | Prime d'apport (1 275 000 – 80 000 – 18 000) | – | 1 177 000 |
> | Réserve légale | 80 000 | 80 000 |
> | Autres réserves | 1 320 000 | 1 320 000 |
> | Amortissements dérogatoires | – | 80 000 |
> | **Total** | **2 200 000** | **3 932 000** |
>
> Contrôle : 2 200 000 + 1 750 000 – 18 000 = 3 932 000 €. À l'actif, les immobilisations nettes passent de 1 900 000 € à 3 500 000 € (les valeurs brutes et les amortissements de Brionne sont repris) et les stocks de 400 000 € à 700 000 € ; les disponibilités baissent des 24 000 € de frais, dont 6 000 € reviendront par la baisse de l'IS. Au passif, les dettes fournisseurs passent de 300 000 € à **450 000 €** ; les emprunts (400 000 €) ne changent pas. Le total du bilan passe de 2 900 000 € à 4 782 000 € : la branche est financée par des capitaux propres, sans emprunt nouveau, ce qui améliore la solvabilité de BÉRANCE à l'égard de ses banques et de ses fournisseurs.
>
> *Pour la SARL DORVÉNIS (0,5 pt).* Sa part du capital et des droits de vote passe de 25 % à **15,69 %** : elle est diluée, mais la valeur de ses 2 000 actions reste de **1 200 000 €**, car BÉRANCE émet ses actions à leur valeur réelle (600 €). Elle partagera désormais les résultats d'une société plus grande, qui regroupe granulés et litières.
>
> *Régime fiscal et somme demandée (0,5 pt).* Le régime de faveur, de plein droit et sans engagement de conservation des actions, évite à TALBRESSE l'IS immédiat de 295 000 € qu'aurait entraîné une vente ; l'imposition est reportée, car une cession future des actions reçues serait calculée par rapport à la valeur fiscale de la branche (1 670 000 €). Je vous recommande de **renoncer aux 30 000 €** : la somme n'est pas nécessaire (4 750 actions rémunèrent exactement la branche), elle exposerait l'apport à la perte du régime de faveur et, versée en plus des actions, elle ferait perdre 4 706 € à DORVÉNIS.

---

### Réponses tolérées

- 2.1 : distinction présentée par rapport à une scission en plus de la vente ; IS de la vente non chiffré si l'imposition immédiate de la plus-value est expliquée ; plus-value calculée sur l'actif net comptable (1 100 000 €, IS 275 000 €) si les dérogatoires sont ignorés, avec une pénalité limitée à l'item.
- 2.3 : sens qualifié « sans objet » ou non qualifié, dès lors que le candidat indique que la valeur comptable s'impose sous contrôle commun quel que soit le sens.
- 2.4 b : équité démontrée par la valeur unitaire inchangée (600 €) sans chiffrer la valeur des actions de DORVÉNIS ; pourcentages à une décimale.
- 2.5 : perte de DORVÉNIS calculée par la baisse de la valeur unitaire (2 000 × (600 – 597,65) = 4 700 € avec la valeur unitaire arrondie au centime) ; conseil exprimé comme une réduction de la somme sous 600 €, sans autre justification que la tolérance fiscale, si l'absence de nécessité d'un arrondi est relevée.
- 2.6 et 2.9 a : amortissements dérogatoires repris au crédit du compte 145 dans l'écriture de réalisation des apports (S4), avec un actif net apporté de 1 670 000 € et une prime de 1 195 000 € dès l'augmentation de capital, si la présentation reste cohérente dans tout le dossier [V F01 § 8, réponse tolérée].
- 2.7 : écriture unique d'apport et de rémunération chez TALBRESSE sans compte de débiteurs divers ; comptes 28131, 28154 ou 2154 subdivisés ; stocks sortis par 603 ou 7135 au lieu du crédit direct des comptes de stocks, si le montant est juste.
- 2.9 : prélèvement sur la prime d'apport pour porter la réserve légale au dixième du nouveau capital (47 500 €), présenté comme une décision facultative des associés : accepté si la prime définitive et les capitaux propres en tiennent compte (prime 1 129 500 €, capitaux propres inchangés à 3 932 000 €).
- 2.9 b : frais imputés pour leur montant brut (24 000 €, prime 1 171 000 €) si le candidat écrit l'hypothèse, avec une pénalité sur l'item de prime définitive : l'annexe 2.6 demande le montant net.

### Erreurs fréquentes

- Évaluer les apports à la valeur réelle parce que BÉRANCE a un associé minoritaire, ou parce que l'apport renforce le contrôle de TALBRESSE : sous contrôle commun, la valeur comptable s'impose quel que soit le sens [JUR-R05].
- Calculer le nombre d'actions sur la valeur comptable de la branche (1 750 000 / 600) ou sur la valeur comptable de l'action BÉRANCE : la rémunération se calcule toujours sur les valeurs réelles.
- Inscrire le fonds commercial (520 000 €) ou les plus-values de la branche chez BÉRANCE, ou une provision pour impôts, dans un apport à la valeur comptable.
- Déduire les amortissements dérogatoires de l'actif net apporté puis les prélever encore sur la prime (double prise en compte), ou oublier de les prélever sur la prime [JUR-R03].
- Annuler les 6 000 actions anciennes de TALBRESSE ou calculer un boni ou un mali, comme dans une absorption.
- Valider la somme de 30 000 € parce qu'elle respecte le plafond de 10 % du nominal, sans examiner la condition fiscale ni l'équité.
- Exiger un agrément ou un engagement de conservation des actions pour l'apport d'une branche complète.
- Oublier l'économie d'impôt dans l'imputation des frais, ou se tromper dans la prime définitive [JUR-R01].
- Retenir 1 750 000 € comme valeur fiscale des actions reçues, alors que les amortissements dérogatoires ont été déduits du résultat fiscal.

### Références

- PCG art. 710-1, 710-2, 720-1, 740-1, 741-1, 741-2, 742-2, 743-1, 743-3, 744-2, 745-1 ; art. 212-9, 214-8, 313-1, 1212-26 [V] — F01 § 1, 2, 3.2, 4, 5.1, 7, 8, 9.
- C. com. L. 236-3, L. 236-18, L. 236-27 (rédaction de l'ordonnance n° 2023-393 pour le chapitre VI) [V] — F01 § 4 et 5.1.
- CGI art. 210 A, 210 B, 210 C, 210-0 A [V] ; BOI-IS-FUS-20-20 § 10 à 130, BOI-IS-FUS-20-40, BOI-IS-FUS-30-20 § 10 à 30 [V] — F02 § 1, 2, 2 ter, 4.
- Avis CU CNC n° 2000-D (recueil ANC) [V] — F01 § 7.

---

## DOSSIER 3 – AUDIT (30 points — dont 12 points sur la durabilité)

| Question | Compétence visée | Points |
|---|---|---:|
| 3.1 Entité d'intérêt public ou non ; désignation obligatoire, un seul commissaire aux comptes, durée, fin de l'obligation | `3.1.b` Nomination et cessation | 1,5 |
| 3.2 Expert-comptable et commissaire aux comptes dans une même société ; signature du rapport | `3.1.a` Cadres d'exercice professionnel | 2 |
| 3.3 Actions de l'entité achetées par le chef de mission | `3.1.c` Principes déontologiques | 1,5 |
| 3.4 Estimation de la durée d'amortissement des agencements ; clubs déficitaires | `3.1.d` Référentiel normatif (NEP) | 1,5 |
| 3.5 Responsabilité civile pour les infractions d'un ancien dirigeant | `3.1.e` Mise en cause de la responsabilité | 1,5 |
| 3.6 Objectif de la certification ; assurance raisonnable ; non-immixtion | `3.2.a` Notion d'audit | 2 |
| 3.7 Convocation au conseil qui arrête les comptes ; moyens d'action | `3.2.b` Moyens d'action du CAC | 1,5 |
| 3.8 Immobilisations corporelles : risques, assertions, risque inhérent et risque lié au contrôle | `3.2.c` Approche par les risques | 2 |
| 3.9 Procédures ; chiffrage des anomalies ; écritures de correction ; incidence | `3.2.d` Démarche d'audit | 2,5 |
| 3.10 Refus de certifier pour désaccord | `3.2.e` Portée des opinions | 2 |
| 3.11 Norme volontaire : statut, objectif, structure ; pourquoi pas les ESRS | `3.3.a` Contexte et normes de durabilité | 2,5 |
| 3.12 Principes de préparation ; propositions de la directrice financière | `3.3.b` Principes de construction du reporting | 2,5 |
| 3.13 Vérification contractuelle avec assurance limitée ; distinction avec la certification légale ; acceptation | `3.4.a` Objectifs de la mission et nature de l'assurance | 2,5 |
| 3.14 Procédures sur la consommation d'énergie ; double comptage ; recalculs | `3.4.b` Démarche | 2,5 |
| 3.15 Conclusion d'assurance limitée sans réserve ; différence avec l'opinion sur les comptes | `3.4.c` Portée des avis | 2 |
| **Total** | | **30** |

---

### Partie A – Audit des comptes (18 points)

### 3.1 Entité d'intérêt public et obligation de désigner un commissaire aux comptes (1,5 pt)

**Entité d'intérêt public ou non (0,5 pt)**
- Sont des entités d'intérêt public, outre les établissements de crédit, les entreprises d'assurance, les institutions de prévoyance et les mutuelles, les personnes et entités dont les titres financiers sont admis aux négociations sur un **marché réglementé** [V L. 821-2 II 5°].
- **Euronext Growth est un système multilatéral de négociation**, non un marché réglementé [S] : être « coté » sur ce marché ne fait pas de PARVELLE une entité d'intérêt public. M. LANGOËT se trompe.
- Conséquences : pas de durée maximale du mandat du cabinet ni de rotation du signataire, règles propres aux entités d'intérêt public [V L. 821-45 ; L. 821-34 I] ; pas de comité spécialisé chargé de recommander le commissaire aux comptes [V L. 821-67] ; contrôle de l'activité du cabinet par la H2A ou, par délégation, par la CNCC [V L. 820-14].

**Obligation de désigner (0,5 pt)** : une SA est tenue de désigner au moins un commissaire aux comptes lorsqu'elle dépasse, **à la clôture d'un exercice**, deux des trois seuils : **5 000 000 €** de total du bilan, **10 000 000 €** de chiffre d'affaires hors taxes, **50** salariés en moyenne [V L. 225-218 al. 2 ; D. 225-164-1 (renvoi à D. 221-5 pour les seuils)].

| Clôture | Total du bilan | Chiffre d'affaires HT | Salariés | Seuils dépassés |
|---|---:|---:|---:|---|
| 2025 | 21 400 000 (> 5 000 000) | 9 600 000 (< 10 000 000) | 128 (> 50) | 2 : obligation |
| 2026 | 27 900 000 (> 5 000 000) | 11 200 000 (> 10 000 000) | 141 (> 50) | 3 : obligation |

**Nombre, durée et fin de l'obligation (0,5 pt)**
- **Un seul** commissaire aux comptes suffit : deux sont exigés des entités astreintes à publier des comptes consolidés [V L. 821-41 al. 1], ce que PARVELLE, sans filiale, n'est pas ; aucun suppléant n'est requis, CORBESSE étant une société pluripersonnelle [V L. 821-40 I al. 3].
- Mandat de **six exercices**, de 2024 à 2029, sans faculté de le réduire à trois exercices, réservée aux désignations volontaires ou fondées sur le régime des petits groupes [V L. 821-44 al. 1 ; L. 821-46].
- Un chiffre d'affaires repassé sous 10 000 000 € ne met pas fin au mandat ; à son expiration, PARVELLE ne sera plus tenue d'avoir un commissaire aux comptes que si elle n'a pas dépassé deux des trois seuils **pendant les deux exercices précédant l'expiration**, soit 2028 et 2029 [V D. 225-164-1 al. 2]. Avec un bilan et un effectif bien supérieurs aux seuils, cette situation est peu probable.

**Réponses tolérées**
- La qualification d'Euronext Growth présentée comme un « marché non réglementé » ou un « marché organisé » : points complets si la conséquence est tirée.

**Erreurs fréquentes**
- Assimiler toute société cotée à une entité d'intérêt public, ou imposer deux commissaires aux comptes à toute société cotée (`JUR-A01`).
- Retenir les anciens seuils de total du bilan et de chiffre d'affaires, périmés depuis 2024 (`JUR-A01`).
- Décrire les formalités de la désignation (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 II | Entités d'intérêt public | [V] (relu le 21/12/2026) ; qualification d'Euronext Growth : [S] | F09 § 20, § 43 |
| C. com. L. 225-218, D. 225-164-1, D. 221-5 | Seuils ; fin de l'obligation | [V] | F09 § 3.3, § 27 |
| C. com. L. 821-40, L. 821-41, L. 821-44, L. 821-46, L. 821-34, L. 821-45, L. 821-67, L. 820-14 | Suppléant ; co-commissariat ; durée ; règles propres aux entités d'intérêt public | [V] | F09 § 3.4-3.6, § 20 ; F10 § 6 |

### 3.2 L'expert-comptable, le commissaire aux comptes et la signature du rapport (2 pts)

**Deux cadres d'exercice (0,75 pt)**

| | Expert-comptable | Commissaire aux comptes |
|---|---|---|
| Inscription | Au **tableau de l'ordre**, tenu par le conseil régional de l'ordre [V ord. 45-2138 art. 3 I, art. 40] | Sur la **liste** établie par la **H2A** (inscription délégable à la CNCC) ; liste distincte pour la certification des informations en matière de durabilité [V L. 821-13 I-II ; L. 820-1 II] |
| Accès | Diplôme d'expertise comptable [V ord. art. 3 II] | Stage et certificat d'aptitude ou diplôme d'expertise comptable ; ce diplôme dispense du certificat, non de l'inscription [V L. 821-14 ; R. 821-47] |
| Autorités | Conseil national et conseils régionaux de l'ordre [V ord. art. 1, 28-33] | H2A (normes, contrôles, sanctions), CNCC et compagnies régionales [V L. 820-1 ; L. 821-12] |
| Nature | Mission contractuelle (tenue, révision, établissement des comptes) [V ord. art. 2] | Mission légale de certification, prestations [V L. 821-2 III-IV] |

L'inscription au tableau ne vaut pas inscription sur la liste des commissaires aux comptes [V F09 § 18].

**Conditions propres à CORBESSE, vérifiées (0,5 pt)**
- Société de commissaires aux comptes : majorité des droits de vote aux commissaires aux comptes, ici **85 %** (KERVAL, VAUDRÉMONT, MÉZERAC) ; présidente et directeurs généraux commissaires aux comptes [V L. 821-16 1°-2°].
- Société d'expertise comptable : plus des **deux tiers** des droits de vote aux experts-comptables, ici **100 %** ; représentants légaux experts-comptables [V ord. art. 7 II 1° et 4°].
- Les deux séries de conditions sont remplies ; M. TESSEREAU peut être associé minoritaire sans être commissaire aux comptes.

**Réponse à M. TESSEREAU (0,75 pt)**
- Dans une société de commissaires aux comptes, la certification est exercée **au nom de la société** par les **commissaires aux comptes personnes physiques associés, actionnaires ou dirigeants**, qui **signent le rapport** [V L. 821-25 al. 1]. Être associé et expert-comptable ne suffit pas : M. TESSEREAU n'est **pas inscrit** sur la liste ; il ne peut ni signer ni se présenter comme commissaire aux comptes. Le faire l'exposerait à un an d'emprisonnement et 15 000 € d'amende (usage du titre, exercice illégal) [V L. 821-7 1°-2°], et le rapport ne vaudrait pas certification [S].
- **Solution** : M. MÉZERAC, associé inscrit et disponible, reprend le dossier, revoit les travaux et signe le rapport ; la société est informée du changement de signataire [S].
- M. TESSEREAU peut, s'il ne crée aucun risque pour l'indépendance, apporter son concours comme collaborateur, **sous la responsabilité** du signataire [V L. 821-60 al. 2] ; ses travaux de révision de 2016-2017, anciens et sans lien avec les comptes de 2026, ne créent pas d'autorévision [S].

**Réponses tolérées**
- La présidente, Mme KERVAL, inscrite, retenue comme signataire : points complets.

**Erreurs fréquentes**
- Confondre l'inscription au tableau de l'ordre et l'inscription sur la liste de la H2A (`JUR-A01`).
- Admettre la signature d'un associé non inscrit au motif que la société est inscrite (`JUR-A01`).
- Décrire les formalités d'inscription (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Ord. 45-2138 art. 1-3, 7, 28-33, 40 | Ordre, tableau, sociétés d'expertise comptable | [V] | F09 § 2, § 17 |
| C. com. L. 820-1, L. 821-12 à L. 821-16, L. 821-25, L. 821-7, L. 821-60 ; R. 821-47 | Liste, instances, sociétés, signature, sanction pénale, collaborateurs | [V] (L. 821-7 et L. 821-25 relus le 21/12/2026) ; changement de signataire : [S] | F09 § 3.1-3.2, § 17, § 18, § 37, § 43 |

### 3.3 Les actions de M. FALAISIER (1,5 pt)

**Analyse (0,75 pt)**
- Sont **incompatibles** avec la mission l'acquisition ou la **détention, directe ou indirecte, d'actions** de l'entité certifiée par les associés et **salariés qui participent à la mission**, sauf par l'intermédiaire d'organismes de placement collectif diversifiés ; **aucun seuil** n'est prévu [V code de déontologie art. 33 I 1°]. Les personnes qui participent à la mission ne peuvent réaliser de **transaction** sur ses instruments financiers [V L. 821-31 II].
- M. FALAISIER, chef de mission, participe directement à la mission ; il a **acheté** 400 actions (5 800 €) en septembre 2026, **en cours de mandat**, et les détient : situation incompatible, quel que soit le montant. Le risque d'intérêt personnel est réel : il a dirigé en novembre les travaux sur les immobilisations, cycle dont dépend le résultat publié, donc le cours.
- La situation survenue en cours de mission doit être réglée **sans délai** [V code de déontologie art. 35] ; l'indépendance du cabinet n'est pas atteinte si la situation est réglée sans délai.

**Mesures (0,75 pt)**
- **Retrait immédiat** de M. FALAISIER de l'équipe [V art. 33, art. 35]. Une cession ne peut pas tenir lieu de mesure tant qu'il participe à la mission : la vente serait elle-même une transaction sur les titres de l'entité, interdite [V L. 821-31 II]. Il détient en outre des informations non publiques tirées de la mission (anomalies qui changent le bénéfice en perte), qu'il ne peut exploiter [S]. Le sort de ses titres se règle après son retrait.
- **Revue** par un autre membre expérimenté, sous la supervision de l'associé, des travaux qu'il a réalisés depuis septembre 2026 (intérim et programme des immobilisations), et reprise si nécessaire [S].
- **Documentation** de l'analyse et des mesures ; rappel des règles et contrôle des déclarations d'indépendance lors de chaque affectation [V code de déontologie art. 19 I 4° ; S].
- M. FALAISIER s'expose personnellement à des sanctions de la H2A [V L. 821-70 II 1°].

**Réponses tolérées**
- La cession des actions, assortie de la revue de ses travaux, retenue à la place du retrait : 0,5 pt sur 0,75 pour les mesures, sauf si le candidat précise qu'elle n'intervient qu'après le retrait de l'équipe (points complets).

**Erreurs fréquentes**
- Admettre la détention parce que le montant est faible ou que la participation est minime (`JUR-A01`).
- Conclure que le cabinet doit démissionner (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Code de déontologie art. 19, 33, 35 ; C. com. L. 821-31, L. 821-70 II | Liens financiers ; sans délai ; sanctions | [V] ; choix des mesures : [S] | F10 § 20, § 25, § 26 |

### 3.4 La durée d'amortissement des agencements et les clubs déficitaires (1,5 pt)

**Démarche de la NEP estimations (0,75 pt)**
- La durée d'amortissement est une **estimation** : le montant comporte une incertitude, la direction choisit une méthode, des **hypothèses** et des données [V NEP estimations § 01, § 05]. Le cabinet prend connaissance de la manière dont la direction retient ses hypothèses et apprécie le risque (subjectivité, indices de **biais**) [V § 13, § 15].
- Il apprécie si l'hypothèse importante, une durée de 15 ans, est appropriée au regard du référentiel : la durée d'utilisation se détermine selon des critères physiques, techniques, **juridiques** ou économiques, et **la plus courte** est retenue [V PCG art. 214-1]. Les agencements reviennent aux bailleurs en 2034 sans indemnité et rien ne documente un maintien dans les lieux : le critère juridique limite la durée à **9 ans** ; l'intention affichée de « rester » n'est pas étayée [V NEP estimations § 19 ; S, application].
- Clubs **déficitaires** : une fréquentation inférieure aux prévisions et des pertes répétées sont des **indices de perte de valeur** ; la direction doit comparer la valeur nette comptable à la valeur actuelle [V PCG art. 214-15 à 214-17]. Le cabinet en demande l'appréciation, examine les hypothèses des prévisions et leur cohérence avec le budget présenté aux banques, et l'issue des estimations antérieures [V NEP estimations § 14, § 19] ; c'est ce qui a été fait en février 2027 (annexe 3.5).
- Il obtient des **déclarations écrites** de la direction sur le caractère raisonnable des hypothèses importantes et communique ses conclusions au conseil [V § 28-29].

**Recalcul (0,5 pt)**

| Club | Agencements | Dotation sur 15 ans | Dotation sur 9 ans |
|---|---:|---:|---:|
| Louviers | 1 260 000 | 84 000 | 140 000 |
| Elbeuf | 1 170 000 | 78 000 | 130 000 |
| Poissy | 1 620 000 | 108 000 | 180 000 |
| **Total** | **4 050 000** | **270 000** | **450 000** |

Insuffisance d'amortissement de 2026 : **180 000 €** (première année d'utilisation : aucune correction des exercices antérieurs). Les terrains de padel de ces clubs, démontables et transférables, ne reviennent pas au bailleur : leur durée n'est pas limitée par le bail [S].

**Appréciation (0,25 pt)** : 180 000 / 230 000 = **0,78 fois** le seuil de signification : isolément, l'écart n'est pas significatif, mais il dépasse le seuil des anomalies manifestement insignifiantes (11 500 €) ; il est récapitulé et apprécié **cumulé** avec les autres anomalies du cycle (question 3.9) [V NEP anomalies § 8, § 14]. La justification de Mme CHARVIGNY (« durée de vie technique ») est un indice de biais.

**Réponses tolérées**
- La correction présentée comme un changement d'estimation à effet prospectif : sans incidence ici, les agencements étant mis en service le 01/01/2026.

**Erreurs fréquentes**
- Retenir la durée de vie technique sans examiner la durée des baux (`JUR-A01`).
- Demander le numéro de la norme ou la réciter sans l'appliquer (`JUR-A06`).
- Conclure à une correction obligatoire sans comparer l'écart aux seuils (`JUR-F02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP estimations § 01, 05, 13-15, 19, 28-29 | Démarche ; hypothèses ; biais ; déclarations | [V] ; application : [S] | F11 § 17.1, § 23.1 |
| PCG art. 214-1, 214-15 à 214-17 ; NEP anomalies § 8, § 14 | Durée la plus courte ; indices de perte de valeur ; cumul des anomalies | [V] ; durée limitée au bail : [S] | F11 § 14.1, § 16, § 37 |

### 3.5 Les faits imputés à M. ROUVILLÉ (1,5 pt)

**Règle (0,5 pt)**
- Le commissaire aux comptes est responsable, envers l'entité et les tiers, des conséquences dommageables des **fautes et négligences** qu'il commet dans l'exercice de ses fonctions [V L. 821-37 al. 1] : faute, préjudice et lien de causalité [S]. Sa mission procure une assurance raisonnable, non absolue : il est tenu d'une **obligation de moyens** [V NEP principes § 08-09 ; S].
- Il n'est **pas civilement responsable des infractions commises par les dirigeants et mandataires sociaux**, **sauf si, en ayant eu connaissance**, il ne les a pas **signalées dans son rapport à l'assemblée** [V L. 821-37 al. 3].

**Application (0,5 pt)**
- M. ROUVILLÉ était directeur général délégué, donc **mandataire social** : la règle s'applique. Le cabinet n'a appris les faits que le **10/02/2027** ; il ne les connaissait pas lorsqu'il a certifié les comptes de 2025.
- **Aucune faute propre** : les factures, inférieures au seuil des anomalies manifestement insignifiantes, étaient dissimulées par un dirigeant qui les affectait lui-même aux charges d'entretien ; l'audit par sondages ne garantit pas la découverte de toute fraude, et les dossiers sont conformes aux normes. Le préjudice (74 000 €) résulte des agissements de M. ROUVILLÉ et de l'absence de contrôle de l'affectation des factures, qui incombe à la société ; une créance est d'ailleurs constatée sur lui [S, application].

**Ce que le cabinet doit faire (0,5 pt)**
- Désormais informé, il doit **signaler ces faits dans son rapport à l'assemblée** qui statue sur les comptes de 2026 ; s'il ne le faisait pas, l'exception de L. 821-37 al. 3 jouerait contre lui [V L. 821-37 al. 3 ; S, application].
- Il **réévalue le risque de fraude** dans le cycle (affectation des factures aux chantiers, notamment dans les immobilisations en cours) et étend ses procédures ; il communique au conseil les irrégularités relevées [V L. 821-63 I ; S]. La révélation de faits au procureur de la République n'est pas à développer.

**Réponses tolérées**
- L'analyse menée seulement sur les conditions générales de la responsabilité civile, si l'absence de faute et de lien de causalité est démontrée : 0,25 pt de moins sur la règle.

**Erreurs fréquentes**
- Affirmer que le commissaire aux comptes garantit l'absence de fraude (`JUR-A01`).
- Confondre la responsabilité civile et les sanctions professionnelles prononcées par la H2A (`JUR-A01`).
- Développer la procédure de mise en cause ou la qualification pénale des faits (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-37 al. 1-3 ; L. 821-63 I | Responsabilité ; infractions des dirigeants ; communication au conseil | [V] (L. 821-37 relu le 21/12/2026) ; application : [S] | F09 § 7.1, § 20, § 43 ; F10 § 18 |
| NEP principes § 08-09 | Assurance raisonnable ; limites | [V] | F11 § 1.1 |

### 3.6 « Dites-moi si ces ouvertures sont une bonne décision » (2 pts)

**Objectif (0,5 pt)** : le commissaire aux comptes **certifie**, en justifiant de ses appréciations, que les comptes annuels sont **réguliers et sincères** et donnent une **image fidèle** du résultat, de la situation financière et du patrimoine [V L. 821-53 al. 1] ; il exprime une **opinion** après un audit des comptes [V NEP principes § 01]. La certification renforce la confiance des actionnaires, des banques et du marché dans les comptes, établis sous la responsabilité de la direction et arrêtés par le conseil.

**Assurance raisonnable (0,5 pt)** : assurance **élevée mais non absolue** que les comptes pris dans leur ensemble ne comportent pas d'**anomalies significatives**, compte tenu des limites de l'audit (sondages, limites des procédures de l'entité, éléments plus souvent présomptifs que concluants) [V NEP principes § 08-09] ; le seuil de signification (230 000 €) délimite ce qui est significatif.

**Limites de la mission (0,5 pt)**
- Mission permanente **à l'exclusion de toute immixtion dans la gestion** [V L. 821-54 I] ; la certification ne garantit **ni la viabilité ni la qualité de la gestion** [V L. 821-55]. Décider d'ouvrir trois clubs relève du directeur général et du conseil ; le cabinet ne s'en fait pas juge.
- Le **cours de Bourse** résulte du marché ; le commissaire aux comptes ne l'évalue pas et ne donne aucune appréciation sur la valeur de l'action [S].

**Réponse à Mme DUVERLAND (0,5 pt)**
- Le cabinet est tenu au **secret professionnel** : il ne peut communiquer à une actionnaire, avant l'assemblée, des informations obtenues dans sa mission [V L. 821-35 al. 1]. Il s'exprime par son **rapport**, présenté à l'assemblée du 24/06/2027, à laquelle il est convoqué.
- Il vérifie en revanche que les projets d'ouverture sont correctement traduits dans les comptes (immobilisations en cours, engagements, information de l'annexe) ; Mme DUVERLAND peut interroger le conseil et la direction.

**Réponses tolérées**
- L'absence de mention du secret professionnel, compensée par une réponse complète sur la non-immixtion : 0,25 pt sur 0,5.

**Erreurs fréquentes**
- Présenter l'assurance comme absolue ou la certification comme une garantie de la gestion ou du cours (`JUR-A01`).
- Donner un avis sur l'opportunité des ouvertures (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-53, L. 821-54 I, L. 821-55, L. 821-35 ; NEP principes § 01, § 08-09 | Définition ; assurance raisonnable ; non-immixtion ; secret | [V] ; cours de Bourse : [S] | F09 § 6, § 20 ; F11 § 1.1 ; F10 § 7 |

### 3.7 Le conseil du 16/03/2027 et les moyens d'action du cabinet (1,5 pt)

**Droit méconnu (0,5 pt)** : les commissaires aux comptes sont **convoqués à toutes les réunions du conseil d'administration qui examinent ou arrêtent des comptes annuels** ou intermédiaires, ainsi qu'à toutes les assemblées [V L. 821-65], par lettre recommandée avec demande d'avis de réception, en même temps que les administrateurs [V D. 821-185]. Le conseil du 16/03/2027 a arrêté les comptes sans le cabinet : **irrégularité**. Elle a privé le conseil de l'exposé direct des anomalies : le résumé du directeur général ne remplace pas la communication du commissaire aux comptes [V L. 821-63 I ; S]. Le délit de non-convocation ne vise que les **assemblées** et non le conseil [V L. 821-6 1° ; S, lecture].

**Ce que fait le cabinet (0,5 pt)**
- Il rappelle **par écrit** à Mme VERNAISON l'obligation de convocation et demande à être convoqué à toute nouvelle réunion qui examinerait les comptes [S].
- Il **communique au conseil**, par écrit, les modifications qu'il estime devoir être apportées aux comptes (annexe 3.5) et l'opinion envisagée si les comptes restent en l'état [V L. 821-63 I ; NEP rapport § 06] ; il suggère que le conseil délibère à nouveau sur les comptes avant l'assemblée [S].
- Il veille à être convoqué à l'assemblée du 24/06/2027 ; l'irrégularité ne change pas, par elle-même, son opinion, qui dépend des anomalies non corrigées (question 3.10).

**Moyens d'action sur le cycle (0,5 pt)**
- **Vérifications à toute époque** et **communication sur place** de toutes pièces : contrats de construction, baux, factures, procès-verbaux de réception, fichier des immobilisations, procès-verbaux du conseil ; **inspection** des clubs, des chantiers et de l'entrepôt ; assistance d'experts ou de collaborateurs [V L. 821-60].
- **Informations auprès des tiers** qui ont accompli des opérations pour le compte de PARVELLE (par exemple un maître d'œuvre qui suit les chantiers pour elle) ; les pièces détenues par ces tiers supposent une autorisation de justice [V L. 821-61 al. 2 ; D. 821-175]. Les fournisseurs (entreprises, fabricant de terrains) peuvent faire l'objet de **demandes de confirmation** maîtrisées par le cabinet [V NEP confirmations § 9 ; S].
- Faire obstacle à ces vérifications est un **délit** des dirigeants [V L. 821-6 3°].

**Réponses tolérées**
- L'irrégularité qualifiée de manquement de la présidente du conseil, si le droit de convocation est exposé : points complets.

**Erreurs fréquentes**
- Affirmer que l'absence de convocation au conseil est un délit ou qu'elle annule les comptes (`JUR-A01`).
- Confondre les droits d'investigation auprès de l'entité et auprès des tiers (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-65, D. 821-185, L. 821-6, L. 821-63 I | Convocation ; délit limité aux assemblées ; communication au conseil | [V] (L. 821-65 et L. 821-6 relus le 21/12/2026) ; lecture du délit : [S] | F09 § 5, § 20, § 22, § 43 |
| C. com. L. 821-60, L. 821-61, D. 821-175 ; NEP confirmations § 9 | Moyens d'action | [V] ; application : [S] | F11 § 2, § 6.3, § 23.2 |

### 3.8 Immobilisations corporelles : risques et assertions (2 pts)

**Risques et assertions (1,25 pt : 0,25 pt par risque correctement relié à ses assertions, dans la limite de 1,25 pt)**

| Risque | Origine dans les annexes | Assertions |
|---|---|---|
| Charges portées en immobilisations en cours (frais d'ouverture, publicité, prévente) | 1 620 000 € de frais dans 4 100 000 € d'immobilisations en cours ; transfert par la production immobilisée | Existence, évaluation (soldes) ; classification, réalité (flux) |
| Club mis en service resté en immobilisations en cours, sans amortissement | Vernon ouvert le 01/11/2026 | Séparation des exercices ; évaluation ; classification |
| Durée d'amortissement trop longue | Agencements amortis sur 15 ans, baux de 9 ans | Évaluation |
| Dépréciation non constatée | Elbeuf et Gaillon déficitaires, aucune appréciation d'indice | Évaluation |
| Terrains comptés deux fois ou introuvables ; coûts de transfert activés | Terrains déplacés entre clubs, fichier mis à jour en fin d'année ; démontage et remontage dans le coût de Vernon | Existence ; évaluation |
| Factures étrangères à l'activité ou affectées à tort à un chantier | Affectation par le seul directeur des travaux ; fraude de l'ancien directeur général délégué | Réalité ; existence ; droits et obligations |
| Information de l'annexe incomplète (méthodes, durées, engagements des chantiers) | Projets d'ouverture, baux | Présentation : exhaustivité, intelligibilité |

**Risque inhérent et risque lié au contrôle (0,75 pt)** : le risque d'audit se décompose en risque d'anomalies significatives (risque inhérent et risque lié au contrôle) et risque de non-détection [V NEP principes § 10-12].
- **Risque inhérent élevé** : montants importants (231 : 6 644 000 € pour un total du bilan de 27 900 000 €), opérations non courantes (trois chantiers, une mise en service), estimations (durées, valeur actuelle) fondées sur le jugement, **pression sur le résultat** (société cotée, budget en hausse présenté aux banques, cours en baisse) : indices de biais et facteurs de risque de fraude [V NEP risques § 02, § 40 ; S, application].
- **Risque lié au contrôle élevé** : un seul responsable affecte les factures aux chantiers, sans contrôle du service comptable ; fichier des immobilisations mis à jour une fois par an d'après ses seules indications ; fraude avérée d'un ancien dirigeant ; changement de directeur des travaux en cours d'année [V NEP principes § 11 ; S].
- En réponse, le cabinet réduit le **risque de non-détection** par des procédures de substance plus étendues et plus probantes (inspection physique, pièces externes, élément d'imprévisibilité) [V NEP principes § 13 ; NEP procédures § 03-13].

**Réponses tolérées**
- D'autres risques tirés des annexes (avances versées au fabricant, engagements de construction hors bilan), correctement reliés aux assertions.

**Erreurs fréquentes**
- Confondre « réalité » (flux) et « existence » (solde) (`JUR-A01`).
- Lister les composantes du risque sans les appliquer au cas (`JUR-A06`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP principes § 10-13 ; NEP risques § 02, § 40 ; NEP procédures § 03-13 ; NEP caractère probant § 9 | Risque d'audit ; facteurs de risque ; assertions | [V] ; application : [S] | F11 § 4.1, § 4.3, § 5 |

### 3.9 Procédures, anomalies et écritures (2,5 pts)

**Procédures (1 pt : 0,25 pt par procédure reliée à ses assertions, dans la limite de 1 pt)**
- **Rapprochement** des immobilisations en cours, par chantier et par nature, avec les factures, les contrats de construction et les bulletins de paie ; examen de la nature de chaque dépense au regard du coût d'entrée — *existence, évaluation, classification*.
- **Inspection physique** des chantiers, des clubs et de l'entrepôt ; relevé des **numéros de série** des terrains et rapprochement avec le fichier par club (terrains transférés) — *existence, exhaustivité*.
- **Procès-verbaux de réception** et date d'ouverture au public pour fixer la **mise en service** (Vernon : 01/11/2026) — *séparation des exercices, classification*.
- **Revue des baux** (durée, sort des agencements) et des contrats ; **recalcul** des amortissements selon les durées appropriées — *évaluation, mesure* [V NEP estimations].
- **Analyse des résultats par club** et des prévisions de la direction pour les clubs déficitaires — *évaluation* [V PCG art. 214-15 à 214-17].
- **Examen des factures affectées aux chantiers** par sondage, demande de confirmation auprès de fournisseurs, lecture des procès-verbaux du conseil — *réalité, droits et obligations*.
- **Procédure analytique** : coût par terrain ou par club comparé aux clubs ouverts précédemment ; part des frais non techniques dans le coût des chantiers — *vraisemblance*.
- **Déclarations écrites** de la direction et contrôle de l'annexe (méthodes, durées, engagements) — *présentation* [V NEP déclarations].

**Chiffrage des anomalies (0,5 pt)**

| Anomalie | Montant | Rapport au seuil (230 000) |
|---|---:|---:|
| Frais de pré-ouverture et de commercialisation des trois chantiers (680 000 + 940 000) | 1 620 000 | 7,04 |
| Démontage et remontage de deux terrains transférés de Gaillon (redéploiement) | 24 000 | 0,10 |
| Amortissement omis du club de Vernon : 2 160 000 / 15 × 2/12 = 24 000 ; 360 000 / 10 × 2/12 = 6 000 | 30 000 | 0,13 |
| Complément d'amortissement des agencements (question 3.4) | 180 000 | 0,78 |
| **Total (diminution du résultat avant impôt)** | **1 854 000** | **8,06** |

Justification : les salaires de l'équipe d'ouverture, la publicité, la prévente et les soirées de lancement ne sont pas nécessaires pour mettre les clubs **en place et en état de fonctionner** : ce sont des **charges** [V PCG art. 213-8, 213-11, 213-13]. Même rattachés au premier établissement, ils ne pourraient être activés qu'en frais d'établissement, sur option, alors que PARVELLE applique la **méthode de référence** (charges) [V PCG art. 212-9, 121-5]. Les coûts de **redéploiement** d'un actif sont exclus de son coût [V art. 213-12] ; l'amortissement commence à la **mise en service** [V art. 214-12]. Les terrains transférés restent amortis selon leur plan d'origine.

**Écritures de correction (0,5 pt)**

| Écriture | Compte | Intitulé | Débit | Crédit |
|---|---|---|---:|---:|
| X1 | 623 | Publicité, publications, relations publiques | 940 000 | |
| | 231 | Immobilisations corporelles en cours | | 940 000 |
| X2 | 722 | Immobilisations corporelles (production immobilisée) | 680 000 | |
| | 231 | Immobilisations corporelles en cours | | 680 000 |
| X3 | 2181 | Installations générales, agencements, aménagements divers | 2 520 000 | |
| | 6155 | Entretien et réparation sur biens mobiliers | 24 000 | |
| | 231 | Immobilisations corporelles en cours | | 2 544 000 |
| X4 | 68112 | Dotations aux amortissements des immobilisations corporelles | 30 000 | |
| | 2818 | Amortissements des autres immobilisations corporelles | | 30 000 |
| X5 | 68112 | Dotations aux amortissements des immobilisations corporelles | 180 000 | |
| | 2818 | Amortissements des autres immobilisations corporelles | | 180 000 |

Libellés : X1 reclassement en charges des campagnes publicitaires, de la prévente et des soirées de lancement ; X2 annulation de la production immobilisée des salaires des équipes d'ouverture ; X3 mise en service du club de Vernon au 01/11/2026 et frais de transfert de deux terrains en charges ; X4 amortissement de Vernon de novembre et décembre 2026 ; X5 complément d'amortissement de 2026 des agencements amortis sur la durée des baux. Écritures datées du 31/12/2026, présentées sans incidence d'impôt (hypothèse de l'énoncé). Après correction, le compte 231 s'élève à 2 480 000 € (6 644 000 − 1 620 000 − 2 544 000).

**Incidence (0,5 pt)**
- Résultat avant impôt : 1 530 000 − 1 854 000 = **− 324 000 €** : le **bénéfice devient une perte** ; les anomalies représentent 121,2 % du résultat avant impôt publié et **8,06 fois** le seuil de signification.
- Capitaux propres avant incidence de l'impôt : 12 400 000 − 1 854 000 = 10 546 000 € (− 15,0 %) ; immobilisations et total du bilan surévalués d'autant.
- Seuls, l'amortissement de Vernon et les frais de transfert seraient sous le seuil ; cumulées, les anomalies sont **significatives**, par leur montant et par leur nature (pression sur le résultat d'une société cotée) [V NEP anomalies § 14 ; NEP caractère significatif § 9].

**Réponses tolérées**
- Les frais de transfert enregistrés à un autre compte de charges externes (par exemple 611 ou 6152), justifié : points complets.
- Le seul reclassement des 1 620 000 € par le crédit du compte 231 et le débit d'un compte de charges par nature, sans distinguer la production immobilisée : 0,25 pt sur 0,5 pour les écritures.

**Erreurs fréquentes**
- Écriture sans libellé ou sans numéro de compte, ou non équilibrée (`JUR-F03`, `JUR-F04`).
- Laisser le club de Vernon en immobilisations en cours ou l'amortir à compter du 01/01/2026 ou du 31/12/2026 (`JUR-F07`).
- Ne pas cumuler les anomalies avant de les comparer au seuil (`JUR-F02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| PCG art. 121-5, 212-9, 213-8, 213-11 à 213-13, 214-12 ; liste des comptes | Coût d'entrée ; méthode de référence ; redéploiement ; mise en service ; comptes | [V] (relus le 21/12/2026) ; application : [S] | F11 § 16, § 37, § 47 |
| NEP anomalies § 8, § 14 ; NEP caractère significatif § 9 ; NEP estimations ; NEP déclarations | Cumul ; montant et nature ; procédures | [V] ; choix des procédures : [S] | F11 § 4.2, § 14.1, § 17.1 |

### 3.10 L'opinion (2 pts)

**Opinion (1 pt)** : anomalies significatives **non corrigées** (le directeur général refuse toute correction, le conseil a arrêté les comptes en l'état) : désaccord. Leurs incidences **ne peuvent pas être clairement circonscrites** :
- elles touchent **plusieurs postes** (immobilisations en cours et en service, amortissements, charges de personnel et production immobilisée, charges externes, résultat, capitaux propres, total du bilan) ;
- elles **changent le sens du résultat** : un bénéfice avant impôt de 1 530 000 € publié pour une perte de 324 000 € ; l'indicateur le plus suivi par les actionnaires, les banques et le marché est faussé ;
- elles représentent **8,06 fois** le seuil de signification et procèdent d'une **méthode** de la direction (activation de frais, durées) et non d'une erreur isolée.

Les comptes pris dans leur ensemble ne donnent pas une image fidèle : **refus de certifier pour désaccord** [V NEP rapport § 12-13 ; S, appréciation du caractère diffus].

**Pourquoi pas une réserve (0,5 pt)** : la réserve suppose des incidences clairement circonscrites et une formulation suffisante pour que l'utilisateur fonde son jugement en connaissance de cause [V NEP rapport § 09-10]. Une réserve chiffrant 1 854 000 € laisserait l'utilisateur devant des comptes qui affichent un bénéfice alors que l'exercice est en perte : elle ne suffirait pas. Ni **certification sans réserve** (anomalies significatives), ni **impossibilité** (aucune limitation : le cabinet a obtenu tous les éléments ; aucune incertitude multiple) [V NEP rapport § 08, § 14]. Une réserve aurait convenu si seule l'insuffisance d'amortissement des agencements, chiffrée et sans effet sur le sens du résultat, était restée non corrigée.

**Contenu du rapport (0,5 pt)**
- Partie « **Opinion** » : le cabinet déclare **refuser de certifier** que les comptes sont réguliers et sincères et donnent une image fidèle [V NEP rapport § 12].
- Partie « **Fondement de l'opinion** » : référentiel d'audit, indépendance, et **motifs du refus**, décrits et chiffrés (frais d'ouverture activés, club de Vernon, durées des agencements, effet sur le résultat : perte de 324 000 € avant impôt au lieu d'un bénéfice de 1 530 000 €) [V NEP rapport § 06, § 18].
- Justification des appréciations ; vérifications prévues par les textes ; responsabilités de la direction et du commissaire aux comptes ; date ; **signature de M. MÉZERAC** (question 3.2) [V NEP rapport § 18 ; R. 821-180].
- Les motifs du refus sont communiqués **au préalable** au conseil d'administration [V NEP rapport § 06 ; L. 821-63 I]. Les faits imputés à M. ROUVILLÉ sont signalés dans le rapport à l'assemblée (question 3.5).

**Réponses tolérées**
- Une certification avec réserve pour désaccord, si le candidat discute le caractère circonscrit et chiffre la réserve : 0,5 pt sur 1 pour l'opinion.

**Erreurs fréquentes**
- Retenir une impossibilité de certifier alors qu'aucune limitation n'existe (`JUR-A02`).
- Céder à la pression de la direction ou invoquer le cours de Bourse (`JUR-A02`).
- Retenir une opinion sans en exposer les motifs (`JUR-A02`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| NEP rapport § 06, § 08-14, § 18 ; R. 821-180 ; L. 821-63 I | Opinions ; motifs ; structure du rapport ; communication préalable | [V] ; appréciation du caractère diffus : [S] | F11 § 8, § 47 |

---

### Partie B – Durabilité (12 points)

### 3.11 La norme volontaire et les ESRS (2,5 pts)

**Statut (0,75 pt)**
- Norme d'information en matière de durabilité **d'application volontaire**, adoptée par la Commission européenne par le **règlement délégué (UE) 2026/1560** ; les entreprises **non soumises** à l'obligation de publier peuvent l'appliquer [V règl. 2026/1560 art. 2].
- Elle vise les entreprises qui ne dépassent pas **1 000 salariés** en moyenne, couvre de façon proportionnée les mêmes questions que les ESRS et **n'impose aucune obligation** de publication [V annexe I § 2-4]. Aucun avis d'assurance n'est exigé [V considérant 5].
- Le sigle « VSME » vient de l'EFRAG ; le règlement parle de « norme volontaire » [S].

**Objectif (0,5 pt)** : aider les entreprises non soumises à répondre aux demandes de données des **grandes entreprises clientes**, des **banques** et des **investisseurs**, et à mieux gérer leurs questions de durabilité [V annexe I § 1]. C'est exactement la situation de PARVELLE, sollicitée par ses banques et ses investisseurs. Élément de contexte, non exigé : la norme sert aussi de **plafond** : une entreprise soumise ne pourra exiger de ses partenaires de taille moyenne, pour son propre état de durabilité, que les données de l'annexe II, pour les exercices ouverts à compter du 01/01/2027 [V art. 1, 3, 4].

**Structure (0,5 pt)**
- **Module de base** (rubriques B1 et B2 d'informations générales, indicateurs B3 à B11 : énergie et émissions de gaz à effet de serre, pollution, biodiversité, eau, ressources et déchets, caractéristiques du personnel, santé et sécurité, rémunération et formation, condamnations pour corruption) : exigence minimale [V annexe I § 6-7, table des matières].
- **Module complet** (C1 à C9) : points de données susceptibles d'être demandés par les banques, les investisseurs et les entreprises clientes ; il suppose le module de base [V annexe I § 7].
- L'entreprise déclare l'option retenue : A (module de base) ou B (base et complet), comme PARVELLE en 2026 [V annexe I § 27 a)]. La norme ne prévoit pas d'analyse de double matérialité [V, lecture du texte].

**Pourquoi pas les ESRS (0,75 pt)**
- Le Code de commerce impose un état de durabilité aux sociétés « grandes entreprises » et, selon le calendrier de l'ordonnance de 2023, à certaines PME dont les titres sont admis sur un **marché réglementé** [V L. 232-6-3 I ; F12 § 10.2 ; S pour la référence au marché réglementé].
- PARVELLE n'est pas une grande entreprise (hypothèse) et ses actions sont négociées sur **Euronext Growth**, système multilatéral de négociation : elle n'est pas une société cotée au sens de ces règles (question 3.1) [S]. Elle **n'est pas tenue** de publier selon les ESRS ; les grandes sociétés cotées que cite M. LANGOËT relèvent d'un autre régime.
- Elle pourrait les appliquer volontairement, mais la norme volontaire, plus proportionnée, répond aux attentes de ses banques et investisseurs [S].

**Réponses tolérées**
- La structure décrite sans le détail des rubriques, si les deux modules et l'option sont présentés : points complets.

**Erreurs fréquentes**
- Présenter la norme volontaire comme obligatoire pour les PME cotées, ou toute société cotée comme tenue de publier selon les ESRS (`JUR-A01`).
- Faire calculer l'assujettissement au moyen de seuils non demandés (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué 2026/1560, art. 1-4, considérant 5, annexe I § 1-7, § 27 | Statut ; objectif ; modules ; plafond | [V] | F12 § 4, § 29, § 31 |
| C. com. L. 232-6-3 ; ordonnance 2023-1142 art. 33 | Champ de l'obligation | [V] ; qualification de PARVELLE : [S] | F12 § 10.2, § 25 |

### 3.12 Principes de préparation et propositions de Mme CHARVIGNY (2,5 pts)

**Principes (0,5 pt)**
- **Base de préparation** : rapport sur **base individuelle** (l'entreprise seule) ou consolidée ; PARVELLE, sans filiale, publie sur base individuelle, qui couvre toutes ses activités, y compris les sites **détenus, loués ou gérés** [V annexe I § 16-17, § 27 c) et e)].
- **Période** cohérente avec celle des états financiers ; rapport annuel s'il répond aux besoins de banques [V § 18].
- **Liens avec les états financiers** : informations cohérentes avec celles des comptes de la même période, références croisées [V § 23].
- Informations **pertinentes, fidèles, comparables, compréhensibles et vérifiables** [V § 11].
- **Comparatifs** à partir de la deuxième année, sauf pour les indicateurs publiés pour la première fois [V § 14].

**Propositions (2 pts : 0,5 pt par proposition)**

| Proposition | Appréciation |
|---|---|
| a. Exclure les quatre clubs ouverts en 2026 | **Non** : la base individuelle couvre toutes les activités de PARVELLE sur l'exercice ; un club ouvert en cours d'année est inclus pour sa période d'exploitation (Vernon : novembre et décembre). L'exclusion rendrait les informations infidèles et incohérentes avec les comptes, qui incluent ces clubs [V § 11, § 23, § 27 c) ; S]. Une explication de la croissance du réseau est utile. |
| b. Année contractuelle du 01/10/2025 au 30/09/2026 | **Non** : la période doit être cohérente avec l'exercice comptable (année civile 2026) ; les consommations sont reconstituées à partir des factures et relevés mensuels [V § 18, § 23]. |
| c. Aucun chiffre de 2025 pour l'énergie | **Non** : 2026 est la **deuxième année** de publication et l'énergie, indicateur du module de base, était publiée en 2025 : le comparatif est requis [V § 14]. Le changement du nombre de clubs s'explique (contexte, ratio par terrain), il ne justifie pas l'omission. Seuls les indicateurs du module complet, publiés pour la première fois, en sont dispensés. |
| d. Estimer le gaz de décembre de Gaillon sans le signaler | **Estimation acceptable, absence de mention non** : faute de facture, une estimation raisonnable fondée sur une méthode documentée est possible, mais l'information doit rester **fidèle et vérifiable** : elle est signalée comme estimation, avec sa méthode (38 MWh, 5,3 % du gaz) [V § 11 ; S, par analogie avec ESRS 1 § 88 et QC9]. La crainte des banques n'est pas un motif. |

**Réponses tolérées**
- Pour la proposition d, une référence aux seules caractéristiques qualitatives, sans l'analogie avec les ESRS : points complets.

**Erreurs fréquentes**
- Admettre l'exclusion des nouveaux clubs au nom de la représentativité (`JUR-A01`).
- Confondre la période de reporting et l'année contractuelle des fournisseurs (`JUR-A01`).
- Établir soi-même les chiffres corrigés à la place de l'entité (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué 2026/1560, annexe I § 11, § 14, § 16-18, § 23, § 27 | Base de préparation ; période ; cohérence ; comparatifs | [V] (relus le 21/12/2026) | F12 § 29, § 42 |
| ESRS 1 (2026) § 88, appendice B QC9 | Estimations signalées (analogie) | [V] ; analogie : [S] | F12 § 24 |

### 3.13 La vérification prévue par la lettre de mission (2,5 pts)

**Nature et objectif (0,75 pt)**
- PARVELLE n'étant tenue ni de publier ni de faire vérifier, la vérification est une **prestation** du commissaire aux comptes, définie par une **lettre de mission** [V L. 821-2 IV ; R. 821-195 ; F13 § 11]. Son objet, son référentiel (norme volontaire, option B), son niveau d'assurance et ses destinataires résultent du contrat.
- Objectif : conclure si le cabinet **n'a pas relevé d'erreurs, d'omissions ou d'incohérences** d'une importance telle qu'elles remettent en cause la **conformité à la norme volontaire** des indicateurs environnementaux et sociaux [V LD 2026 § 8, appliqué par analogie ; S].
- Seul l'axe des **informations** a un objet : la norme ne prévoit pas d'analyse de double matérialité (axe du processus sans objet), aucune information n'est publiée au titre de la taxonomie et aucune règle de balisage n'est applicable [V F13 § 11 ; annexe 3.6].

**Assurance limitée (0,5 pt)** : vérifications moins étendues qu'en assurance raisonnable par leur **nature**, leur **étendue** et leur **durée** ; conclusion sous une **forme négative** (« nous n'avons pas relevé… »), alors que la certification des comptes, d'assurance raisonnable, s'exprime sous une forme positive [V LD 2026, « Niveau d'assurance »].

**Distinction avec la certification légale (0,5 pt)**
- La certification des informations en matière de durabilité est une **mission légale** imposée aux entités soumises à la publication : avis sur la conformité aux ESRS, au processus de détermination des informations, au balisage et aux exigences de la taxonomie, par un commissaire aux comptes inscrit sur la liste spéciale ou un organisme tiers indépendant, désigné par l'assemblée, pour un mandat, avec un rapport destiné à l'organe qui statue sur les comptes [V L. 821-54 II ; L. 821-13 II ; L. 821-40 I ; L. 821-26].
- Ici, rien n'est imposé : la mission repose sur le contrat, porte sur une seule catégorie d'informations, selon une norme volontaire, et son rapport est adressé au conseil d'administration. Les **pouvoirs d'investigation légaux** ne s'y attachent pas : l'accès aux données résulte de l'engagement de PARVELLE [S, application ; F13 § 16].

**Acceptation (0,75 pt)**
- **Indépendance et impartialité** : avant toute nouvelle prestation, le cabinet vérifie qu'elle peut être réalisée de façon indépendante et qu'il peut poursuivre la certification des comptes [V A. 821-55 § 15] ; il **n'établit pas** les informations qu'il vérifie (autorévision) : la lettre de mission le prévoit [V code de déontologie art. 5 II ; S].
- **Référentiel** identifié et approprié (norme volontaire, option B, déclarée par l'entité) [V F13 § 16 ; S].
- **Compétence et ressources** : équipe formée à la durabilité ; signature par un associé inscrit sur la liste des commissaires aux comptes habilités en matière de durabilité, ici Mme VAUDRÉMONT, garantie de compétence sans être exigée pour une prestation [S].
- **Accès aux données** (factures, contrats, relevés) et **lettre d'affirmation** du directeur général, honoraires, calendrier, destinataires, publication du rapport : prévus par la lettre de mission [V LD 2026 § 4 ; S].

**Réponses tolérées**
- La vérification qualifiée de « mission contractuelle » sans le terme « prestation » : points complets.

**Erreurs fréquentes**
- Présenter la vérification comme la certification légale des informations en matière de durabilité, ou exiger une désignation par l'assemblée (`JUR-A01`).
- Présenter l'assurance limitée comme une assurance raisonnable « allégée » sans en tirer la forme négative (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| C. com. L. 821-2 IV, R. 821-195 ; règl. 2026/1560 considérant 5 | Prestation ; lettre de mission ; aucune assurance exigée | [V] ; qualification : [S] | F13 § 11 ; F12 § 29 |
| LD 2026 § 4, § 8, « Niveau d'assurance » ; L. 821-54 II, L. 821-13 II, L. 821-26, L. 821-40 I | Objectif ; assurance limitée ; mission légale | [V] ; application par analogie : [S] | F13 § 1, § 2, § 3 |
| A. 821-55 § 15 ; code de déontologie art. 5 II | Acceptation ; autorévision | [V] ; application : [S] | F10 § 12 ; F13 § 16 |

### 3.14 La consommation d'énergie (2,5 pts)

**Procédures (1,25 pt : 0,25 pt par procédure reliée à son objectif, dans la limite de 1,25 pt)**
- **Exhaustivité et absence de doublon** : rapprocher la liste des **quinze points de livraison** (contrats) de la liste des clubs et du siège, puis des lignes des relevés du fournisseur — *exhaustivité, exactitude* ; c'est ce contrôle qui révèle le double comptage de Louviers.
- **Exactitude** : rapprocher, par sondage, les consommations des **factures** du fournisseur et des **relevés des compteurs** (sources externes) [V LD 2026 § 8.3.2, inspection de documents externes].
- **Ventilation renouvelable** : examiner les **contrats** d'électricité d'origine renouvelable et les **garanties d'origine** associées, et vérifier que seuls les dix points concernés sont classés en énergie renouvelable — *réalité, classification*.
- **Cohérence avec les comptes** : rapprocher les consommations des charges d'énergie comptabilisées, en lien avec l'équipe d'audit des comptes [V LD 2026 § 3.2, § 11].
- **Procédure analytique** : consommation par terrain et par club, comparée entre clubs et avec 2025 — *vraisemblance* ; elle fait apparaître l'anomalie de Louviers (118,4 MWh par terrain contre 61).
- **Période** : rattachement des factures à cheval sur deux années (relevés de fin d'année) — *séparation des périodes*.
- **Estimation du gaz de Gaillon** : examen de la méthode, des données (décembre 2025, températures) et de la facture reçue après la clôture — *caractère raisonnable* ; **lettre d'affirmation** du directeur général [V LD 2026 § 4 ; S].

**Anomalie (0,5 pt)** : la consommation de Louviers (296 MWh) est comptée deux fois dans l'électricité renouvelable : surévaluation de **296 MWh**, soit 296 / 150 = **1,97 fois** le seuil retenu par le cabinet, et 6,0 % de la consommation totale corrigée. Corrigée, la consommation de Louviers ressort à 59,2 MWh par terrain, cohérente avec les autres clubs (61).

**Recalcul après correction (0,75 pt)**

| Consommation 2026 (MWh) | Énergies renouvelables | Énergies non renouvelables | Total |
|---|---:|---:|---:|
| Électricité | 2 650 (2 946 − 296) | 1 530 | 4 180 |
| Combustibles (gaz naturel) | – | 720 | 720 |
| **Total** | **2 650** | **2 250** | **4 900** |

Part de l'électricité d'origine renouvelable : 2 650 / 4 180 = **63,4 %** (au lieu de 65,8 %).

**Réponses tolérées**
- La part renouvelable rapportée à la consommation totale d'énergie (2 650 / 4 900 = 54,1 %), si le candidat le précise : points complets pour ce recalcul.

**Erreurs fréquentes**
- Recalculer les totaux sans contrôler les points de livraison qui les composent (`JUR-A06`).
- Corriger soi-même l'information publiée à la place de l'entité (`JUR-A05`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| Règl. délégué 2026/1560, annexe I § 32 | Consommation d'énergie ; électricité d'après les factures ; ventilation renouvelable | [V] | F12 § 34 |
| LD 2026 § 3.2, § 4, § 8.3.2, § 11 | Techniques ; cohérence avec les comptes ; lettre d'affirmation | [V] ; choix des procédures : [S] | F13 § 3, § 14 |

### 3.15 La conclusion sur le rapport de durabilité (2 pts)

**Conclusion (0,75 pt)** : l'erreur de 296 MWh, significative (1,97 fois le seuil), a été **corrigée** avant la date du rapport ; les autres indicateurs ont été vérifiés sans anomalie et l'estimation du gaz de Gaillon est signalée et raisonnable. Aucune erreur non corrigée ni limitation ne subsiste : **conclusion de conformité, sans réserve**, sur les indicateurs vérifiés [V LD 2026 § 17, appliqué par analogie ; F13 § 4.3 ; S]. Ni réserve (rien à motiver), ni non-conformité, ni impossibilité. Le cabinet peut mentionner l'énergie parmi les éléments ayant fait l'objet d'une attention particulière, ou formuler une observation sur l'estimation signalée ; c'est une faculté [V F13 § 4.4].

**Portée d'une assurance limitée (0,5 pt)** : la conclusion est **négative** (« nous n'avons pas relevé d'erreurs, d'omissions ou d'incohérences importantes de nature à remettre en cause la conformité… ») ; elle repose sur des vérifications **moins étendues** que celles d'un audit des comptes ; elle ne dit pas que les indicateurs sont exacts ou fidèles en tous points et ne couvre que les informations prévues par la lettre de mission (pas les informations générales de la base de préparation) [V LD 2026, « Niveau d'assurance » ; annexe 3.6].

**Différence avec l'opinion sur les comptes (0,75 pt)**
- Deux missions **distinctes** : lettre de mission, objet, référentiel, niveau d'assurance et rapport propres [V F13 § 10]. Le refus de certifier vient d'anomalies **non corrigées** des immobilisations ; l'erreur sur l'énergie, elle, a été corrigée.
- Les indicateurs vérifiés reposent sur des **sources propres** (factures et relevés d'énergie, contrats) non affectées par les anomalies comptables ; le refus de certifier ne s'étend donc pas au rapport de durabilité [S, application ; F13 § 16, § 22].
- Le cabinet lit néanmoins l'ensemble du rapport : le total du bilan, issu des comptes arrêtés, figure dans les informations générales, hors du champ de la vérification ; la conclusion le précise, et le cabinet s'assure qu'aucune incohérence avec les comptes n'affecte les indicateurs vérifiés [V LD 2026 § 3.2, § 11 ; S].

**Réponses tolérées**
- La mention d'une observation renvoyant à la note sur l'estimation du gaz de Gaillon : points complets si elle est présentée comme facultative.

**Erreurs fréquentes**
- Formuler une réserve sur une erreur corrigée, ou étendre le refus de certifier au rapport de durabilité (`JUR-A02`).
- Formuler la conclusion sous une forme positive (`JUR-A01`).

**Références**

| Référence | Contenu mobilisé | Statut | Fiche |
|---|---|---|---|
| LD 2026 § 3.2, § 11, § 17, « Niveau d'assurance » | Avis ; forme négative ; cohérence avec les comptes ; éléments d'attention | [V] ; application par analogie : [S] | F13 § 2.3, § 4, § 10, § 16, § 21, § 22 |
