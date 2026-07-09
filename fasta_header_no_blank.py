# define your input and output files
input_file = "final_matching_28s.fasta"
output_file = "no_spaces_28s.fasta"

# open the files to read and write
with open(input_file, "r") as infile, open(output_file, "w") as outfile:
    for line in infile:
        # check if the line is a fasta header line
        if line.startswith(">"):
            # replace spaces with underscores and write it out
            cleaned_header = line.replace(" ", "_")
            outfile.write(cleaned_header)
        else:
            # leave the sequence lines completely untouched
            outfile.write(line)

print(f"cleaned file saved to {output_file}")
