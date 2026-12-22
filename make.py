import csv

# accession: (organism, protein name from the BLAST report, comment)
best = {
    "NP_000509.1": ("Homo sapiens", "Hemoglobin subunit beta (RefSeq)", "The query itself"),
    "AAX37051.1": ("synthetic construct", "Hemoglobin beta, partial", "Cloned copy of human HBB, identical sequence"),
    "1A3N_B": ("Homo sapiens", "Hemoglobin beta chain, deoxy (PDB)", "Same human protein as a 3D structure"),
    "1HBS_B": ("Homo sapiens", "Hemoglobin S beta chain (PDB)", "Sickle-cell variant, 1 residue differs"),
    "XP_018891709.1": ("Gorilla gorilla gorilla", "Hemoglobin subunit beta", "Likely ortholog, 1 residue differs"),
    "XP_002822173.1": ("Pongo abelii", "Hemoglobin subunit beta", "Likely ortholog (orangutan)"),
    "P02025.1": ("Hylobates lar", "Hemoglobin subunit beta (Swiss-Prot)", "Likely ortholog (gibbon)"),
    "XP_002754937.1": ("Callithrix jacchus", "Hemoglobin subunit beta", "Likely ortholog (New World monkey)"),
    "NP_001157900.1": ("Macaca mulatta", "Hemoglobin subunit beta", "Likely ortholog (rhesus macaque)"),
    "XEF57200.1": ("Homo sapiens", "Hb Monza protein", "Human variant, 170 aa, 23 extra residues"),
}

out = open("annotation_table.csv", "w", newline="")
writer = csv.writer(out)
writer.writerow(["accession", "organism", "protein", "query_cover", "identity",
                 "e_value", "bit_score", "interpretation"])

for row in csv.reader(open("JM0TCWA4016-Alignment-HitTable.csv")):
    if row and row[1] in best:
        organism, protein, comment = best[row[1]]
        cover = round((int(row[7]) - int(row[6]) + 1) / 147 * 100, 1)
        writer.writerow([row[1], organism, protein, cover, row[2],
                         row[10], row[11], comment])

out.close()
