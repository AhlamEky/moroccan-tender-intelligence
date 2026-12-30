# État des données

Date des tests : 02-04/12/2026. Environnement : Python, PyMuPDF, Tesseract (langues `fra`, `ara`), rendu des pages à 300 dpi.

Échelle de note (0-3) : 0 = inutilisable, 1 = erreurs majeures, 2 = utilisable avec corrections, 3 = fiable.

## 1. Inventaire et type de fichier

Test : extraction de texte avec PyMuPDF sur 12 PDF.

| Document | Pages | Caractères extraits | Type |
|---|---|---|---|
| 138-2026_AE_ACQUISITION | 2 | 0 | Scan |
| 138-2026_AE_MAINTENANCE | 2 | 0 | Scan |
| 138-2026_Annexe1_AO | 1 | 0 | Scan |
| 138-2026_AVIS_AO | 1 | 0 | Scan |
| 138-2026_BDP_ACQUISITION | 1 | 0 | Scan |
| 138-2026_BDP_MAINTENANCE | 1 | 0 | Scan |
| 138-2026_CONTRAT_MAINTENANCE | 19 | 0 | Scan |
| 138-2026_CPS | 18 | 0 | Scan |
| 138-2026_DH | 3 | 0 | Scan |
| 138-2026_RC | 9 | 0 | Scan |
| AVIS_EN_ARABE (Zagora 10/2026) | 1 | 3 266 | Texte natif |
| CAHIER_DES_CHARGES_ARABE | 8 | 19 558 | Texte natif |

Conclusion : les 10 PDF français du dossier 138/2026 sont des scans (aucune couche texte). L'OCR est obligatoire.
Diagnostic : l'avis contient 1 image, 0 police, 0 dessin vectoriel (page 1). Le texte copiable dans Edge vient de l'OCR du lecteur, pas du fichier.
Limite : les 2 PDF arabes viennent de Word. Aucun scan arabe réel n'a encore été testé.

## 2. OCR français : AVIS AO 138/2026 (page 1)

- Texte imprimé : bien reconnu. Montants lus correctement : estimation 800 040,00 DHS, maintenance 53 088,00 DHS, caution provisoire 16 000,00 DHS.
- Écriture manuscrite (date et heure d'ouverture des plis, date de visite des lieux) : non reconnue, la sortie est du bruit.
- Confiance : 379 mots analysés, 17 sous 60 (4,49 %). Un score faible ne prouve pas que le texte est manuscrit.
- Accents affichés `�` : problème d'encodage à l'écriture du fichier (redirection `>`), pas de l'OCR. Corrigé en écrivant en UTF-8 depuis Python.
- Décision : signaler les dates et montants incertains pour vérification humaine, et recouper avec les données du portail (date limite affichée : 10 déc. 2026, 08:30).

## 3. Arabe : AVIS_EN_ARABE (Zagora 10/2026, 1 page)

| Méthode | Faits retrouvés (sur 9) | Note | Défauts |
|---|---|---|---|
| Texte natif | 5/9 | 1,5 | Mots corrompus (permutation autour de ل), ordre de lecture désordonné, date et numéro d'avis fragmentés, cellule fusionnée du tableau perdue |
| OCR `ara` | 7/9 | 2 | `22.88` lu `22-8`, `3000.00` lu `3000.0`, URL et en-tête illisibles, 55 mots sur 370 sous 60 (14,9 %) |
| OCR `ara+fra` | 9/9 | 2,5 | Quelques mots erronés (`وزي رالد اخلية`), espaces manquants, parenthèses inversées |

Décision : OCR `ara+fra` comme source principale, natif comme contrôle des nombres.
Limites : une page, un document, 9 faits choisis par moi, PDF issu de Word (cas favorable). Le test ne vérifie pas le rattachement de la caution `3000.00` aux bons lots.

## 4. À tester

- OCR `fra` sur le RC et le CPS (pages 1 et suivantes), avec jeu de faits.
- CAHIER_DES_CHARGES_ARABE (8 pages).
- Un scan arabe réel.
- Comparaison avec PaddleOCR.

### OCR français : RC, page 3 (article 5, pièces à fournir)

- Texte dense, bien lu : numéros de décrets, d'arrêtés et d'articles corrects, accents et paragraphes conservés. Tampon et numéro de page sans bruit.
- Erreurs : titre `ARTICLE 5` lu `ARTICLE S` ; `imposé` lu `imposés` ; `;` lus `:` ; puces lues `e` et `Ÿ`.
- Mise en forme (gras, soulignement, niveaux de titre) perdue.
- Risque : une recherche sur « article 5 » rate ce titre. Mitigation : contrôle ciblé des titres d'articles et recoupement avec l'avis (qui cite l'article 5).
- Limite : une seule page, comparaison visuelle.

### OCR : BDP ACQUISITION (tableau, page 1)

- Le BDP est un formulaire vierge : prix unitaires, totaux et lignes Total HT/TVA/TTC sont vides. Pas de calcul possible sur ce document ; la fonctionnalité de calcul est reportée.
- Page en paysage (tableau pivoté de 90°). OCR par défaut : titre et 3 lignes sur 4 lus ; ligne 4 perdue sans avertissement ; numéros de prix, unités, quantités et lignes de totaux perdus.
- Risque : perte silencieuse d'une ligne. Mitigation prévue : contrôle de complétude (nombre de lignes annoncé vs extrait).
- À tester : rotation de la page, mode de segmentation (`--psm`).

### OCR : BDP ACQUISITION, test de rotation et de segmentation (page 1)

- Référence : 4/8 faits avec Tesseract `fra`, `rot0`, `psm 3`. Les 3 premières lignes du tableau sont lues, la ligne 4, les unités et les lignes de totaux sont perdues.
- Rotation 90° et 270° : 0 à 1 fait sur 8. L'hypothèse « page en paysage » n'est pas confirmée.
- `psm 6` : 0/8 (mode inadapté aux tableaux).
- Limite du test : il cherche des phrases entières ; un tableau lu dans un ordre différent peut les couper.
- Décision : BDP vierge, calcul reporté. Résultat tableau : non résolu avec Tesseract par défaut.

- Détection d'orientation (`image_to_osd`) : Tesseract suggère une rotation de 270° (équivalent `rot90` PIL), confiance 16,27. Détection d'écriture « Cyrillic » (0,76) : non fiable, ignorée.
- Test par phrases entières trop strict pour un tableau : à compléter par un test par mots.

### OCR : BDP ACQUISITION (tableau en page tournée)

- Formulaire vierge : aucun prix à extraire, calcul reporté.
- Tesseract `fra` : meilleur résultat 5/9 mots (test par mots, sensible à la casse) avec `rot0` + `psm 3`.
- Rotations 90° et 270° : 4/9 et 0/9. `psm 6` : 0 à 3/9. Aucun réglage ne retrouve la ligne 4 (« ESSAIS ET MISE EN SERVICE ») ni les unités.
- Détection d'orientation Tesseract : 270° (confiance 16,27) ; non confirmée par les scores.
- Risque : perte silencieuse d'une ligne de tableau. Mitigation prévue : contrôle de complétude.
- Statut : tableau non résolu avec Tesseract. À retester avec un autre moteur si les tableaux s'avèrent utiles à l'évaluation.

## Synthèse des tests (insensible à la casse, apostrophes et espaces normalisés)

| Test | Méthode | Faits retrouvés | Limites |
|---|---|---|---|
| Avis arabe Zagora 10/2026 | Texte natif | 5/9 | Mots corrompus, date fragmentée |
| | OCR `ara` | 7/9 | Décimaux mal lus |
| | OCR `ara+fra` | 9/9 | 1 page, PDF issu de Word |
| Avis AO 138/2026 | OCR `fra` | 8/8 (à confirmer après régénération) | Dates manuscrites non testées |
| RC 138/2026, page 3 | OCR `fra` | 10/12 | `ARTICLE S`, `imposés` |
| BDP ACQUISITION | OCR `fra`, `rot0`, `psm 3` | 6/9 (mots), 4/8 (phrases) | Ligne 4 et unités perdues |

Limite du protocole : le test cherche des sous-chaînes. Il ne détecte pas les caractères ajoutés ni le mauvais rattachement d'un montant à sa ligne.

### Avis AO 138/2026 : synthèse chiffrée

- 8/9 faits retrouvés (OCR `fra`, 300 dpi). Les 8 faits imprimés (numéro, objet, adresse, portail, estimation, maintenance, caution, renvoi à l'article 5) sont retrouvés.
- Fait manquant : la date d'ouverture des plis, écrite au stylo. L'OCR la lit comme du bruit.
- Reproductibilité : régénération du fichier avec la même commande, résultat identique.
- Limite du protocole : le test cherche des sous-chaînes ; il ne détecte pas les caractères ajoutés autour.

#
- RC page 9 : page de signatures (titre, objet, cadre « lu et accepté », tampons et signatures, date de tampon). Peu de contenu informatif. Contient des noms de personnes issus des tampons : texte OCR non publié. À étiqueter ou exclure lors de l'indexation.

### 5. Jeu de questions (phase 1)

Fichier : `evaluation/questions.json`, 54 questions annotées sur le dossier de consultation 138/2026/GST-CS-R1 (avis, règlement de consultation, CPS).

Chaque question contient : la réponse attendue, le document, la page, le passage exact et un type.

Répartition par type :

| Type | Nombre |
|---|---|
| Délai | 15 |
| Règle | 15 |
| Montant | 9 |
| Sans réponse | 3 |
| Pièce administrative | 2 |
| Référence | 2 |
| Procédure | 2 |
| Autres (liste, pièce technique, entité, critère, tableau) | 5 |
| Manuscrit | 1 |

Les 3 questions sans réponse portent sur des informations absentes du dossier (avance forfaitaire, variantes, taux des intérêts moratoires). L'absence a été vérifiée par recherche de mots-clés dans les textes OCR et dans les PDF, puis par lecture des articles concernés.

### Limites

- Une seule consultation (138/2026) : les résultats ne se généralisent pas à d'autres dossiers.
- Le RC contient deux articles numérotés « 13 » (dépôt des plis, p. 7 ; prix unitaires principaux, p. 8).
- Le CPS désigne la même personne par plusieurs termes (entrepreneur, prestataire de services, titulaire, fournisseur).
- Des informations apparaissent dans deux documents (par exemple les prix unitaires principaux, RC p. 8 et CPS p. 7) : une citation de l'un ou de l'autre est correcte.
- Réponses et passages relus à la main sur les PDF par une seule personne, sans seconde annotation.
- La vérification des questions sans réponse repose sur des mots-clés : un synonyme non testé pourrait cacher une réponse.
- Une question porte sur une date manuscrite (ouverture des plis), que l'OCR ne lit pas.

##
Un tableau avec : modèle, découpage, Recall@1, @3, @5, les ratés et leur cause quand tu l'as vérifiée. Ajoute les limites ci-dessus (questions écrites depuis les passages, un seul dossier, annotation par une seule personne). Mets aussi dans le README une ligne de résultat avec le nombre de questions, pas seulement le pourcentage.

### 6. Recherche de passages : premier essai

Protocole : modèle `intfloat/multilingual-e5-small`, similarité cosinus calculée avec numpy (pas de FAISS à ce stade, le corpus est petit). 50 questions évaluées (54 moins 3 sans réponse et 1 manuscrite). Une question est réussie si l'une des k premières pages distinctes retournées est la page annotée du bon document, ou une page listée dans `autres_sources`. Les résultats détaillés sont dans `evaluation/results/`.

| Découpage | Passages | Recall@1 | Recall@3 | Recall@5 |
|---|---|---|---|---|
| Une page = un passage | 28 | 0,54 | 0,70 | 0,86 |
| 800 caractères, chevauchement 150 | 105 | 0,74 | 0,88 | 0,94 |

Questions manquées à @5 :
- une page par passage : q10, q13, q24, q26, q34, q39, q45 ;
- 800 caractères : q13, q20, q26.

Le découpage à 800 caractères corrige 5 des 7 échecs, mais en introduit un nouveau (q20, numéro d'arrêté de dématérialisation).

### Diagnostic de deux échecs (q13, q26)

Dans les deux cas, le bon passage n'est pas dans le top 5 et les 5 scores sont très proches (écart d'environ 0,01). Pour q13, les passages retournés citent « maître d'ouvrage » dans d'autres contextes. Pour q26, ils portent sur d'autres articles (résiliation, exclusions, visite des lieux) alors que la page attendue contient le mot « attribué ». Piste à tester : recherche par mots-clés combinée aux embeddings.

### Limites

- Les questions ont été écrites en lisant les pages du dossier, elles reprennent donc en partie le vocabulaire des passages : les scores sont probablement optimistes pour de vraies questions d'utilisateurs.
- Un seul dossier, 50 questions, une seule annotatrice.
- Un seul modèle et une seule taille de passage testés (800 caractères).
- La mesure vérifie la page retrouvée, pas la justesse de la réponse finale.
- Une première version du script comptait des passages et non des pages distinctes, ce qui favorisait le découpage fin : ces chiffres ne sont pas conservés.

### Diagnostic de deux échecs (q13, q26) : rang du bon passage

| Question | Rang du bon passage | Score du bon passage | Score du 5e |
|---|---|---|---|
| q13 (maître d'ouvrage) | 20 | 0,809 | 0,830 |
| q26 (base d'attribution) | 12 | 0,817 | 0,824 |

Les scores des 20 premiers passages tiennent dans un intervalle d'environ 0,03 : l'ordre est peu discriminant sur ce corpus où presque chaque phrase parle de « maître d'ouvrage », de « marché » et d'« article ». Pour q26, le passage retourné en premier traite de la résiliation et le passage attendu (qui contient « attribué ») est au rang 12 : une recherche par mots-clés est testée ensuite.

Pour q13, le passage RC-p2-2 contient le titre « ARTICLE 3 : MAITRE D'OUVRAGE » et la phrase utile, mais aussi la fin de l'article 1, l'article 2 et le début de l'article 4. Il est classé 20e par les embeddings : un passage de 800 caractères qui mélange quatre articles semble diluer la phrase utile (hypothèse non vérifiée). Piste : découper par article.

### Comparaison embeddings, BM25 et fusion (passages de 800 caractères, 50 questions)

| Méthode | Recall@1 | Recall@3 | Recall@5 | Manquées à @5 |
|---|---|---|---|---|
| Embeddings (multilingual-e5-small) | 0,74 | 0,88 | 0,94 | q13, q20, q26 |
| BM25 (mots-clés) | 0,80 | 0,98 | 0,98 | q11 |
| Hybride (fusion de rangs, k=60) | 0,84 | 0,92 | 0,98 | q11 |

BM25 retrouve q13, q20 et q26, qui contiennent des termes précis (maître d'ouvrage, numéro d'arrêté, « attribué »). Limite : les questions ont été écrites en lisant les mêmes documents et reprennent leur vocabulaire, ce qui favorise la recherche par mots-clés. À tester sur des questions reformulées par une autre personne.

#
Pour q11 (« Que doit contenir le dossier technique ? »), BM25 place le bon passage au rang 10. Les passages mieux classés parlent aussi de « dossier technique » dans d'autres contextes (enveloppes électroniques, documentation technique, intro de l'article 5). Question ambiguë par vocabulaire répété.
