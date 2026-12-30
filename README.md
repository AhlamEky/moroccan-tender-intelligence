# Moroccan Tender Intelligence

Assistant d'analyse des appels d'offres marocains (français / arabe).
Objectif : extraire les informations clés d'un dossier de consultation, les citer avec leur page source, et signaler ce qui nécessite une vérification humaine.

## Statut
- Phase 0 terminée : POC d'extraction documentaire (OCR français et arabe).
- Phase 1 terminée : OCR complet de l'avis, du RC et du CPS (dossier 138/2026) et jeu de 54 questions annotées.
- Phase 2 en cours : recherche de passages. Comparaison d'embeddings, de BM25 et d'une fusion des deux. Pas encore de génération de réponses.

## Résultats de la phase 0 : extraction

| Test | Méthode | Résultat |
|---|---|---|
| Type des 12 PDF | extraction native | 10 scans français, 2 textes natifs arabes |
| Avis AO (FR) | OCR Tesseract | 8/9 faits (date manuscrite non lue) |
| RC page 3 (FR) | OCR Tesseract | 10/12 faits |
| Avis arabe | natif / OCR `ara` / OCR `ara+fra` | 5/9, 7/9, 9/9 |
| BDP (tableau) | OCR Tesseract | 6/9 mots, une ligne perdue |

## Résultats de la phase 2 : recherche de passages

Protocole : 50 questions évaluées sur le dossier 138/2026 (54 moins 3 sans réponse et 1 manuscrite). Une question est réussie si une des k premières pages distinctes retournées est la page annotée (ou une source alternative annotée). Détails dans `docs/etat_des_donnees.md` et `evaluation/results/`.

| Découpage | Méthode | Recall@1 | Recall@3 | Recall@5 |
|---|---|---|---|---|
| 1 page = 1 passage | Embeddings (multilingual-e5-small) | 0,54 | 0,70 | 0,86 |
| 800 caractères | Embeddings | 0,74 | 0,88 | 0,94 |
| 800 caractères | BM25 | 0,80 | 0,98 | 0,98 |
| 800 caractères | Fusion embeddings + BM25 | 0,84 | 0,92 | 0,98 |

Questions manquées à @5 (800 caractères) : q13, q20, q26 pour les embeddings ; q11 pour BM25 et la fusion.

## Limites connues
- Écriture manuscrite non reconnue (dates d'ouverture des plis).
- Tableaux : perte silencieuse possible de lignes.
- Arabe testé sur des PDF issus de Word, pas sur de vrais scans.
- Une seule consultation (138/2026), 50 questions, une seule annotatrice.
- Les questions ont été écrites en lisant les mêmes documents et reprennent leur vocabulaire, ce qui favorise la recherche par mots-clés. À valider sur des questions reformulées par une autre personne.
- Le découpage à longueur fixe mélange parfois plusieurs articles dans un même passage.
- La mesure vérifie la page retrouvée, pas la justesse d'une réponse générée.

## Décisions
- OCR obligatoire pour les scans.
- Arabe : OCR `ara+fra` en source principale, texte natif en contrôle des chiffres.
- Recherche : on garde pour l'instant les trois méthodes ; aucune n'est retenue comme meilleure sans test sur des questions reformulées.
- Les documents sources ne sont pas republiés (voir `data/sources.md`).

## Prochaines étapes
- Découpage par article (« ARTICLE n : ... »).
- Test sur 10 questions reformulées par une autre personne.
- Exclusion des pages sans contenu (garde, signatures).
- Génération de réponses avec citations, et refus de répondre.

## Reproduire
Voir `requirements.txt`. Tesseract (langues `fra`, `ara`) doit être installé. Les PDF ne sont pas fournis.

```
python src/build_chunks.py
python src/hybrid_eval.py data/processed/chunks_800.json
```

Détail des tests et du jeu de questions : [`docs/etat_des_donnees.md`](docs/etat_des_donnees.md)