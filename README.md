# Moroccan Tender Intelligence

Assistant d'analyse des appels d'offres marocains (français / arabe).
Objectif : extraire les informations clés d'un dossier de consultation, les citer avec leur page source, et signaler ce qui nécessite une vérification humaine.

## Statut
- Phase 0 terminée : POC d'extraction documentaire (OCR français et arabe).
- Phase 1 terminée : OCR complet de l'avis, du RC et du CPS (dossier 138/2026) et jeu de 54 questions annotées.
- Phase 2 en cours : recherche de passages. Premier résultat : Recall@5 de 0,94 avec des passages de 800 caractères. Pistes : recherche hybride (mots-clés), exclusion des pages sans contenu, autres tailles de passages.

## Résultats de la phase 0

| Test | Méthode | Résultat |
|---|---|---|
| Type des 12 PDF | extraction native | 10 scans français, 2 textes natifs arabes |
| Avis AO (FR) | OCR Tesseract | 8/9 faits (date manuscrite non lue) |
| RC page 3 (FR) | OCR Tesseract | 10/12 faits |
| Avis arabe | natif / OCR `ara` / OCR `ara+fra` | 5/9, 7/9, 9/9 |
| BDP (tableau) | OCR Tesseract | 6/9 mots, une ligne perdue |
| Recherche de passages (RAG, étape 1) | Embeddings multilingual-e5-small | Recall@5 : 0,86 (une page par passage) ; 0,94 (800 caractères), sur 50 questions |

## Limites connues
- Écriture manuscrite non reconnue (dates d'ouverture des plis).
- Tableaux : perte silencieuse possible de lignes.
- Arabe testé sur des PDF issus de Word, pas sur de vrais scans.
- Test sur une seule consultation (138/2026) et quelques pages.
- Évaluation de la recherche : 50 questions écrites en lisant les mêmes documents, un seul dossier. Les scores sont à prendre comme un point de départ.

## Décisions
- OCR obligatoire pour les scans.
- Arabe : OCR `ara+fra` en source principale, texte natif en contrôle des chiffres.
- Les documents sources ne sont pas republiés (voir `data/sources.md`).

## Reproduire
Voir `requirements.txt`. Tesseract (langues `fra`, `ara`) doit être installé.