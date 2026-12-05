import csv
import os
import sys


VALID_DNA_BASES = {"A", "T", "G", "C", "N"}


def read_fasta(file_path):
    """
    Read a FASTA file and return a dictionary.

    Format:
    {
        "sequence_name": "ATGC...",
        "another_sequence": "ATGC..."
    }
    """
    sequences = {}
    current_name = None
    current_sequence = []

    with open(file_path, "r") as fasta_file:
        for line_number, line in enumerate(fasta_file, start=1):
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if current_name is not None:
                    sequences[current_name] = "".join(current_sequence)

                current_name = line[1:].strip()

                if not current_name:
                    raise ValueError(
                        f"Empty FASTA header at line {line_number}."
                    )

                if current_name in sequences:
                    raise ValueError(
                        f"Duplicate FASTA header: {current_name}"
                    )

                current_sequence = []

            else:
                if current_name is None:
                    raise ValueError(
                        "Invalid FASTA format: sequence found before a header."
                    )

                current_sequence.append(line.upper())

        if current_name is not None:
            sequences[current_name] = "".join(current_sequence)

    return sequences


def calculate_gc_content(sequence):
    """
    Calculate GC content as a percentage.
    N bases remain part of the total sequence length.
    """
    if not sequence:
        return 0.0

    gc_count = sequence.count("G") + sequence.count("C")
    return (gc_count / len(sequence)) * 100


def find_invalid_bases(sequence):
    """
    Return characters that are not A, T, G, C, or N.
    """
    return sorted(set(sequence) - VALID_DNA_BASES)


def reverse_complement(sequence):
    """
    Return the reverse complement of a DNA sequence.

    A complements T.
    G complements C.
    N remains N.
    Invalid characters are represented by ?.
    """
    complement_table = str.maketrans(
        {
            "A": "T",
            "T": "A",
            "G": "C",
            "C": "G",
            "N": "N",
        }
    )

    valid_sequence = "".join(
        base if base in VALID_DNA_BASES else "?"
        for base in sequence
    )

    return valid_sequence.translate(complement_table)[::-1]


def analyze_sequence(name, sequence):
    """
    Calculate statistics for one DNA sequence.
    """
    return {
        "name": name,
        "length": len(sequence),
        "gc_content": calculate_gc_content(sequence),
        "n_count": sequence.count("N"),
        "invalid_bases": find_invalid_bases(sequence),
        "reverse_complement": reverse_complement(sequence),
    }


def calculate_file_statistics(results):
    """
    Calculate statistics across all sequences.
    """
    lengths = [result["length"] for result in results]

    longest_sequence = max(
        results,
        key=lambda result: result["length"]
    )

    shortest_sequence = min(
        results,
        key=lambda result: result["length"]
    )

    return {
        "total_sequences": len(results),
        "total_bases": sum(lengths),
        "average_length": sum(lengths) / len(lengths),
        "longest_name": longest_sequence["name"],
        "longest_length": longest_sequence["length"],
        "shortest_name": shortest_sequence["name"],
        "shortest_length": shortest_sequence["length"],
    }


def write_csv(results, output_path):
    """
    Export sequence-level results to CSV.
    """
    output_directory = os.path.dirname(output_path)

    if output_directory:
        os.makedirs(output_directory, exist_ok=True)

    fieldnames = [
        "sequence_name",
        "length_bp",
        "gc_content_percent",
        "n_count",
        "invalid_bases",
        "reverse_complement",
    ]

    with open(output_path, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()

        for result in results:
            writer.writerow(
                {
                    "sequence_name": result["name"],
                    "length_bp": result["length"],
                    "gc_content_percent": (
                        f"{result['gc_content']:.2f}"
                    ),
                    "n_count": result["n_count"],
                    "invalid_bases": ",".join(
                        result["invalid_bases"]
                    ),
                    "reverse_complement": (
                        result["reverse_complement"]
                    ),
                }
            )


def print_sequence_results(results):
    """
    Print sequence-level analysis to the terminal.
    """
    print("\nSequence Statistics")
    print("=" * 60)

    for result in results:
        print(f"Sequence name: {result['name']}")
        print(f"Length: {result['length']} bp")
        print(
            f"GC content: "
            f"{result['gc_content']:.2f}%"
        )
        print(f"Ambiguous bases (N): {result['n_count']}")

        if result["invalid_bases"]:
            invalid_text = ", ".join(
                result["invalid_bases"]
            )
            print(
                f"Warning: Invalid bases detected: "
                f"{invalid_text}"
            )
        else:
            print("Sequence validation: Valid DNA sequence")

        print(
            f"Reverse complement: "
            f"{result['reverse_complement']}"
        )
        print("-" * 60)


def print_file_statistics(statistics):
    """
    Print file-level summary statistics.
    """
    print("\nFile Summary")
    print("=" * 60)
    print(
        f"Total sequences: "
        f"{statistics['total_sequences']}"
    )
    print(
        f"Total bases: "
        f"{statistics['total_bases']} bp"
    )
    print(
        f"Average sequence length: "
        f"{statistics['average_length']:.2f} bp"
    )
    print(
        f"Longest sequence: "
        f"{statistics['longest_name']} "
        f"({statistics['longest_length']} bp)"
    )
    print(
        f"Shortest sequence: "
        f"{statistics['shortest_name']} "
        f"({statistics['shortest_length']} bp)"
    )


def main():
    if len(sys.argv) not in {2, 3}:
        print(
            "Usage: python3 fasta_analyzer.py "
            "<fasta_file> [output_csv]"
        )
        sys.exit(1)

    fasta_path = sys.argv[1]

    if len(sys.argv) == 3:
        output_path = sys.argv[2]
    else:
        output_path = "results/sequence_summary.csv"

    try:
        sequences = read_fasta(fasta_path)

        if not sequences:
            raise ValueError(
                "No sequences were found in the FASTA file."
            )

        results = [
            analyze_sequence(name, sequence)
            for name, sequence in sequences.items()
        ]

        statistics = calculate_file_statistics(results)
        write_csv(results, output_path)

    except FileNotFoundError:
        print(f"Error: File not found: {fasta_path}")
        sys.exit(1)

    except PermissionError as error:
        print(f"Error: Permission denied: {error.filename}")
        sys.exit(1)

    except OSError as error:
        print(f"Error: Could not process file: {error}")
        sys.exit(1)

    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)

    print("\nFASTA Sequence Analyzer")
    print("=" * 60)
    print(f"Input file: {fasta_path}")

    print_sequence_results(results)
    print_file_statistics(statistics)

    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
