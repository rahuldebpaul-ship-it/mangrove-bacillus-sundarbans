# Mangrove Bacillus of the Sundarbans

**Halophilic endoglucanase sequence analysis and screening primer design**

Rahul Deb Paul — Biotechnology, BRAC University, Dhaka, Bangladesh
December 2026

## Question

Can salt-loving *Bacillus* from mangrove and coastal environments provide tough cellulases for converting plant waste such as bagasse into sugar? This project tests that idea on computer first, before any lab screening.

## What was done

- Compared endoglucanase sequences from **153 species**: 88 halophilic or haloalkaliphilic Bacillaceae and 65 *Bacillus* sensu lato reference species, one sequence per species.
- Measured amino-acid composition, charge pattern, predicted pI and predicted protease cleavage-site density.
- Ran a **length-matched sensitivity analysis**, because the two groups differ in enzyme length.
- Designed species-specific screening primers and checked them with NCBI Primer-BLAST.
- Designed a degenerate primer pair, **HaloCel-Deg1**, for the dominant halophilic subfamily.

## Main findings

- Halophilic enzymes carry a more negative charge pattern: net charge proxy **−3.97 vs −2.15 per 100 amino acids**, mainly through fewer basic residues (K+R).
- Predicted pI was lower in halophilic enzymes: **5.03 vs 6.23**, and stayed lower in the length-matched check (5.05 vs 5.42).
- Acidic and aromatic differences seen in the full dataset mostly disappeared when only similar-length enzymes were compared, so part of that signal came from enzyme length and domain architecture.
- Proteinase K cleavage-site density was almost identical (**50.50 vs 49.99 per 100 aa, p = 0.66**), so salt-associated enzymes should not be assumed protease-resistant without lab testing.

![153-species sequence comparison](figures/sequence_metrics_v3_153.png)

## Primers

Species-specific pairs checked in Primer-BLAST (organism-limited, nt database):

| Target | Product |
|---|---|
| *Halobacillus mangrovi* endoglucanase | 420 bp |
| *Bacillus subtilis* eglS (redesigned reverse primer) | 420 bp |
| *Bacillus pumilus* eglA | 440 bp |

Degenerate pair for the 48-species halophilic subfamily:

- HaloCel-Deg1_F: `GTBAAYGCHCARCAYCAYGGY` (288-fold degenerate, motif VNAQHHG)
- HaloCel-Deg1_R: `DCCCATRTTBGTYTCYTCRTT` (144-fold degenerate, motif NEETNMG)
- Product: **291 bp**; exact match in 30/48 subfamily species, near match in 44/48, no match in the 64 reference-group species in this dataset.

## Limits

This is computational work only. No isolate has been screened, no PCR has been run, and no enzyme activity has been measured yet. The next step is lab screening of coastal isolates with CMC plates, DNS activity assays, HaloCel-Deg1 PCR and Sanger confirmation, under supervisor guidance.

## Repository contents

- `reports/` — full reports (DOCX and PDF)
- `data/` — sequence metrics, protein and coding sequences, primer tables, statistics
- `figures/` — main comparison figure
- `scripts/` — retrieval, analysis and figure/report generation scripts

## Related project

BioLoop: *Bacillus* cellulase protection for bagasse saccharification. The mangrove project is the marine source of candidate salt-tolerant enzymes; BioLoop is the application.
