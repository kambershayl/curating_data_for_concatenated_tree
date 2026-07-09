# I mainly want SeqIO for .parse() and .write()
# I'm using two main data types from the file
# the features, which are a list
# the feature.qualifiers, which are a dictionary
# feature.qualifiers is each individual's features qualifiers
from Bio import SeqIO

# define input file names
file_18s = "18S_sequence.gb"
file_28s = "28S_sequence.gb"

# define the output file names
output_18s = "overlapping_strains_18s.gb"
output_28s = "overlapping_strains_28S.gb"

# dictionaries to map. strain_name -> sequence_record
# used a dictionary because I'm checking if the strain exists in both files
# setting up empty dictionaries
records_18s = {}
records_28s = {}

# read 18S file and store records by strain name
# SeqIO.parse() is the biopython method for parsing genbank files
# I used it in the strain_id_find.py script too
# It takes an input file and then the file format
for record in SeqIO.parse(file_18s, "genbank"):
    # record.features is a feature of the record file handler
    # a list of deature objects (source, gene, rRNA...)
    # the loop goes through each of its features at a time
    for feature in record.features:
        # checking whether "strain" exists as a key in the feature's .qualifiers dictionary
        if "strain" in feature.qualifiers:
            # if strain name is true, it pulls the strain value out
            # added [0] to extract the text string from the biopython list
            # I pulled only the first string out of the list and it seems to work
            strain_name = feature.qualifiers["strain"][0]
            # this line is writing the value into the dictionary
            # records_18S is an empty dictionary
            # strain_name is the variable I set above, it is the key name I'm creating
            # record is a loop variable. I created it when I started the loop
            records_18s[strain_name] = record
            break

# read 28S file and store records by strain name
# identical loop to 18S
for record in SeqIO.parse(file_28s, "genbank"):
    for feature in record.features:
        if "strain" in feature.qualifiers:
            strain_name = feature.qualifiers["strain"][0]
            records_28s[strain_name] = record
            break

# find the overlapping strain IDs using sets
# .keys() just returns keys
# set() converts into a set
# .intersection() is a set method. Returns a new set only with elements in both
overlapping_strains = set(records_18s.keys()).intersection(set(records_28s.keys()))

# gather the sequence records that match the overlap
# creating two empty lists
final_18s_records = []
final_28s_records = []

# sorted() converts the overlapping_strains set into an ordered list
for strain in sorted(overlapping_strains):
    # appending the strains found in the sorted list 
    # but I'm using the dictionary I made beforehand to do it
    # using the string as a key to fetch the full SeqRecord object that was stored there earlier
    # records_18s[strain_name] = record
    final_18s_records.append(records_18s[strain])
    final_28s_records.append(records_28s[strain])

# write the matching entries out to the new GenBank documents
# basically asking if the overlapping strains set is empty or not
if overlapping_strains:
    # out1 is the file handle
    # output_18S is defined earlier as a variable
    # w for write
    # SeqIO.write() is a biopython method
    # you give it your list, the file handle, and the file format
    with open(output_18s, "w") as out1:
        SeqIO.write(final_18s_records, out1, "genbank")
        
    with open(output_28s, "w") as out2:
        SeqIO.write(final_28s_records, out2, "genbank")
        
    print(f"saved {len(overlapping_strains)} overlapping entries to:")
    print(f" - {output_18s}")
    print(f" - {output_28s}")
else:
    print("No overlapping strain IDs found. No files were created.")
