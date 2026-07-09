# using SeqIO from biopython for .parse() again and .write()
from Bio import SeqIO

# define the input and output file names
input_fasta = "overlapping_strains_28s.fasta"
filtered_fasta = "filtered_strains_28s.fasta"

# set the length thresholds (in base pairs)
min_length = 500
max_length = 900

# create a list to hold sequences that pass the filter
passed_records = []

# parse and filter the sequences
for record in SeqIO.parse(input_fasta, "fasta"):
    sequence_length = len(record.seq)
    
    # check if the sequence falls within your size limits
    if min_length <= sequence_length <= max_length:
        passed_records.append(record)
    else:
        print(f"removed sequence {record.id}: length was {sequence_length} bp")

# save the valid records to a new FASTA file
with open(filtered_fasta, "w") as output_handle:
    SeqIO.write(passed_records, output_handle, "fasta")

print(f"\nfiltering complete")
print(f"total sequences kept: {len(passed_records)}")
