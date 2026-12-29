# Moroccan Tender Intelligence

Assistant d'analyse des appels d'offres marocains (français / arabe).
Objectif : extraire les informations clés d'un dossier de consultation, les citer avec leur page source, et signaler ce qui nécessite une vérification humaine.

## Statut
## Statut
- Phase 0 terminée : POC d'extraction documentaire (OCR français et arabe).
- Phase 1 en cours : OCR complet de l'avis, du RC et du CPS (dossier 138/2026), et jeu de 54 questions annotées (`evaluation/questions.json`).
- Prochaine étape : RAG minimal (découpage, embeddings, recherche) et mesure du Recall@5.

## Résultats de la phase 0

| Test | Méthode | Résultat |
|---|---|---|
| Type des 12 PDF | extraction native | 10 scans français, 2 textes natifs arabes |
| Avis AO (FR) | OCR Tesseract | 8/9 faits (date manuscrite non lue) |
| RC page 3 (FR) | OCR Tesseract | 10/12 faits |
| Avis arabe | natif / OCR `ara` / OCR `ara+fra` | 5/9, 7/9, 9/9 |
| BDP (tableau) | OCR Tesseract | 6/9 mots, une ligne perdue |

## Limites connues
- Écriture manuscrite non reconnue (dates d'ouverture des plis).
- Tableaux : perte silencieuse possible de lignes.
- Arabe testé sur des PDF issus de Word, pas sur de vrais scans.
- Test sur une seule consultation (138/2026) et quelques pages.

## Décisions
- OCR obligatoire pour les scans.
- Arabe : OCR `ara+fra` en source principale, texte natif en contrôle des chiffres.
- Les documents sources ne sont pas republiés (voir `data/sources.md`).

## Reproduire
Voir `requirements.txt`. Tesseract (langues `fra`, `ara`) doit être installé.