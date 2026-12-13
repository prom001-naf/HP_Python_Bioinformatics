from pathlib import Path

from Bio import SeqIO

lab_dir = Path(__file__).resolve().parent
input_file = lab_dir / "data" / "ProteinFasta.fasta"
output_file = lab_dir / "output" / "filtered_proteins.fasta"
output_file.parent.mkdir(exist_ok=True)

# Read all records from the input FASTA file.
with open(input_file, "r") as fasta_file:
    records = list(SeqIO.parse(fasta_file, "fasta"))

# Print each record's ID, sequence, and length.
for record in records:
    print("ID:", record.id)
    print("Sequence:", record.seq)
    print("Length:", len(record.seq))
    print()

# Print the number of records.
print("Total records:", len(records))

# Print the first and last record, if the file contains any records.
if len(records) > 0:
    first_record = records[0]
    print("\nFirst record:")
    print("ID:", first_record.id)
    print("Sequence:", first_record.seq)
    print("Length:", len(first_record.seq))

    last_record = records[-1]
    print("\nLast record:")
    print("ID:", last_record.id)
    print("Sequence:", last_record.seq)
    print("Length:", len(last_record.seq))
else:
    print("The FASTA file has no records.")

# Add together the lengths of all sequences.
total_length = 0
for record in records:
    total_length = total_length + len(record.seq)
print("\nTotal sequence length:", total_length)

# Keep sequences longer than 10 amino acids and mark their IDs.
filtered_records = []
for record in records:
    if len(record.seq) > 10:
        record.id = record.id + "_filtered"
        record.name = record.id
        record.description = record.id
        filtered_records.append(record)

# Write the filtered records to a new FASTA file.
with open(output_file, "w") as output_file_handle:
    SeqIO.write(filtered_records, output_file_handle, "fasta")

print("Filtered records written to", output_file)
