import sys


def read_fasta(file_path):
    """
    Read a FASTA file and return a dictionary.

    Dictionary format:
    {
        "sequence_name": "ATGC...",
        "another_sequence": "ATGC..."
    }
    """
    sequences = {}
    current_name = None
    current_sequence = []

    with open(file_path, "r") as fasta_file:
        for line in fasta_file:
            line = line.strip()

            # Ignore empty lines
            if not line:
                continue

            # A header line starts with >
            if line.startswith(">"):
                # Save the previous sequence before starting a new one
                if current_name is not None:
                    sequences[current_name] = "".join(current_sequence)

                current_name = line[1:].strip()
                current_sequence = []

            else:
                # Add sequence lines belonging to the current header
                current_sequence.append(line.upper())

        # Save the final sequence
        if current_name is not None:
            sequences[current_name] = "".join(current_sequence)

    return sequences


def main():
    if len(sys.argv) != 2:
        print("Usage: python fasta_analyzer.py <fasta_file>")
        sys.exit(1)

    fasta_path = sys.argv[1]
    sequences = read_fasta(fasta_path)

    print(f"Number of sequences: {len(sequences)}")
    print("-" * 40)

    for name, sequence in sequences.items():
        print(f"Sequence name: {name}")
        print(f"Sequence length: {len(sequence)} bp")
        print("-" * 40)


if __name__ == "__main__":
    main()
