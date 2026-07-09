from Bio import SeqIO

file_18s = "filtered_strains_18S.fasta"
file_28s = "filtered_strains_28S.fasta"

output_18s = "final_matching_18s.fasta"
output_28s = "final_matching_28s.fasta"

def find_strain_name(description_text):
    """Helper function to find the word following 'strain' in the text."""
    words = description_text.split()
    for i in range(len(words)):
        # check for 'strain' or 'strain='
        if "strain" in words[i].lower():
            # if the next word exists, return it as the strain name
            if i + 1 < len(words):
                return words[i+1].strip()
    return None

# collect strain names found in each file
strains_18s = []
strains_28s = []

for record in SeqIO.parse(file_18s, "fasta"):
    strain = find_strain_name(record.description)
    if strain:
        strains_18s.append(strain)

for record in SeqIO.parse(file_28s, "fasta"):
    strain = find_strain_name(record.description)
    if strain:
        strains_28s.append(strain)

# filter sequences by matching the extracted strain name
final_18s_records = []
final_28s_records = []

for record in SeqIO.parse(file_18s, "fasta"):
    strain = find_strain_name(record.description)
    if strain and (strain in strains_28s):
        final_18s_records.append(record)

for record in SeqIO.parse(file_28s, "fasta"):
    strain = find_strain_name(record.description)
    if strain and (strain in strains_18s):
        final_28s_records.append(record)

# save the matching files
with open(output_18s, "w") as out1:
    SeqIO.write(final_18s_records, out1, "fasta")

with open(output_28s, "w") as out2:
    SeqIO.write(final_28s_records, out2, "fasta")

print(f"Done! Extracted strain tokens like '{find_strain_name(final_18s_records[0].description) if final_18s_records else 'None'}'")
print(f"Saved {len(final_18s_records)} perfectly matching strains to your final files.")

