import csv

# accessions picked from the BLAST hit table, with organism and description
best = {
    "NP_000509.1": ("Homo sapiens", "Haemoglobin beta"),
    "1A3N_B": ("Homo sapiens", "Haemoglobin beta (PDB structure)"),
    "1HBS_B": ("Homo sapiens", "Sickle-cell haemoglobin beta (PDB)"),
    "XP_018891709.1": ("Gorilla gorilla", "Haemoglobin beta (predicted)"),
    "XP_002822173.1": ("Pongo abelii", "Haemoglobin beta (predicted)"),
    "P02025.1": ("Hylobates lar", "Haemoglobin beta"),
    "P02032.1": ("Semnopithecus entellus", "Haemoglobin beta"),
    "XEF57200.1": ("TO CHECK", "TO CHECK"),
}

out = open("annotation_table.csv", "w", newline="")
writer = csv.writer(out)
writer.writerow(["accession", "organism", "description", "query_cover",
                 "identity", "e_value", "bit_score"])

for row in csv.reader(open("JJCSF3N3014-Alignment-HitTable.csv")):
    if row and row[1] in best:
        organism, description = best[row[1]]
        cover = round((int(row[7]) - int(row[6]) + 1) / 147 * 100, 1)
        writer.writerow([row[1], organism, description, cover,
                         row[2], row[10], row[11]])

out.close()
