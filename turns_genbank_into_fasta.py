# importing SeqIO, but this time using it for the .convert() method
from Bio import SeqIO

# convert the 18S file
# takes 4 inputs: the genbank file you want to convert, its format, the fasta file you want to make, its format
# you can clearly adjust this to work for different formats
SeqIO.convert("overlapping_strains_18s.gb", "genbank", "overlapping_strains_18s.fasta", "fasta")
print("Converted 18S to FASTA format.")

# convert the 28S file
SeqIO.convert("overlapping_strains_28S.gb", "genbank", "overlapping_strains_28S.fasta", "fasta")
print("Converted 28S to FASTA format.")
