# SeqIO from biopython is the module for reading and writing sequence files
# regardless of file format (fasta, genbank, fastq, embl...)

from Bio import SeqIO

# I got the genbank files by blasting the sequences and downloading the top 1000 hits
input_file = "28S_sequence.gb"
output_file = "28S_strains_found.gb"

# This list will hold the records that contain a strain ID
# Empty list
matching_records = []

# Parse the file record by record
for record in SeqIO.parse(input_file, "genbank"):
    # SeqIO.parse is the parsing method from biopython
    # uses the variable "input_file" as input
    # specifies type (genbank)
    strain_found = False
    # setting to false for the start of the loop
    
    # Check the features section for the strain tag
    for feature in record.features:
        # so each genbank record has a .features list
        # which is just the annotated regions (source, gene, CDS...)
        # it comes from the features table in the gb
        # this look goes through each feature
        # features is a list, but every feature.qualifiers is a dictionary
        if "strain" in feature.qualifiers:
            # every feature has a .qualifiers DICTIONARY
            # the raw file becomes dictionary keys
            # this line is checking is there is a key called strain
            strain_id = feature.qualifiers["strain"][0]
            # feature.qualifiers is the dictionary
            # dictionary indexing
            # qualifiers key, first string
            print(f"Found Strain: {strain_id} in Record: {record.id}")
            # strain_id is the variable that I made for the qualifiers dictionary
            # record.id is is from the outer loop
            
            # Keep this record
            matching_records.append(record)
            strain_found = True
            break  # Stop checking features for this record
            
    if not strain_found:
        print(f"Skipping Record: {record.id} (No strain found)")

# write all gathered records into a single new GenBank file
# Basically asking if the list is empty or not
if matching_records:
    # with open in write mode
    # output_file is a variable above
    # output_handle is the variable stored within this specific loop
    # ^what it refers to the output_file as
    # you don't touch the file itself directly
    # file handle
    with open(output_file, "w") as output_handle:
        # SeqIO.write takes 3 things. You need the filtered list, the file handle, and the format
        SeqIO.write(matching_records, output_handle, "genbank")
    print(f"\nSuccess! Saved {len(matching_records)} entries to {output_file}")
else:
    print("\nNo entries with strains were found. Output file not created.")


