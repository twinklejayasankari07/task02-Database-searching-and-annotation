# BLAST search: human haemoglobin beta (NP_000509.1)

## Search parameters
| Setting | Value |
|---|---|
| Query | NP_000509.1 (147 aa) |
| Program | blastp (NCBI web) |
| RID | JJCSF3N3014 |
| Database | TO FILL |
| Date run, BLAST version | TO FILL |
| E-value threshold, matrix, word size, gap costs | TO FILL |
| Max target sequences, filters | TO FILL |

## Results
100 hits. Identity 86.47-100 %, bit score 287-301, E-value 1.02e-102 to 4.05e-97.

## Interpretation
- The query is haemoglobin subunit beta. The RefSeq record for NP_000509.1 gives this name.
- The very low E-values, high identity and near full-length alignments strongly support homology.
- Many hits are PDB chains (names like 1A3N_B). They are structures and variants of haemoglobin, so 100 hits do not mean 100 species.
- Hits from other primates are likely orthologs. A phylogenetic analysis would be needed to confirm this.
- PDB chains can start at residue 2 or 3 of the query, as the initiator methionine is often absent from the mature protein.

## Limitations
- The list stops at 100 hits, probably the maximum-target setting, so more distant relatives are not shown.
- The search cannot establish function on its own.

## How to run
Repeat the BLAST search with the settings above. `python3 make.py` rebuilds the annotation table from the hit table.

## Files
- `README.md`: parameters and interpretation
- `annotation_table.csv`: best matches
- `JJCSF3N3014-Alignment-HitTable.csv`: BLAST hit table
- `make.py`: rebuilds the annotation table
- `blast_report.txt`: TO ADD (BLAST results page, Download All, Text)
