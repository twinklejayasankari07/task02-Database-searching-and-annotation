# BLAST search: human haemoglobin beta (NP_000509.1)

## What I did
I searched the NCBI protein database with the human haemoglobin beta sequence (NP_000509.1, 147 aa) using blastp on the NCBI web site. I picked `nr` because it covers GenBank, PDB, Swiss-Prot and others, so I could compare many species and structures. Then I interpreted the hits and annotated the 10 best matches.

## Search parameters
| Setting | Value |
|---|---|
| Query | NP_000509.1, hemoglobin subunit beta [Homo sapiens], 147 aa |
| Program | blastp (NCBI web BLAST) |
| RID | JM0TCWA4016 |
| Database | nr (all non-redundant GenBank CDS translations + PDB + SwissProt + PIR + PRF, excluding environmental WGS samples) |
| Database posted | 17 Dec 2026 (455,552,084,132 letters, 1,212,227,759 sequences) |
| Expect threshold | 0.05 |
| Word size | 5 |
| Matrix | BLOSUM62 |
| Gap costs | existence 11, extension 1 |
| Filter | none (filter string F) |
| Composition-based statistics | 2 |
| Max target sequences (hitlist size) | 100 |

A screenshot of the Search Summary is in `search_summary.png`. The BLAST version is not shown in the downloaded report.

## Results
100 hits. Identity 86.47-100 %, bit score 287-301, E-value 1.02e-102 to 4.05e-97. 68 of the 100 hits are *Homo sapiens* and 54 are PDB structure chains.

## Interpretation
- **The query** is human haemoglobin beta (HBB), as the NP_000509.1 record states.
- **Top hits** are identical or near-identical copies of the same human protein. Examples are cloned synthetic constructs (AAX37051.1), PDB structures (1A3N_B) and sickle-cell haemoglobin (1HBS_B, 1 residue different).
- **Other species:** the next hits are other primates (gorilla 99.3 %, orangutan 98.6 %, gibbon 98.6 %, marmoset 96.6 %, rhesus macaque 94.6 %). Identity falls as the species get more distant from humans, as expected for orthologs. This is my reading of the numbers and names, and I did not build a phylogenetic tree to confirm it.
- **Paralogs:** none of the 100 hit descriptions mentions delta, gamma or epsilon globin. The list is full of near-identical beta globins, so related paralogs probably fall below the 100-hit cut-off.
- **Lowest hit:** XEF57200.1 (Hb Monza, 170 aa) matches all 147 query residues, but its alignment has 23 gaps, which is why identity is 86 % and not higher.
- **Homology:** E-values of 1e-97 or lower, with 86-100 % identity over the full query length, are very strong evidence of homology.

## Limitations
- Only 100 hits were requested, so more distant relatives are not shown.
- Many hits are duplicates of the same human protein (structures and clones), so 100 hits is not 100 species.
- Similarity suggests function but does not prove it. Names such as "predicted" come from automatic annotation.
- Percent identity is calculated by BLAST over the aligned region only.

## Files
| File | What it is |
|---|---|
| `JM0TCWA4016-Alignment-HitTable.csv` | BLAST hit table (100 hits, no header row) |
| `blast_report.txt` | Full BLAST text report |
| `search_summary.png` | Screenshot of the search parameters |
| `annotation_table.csv` | Annotation table of the 10 best matches |
| `make.py` | Script that builds the annotation table |

Hit table columns: query, subject accession, % identity, alignment length, mismatches, gap openings, query start, query end, subject start, subject end, E-value, bit score, % positives.

## How to repeat
1. Open NCBI BLAST, choose Protein BLAST, enter NP_000509.1, database `nr`, and run it with the settings above.
2. To rebuild the annotation table from the hit table, run `python3 make.py` in this folder.
