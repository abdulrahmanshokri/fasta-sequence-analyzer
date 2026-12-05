import sys


VALID_DNA_BASES = {"A", "T", "G", "C", "N"}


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

            # FASTA headers start with >
            if line.startswith(">"):
                # Save the previous sequence
                if current_name is not None:
                    sequences[current_name] = "".join(current_sequence)

                current_name = line[1:].strip()
                current_sequence = []

            else:
                # A sequence must have a header before it
                if current_name is None:
                    raise ValueError(
                        "Invalid FASTA format: sequence found before a header."
                    )

                current_sequence.append(line.upper())

        # Save the final sequence
        if current_name is not None:
            sequences[current_name] = "".join(current_sequence)

    return sequences


def calculate_gc_content(sequence):
    """
    Calculate GC content as a percentage of the total sequence length.
    """
    if len(sequence) == 0:
        return 0.0

    gc_count = sequence.count("G") + sequence.count("C")
    return (gc_count / len(sequence)) * 100


def find_invalid_bases(sequence):
    """
    Return a sorted list of characters that are not valid DNA bases.
    """
    sequence_characters = set(sequence)
    invalid_bases = sequence_characters - VALID_DNA_BASES

    return sorted(invalid_bases)


def analyze_sequence(sequence):
    """
    Calculate basic statistics for one DNA sequence.
    """
    sequence_length = len(sequence)
    gc_content = calculate_gc_content(sequence)
    n_count = sequence.count("N")
    invalid_bases = find_invalid_bases(sequence)

    return {
        "length": sequence_length,
        "gc_content": gc_content,
        "n_count": n_count,
        "invalid_bases": invalid_bases,
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 fasta_analyzer.py <fasta_file>")
        sys.exit(1)

    fasta_path = sys.argv[1]

    try:
        sequences = read_fasta(fasta_path)

    except FileNotFoundError:
        print(f"Error: File not found: {fasta_path}")
        sys.exit(1)

    except PermissionError:
        print(f"Error: Permission denied: {fasta_path}")
        sys.exit(1)

    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)

    if not sequences:
        print("Error: No sequences were found in the FASTA file.")
        sys.exit(1)

    print()
    print("FASTA Sequence Analysis")
    print("=" * 50)
    print(f"Input file: {fasta_path}")
    print(f"Number of sequences: {len(sequences)}")
    print("=" * 50)

    for name, sequence in sequences.items():
        analysis = analyze_sequence(sequence)

        print(f"Sequence name: {name}")
        print(f"Length: {analysis['length']} bp")
        print(f"GC content: {analysis['gc_content']:.2f}%")
        print(f"Ambiguous bases (N): {analysis['n_count']}")

        if analysis["invalid_bases"]:
            invalid_text = ", ".join(analysis["invalid_bases"])
            print(f"Warning: Invalid bases detected: {invalid_text}")
        else:
            print("Sequence validation: Valid DNA sequence")

        print("-" * 50)


if __name__ == "__main__":
    main()
