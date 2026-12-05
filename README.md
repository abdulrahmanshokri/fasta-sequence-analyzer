**FASTA Sequence Analyzer**  
A command-line Python tool for performing basic analysis of DNA sequences stored in FASTA files.  
This project was developed as part of my practical bioinformatics portfolio to apply Python and Linux command-line skills to biological sequence data.  
**Features**  
- Reads single-line and multi-line FASTA sequences  
- Calculates sequence length and GC content  
- Counts ambiguous bases represented by N  
- Detects invalid DNA characters  
- Generates the reverse complement of each sequence  
- Identifies the longest and shortest sequences  
- Calculates total bases and average sequence length  
- Exports sequence-level results to CSV  
- Handles missing files and invalid FASTA formatting  
**Technologies**  
- Python 3  
- Linux command line  
- Git and GitHub  
- Python standard library: csv, os, and sys  
No external Python packages are required.  
**Project Structure**  
fasta-sequence-analyzer/  
 ├── data/  
 │   └── example_sequences.fasta  
 ├── results/  
 │   └── sequence_summary.csv  
 ├── screenshots/  
 │   └── terminal_output.png  
 ├── fasta_analyzer.py  
 ├── requirements.txt  
 ├── LICENSE  
 └── README.md  
   
**Installation**  
Clone the repository:  
git clone https://github.com/abdulrahmanshokri/fasta-sequence-analyzer.git  
   
Move into the project directory:  
cd fasta-sequence-analyzer  
   
Check the Python version:  
python3 --version  
   
Python 3.8 or later is recommended.  
**Usage**  
Analyze the included example FASTA file:  
python3 fasta_analyzer.py data/example_sequences.fasta  
   
By default, the results are saved to:  
results/sequence_summary.csv  
   
To specify a different CSV output file:  
python3 fasta_analyzer.py data/example_sequences.fasta results/custom_analysis.csv  
   
**Example Input**  
>human_gene_fragment  
 ATGCGTACGTAGCTAGCTAGCGGCGGATCGATCGATCGTACGATCG  
   
 >mouse_gene_fragment  
 ATGCCCATTAAGCGCGCGTTATATATGGCCGATCGATCGTAGCTA  
   
 >bacterial_sequence  
 ATGAAACCCGGGTTTAAACCCGGGNNNTTTGGGCCCAAATAG  
   
**Example Output**  
Run the analyzer to generate sequence-level statistics and a file summary:  
FASTA Sequence Analyzer  
============================================================  
Input file: data/example_sequences.fasta  
   
Sequence Statistics  
============================================================  
Sequence name: human_gene_fragment  
Length: 46 bp  
GC content: 56.52%  
Ambiguous bases (N): 0  
Sequence validation: Valid DNA sequence  
Reverse complement: CGATCGTACGATCGATCGATCCGCCGCTAGCTAGCTACGTACGCAT  
------------------------------------------------------------  
Sequence name: mouse_gene_fragment  
Length: 45 bp  
GC content: 48.89%  
Ambiguous bases (N): 0  
Sequence validation: Valid DNA sequence  
Reverse complement: TAGCTACGATCGATCGGCCATATATAACGCGCGCTTAATGGGCAT  
------------------------------------------------------------  
Sequence name: bacterial_sequence  
Length: 42 bp  
GC content: 47.62%  
Ambiguous bases (N): 3  
Sequence validation: Valid DNA sequence  
Reverse complement: CTATTTGGGCCCAAANNNCCCGGGTTTAAACCCGGGTTTCAT  
------------------------------------------------------------  
Sequence name: short_sequence  
Length: 12 bp  
GC content: 50.00%  
Ambiguous bases (N): 0  
Sequence validation: Valid DNA sequence  
Reverse complement: GCATGCATGCAT  
------------------------------------------------------------  
   
File Summary  
============================================================  
Total sequences: 4  
Total bases: 145 bp  
Average sequence length: 36.25 bp  
Longest sequence: human_gene_fragment (46 bp)  
Shortest sequence: short_sequence (12 bp)  
   
Results saved to: results/sequence_summary.csv  
   
The exact values depend on the sequences in the input FASTA file.  
**Screenshot**  
**CSV Output**  
The generated CSV file contains:  
| | |  
|-|-|  
| **Column** | **Description** |   
| sequence_name | FASTA sequence identifier |   
| length_bp | Sequence length in base pairs |   
| gc_content_percent | Percentage of G and C bases |   
| n_count | Number of ambiguous N bases |   
| invalid_bases | Non-standard DNA characters |   
| reverse_complement | Reverse complement of the sequence |   
   
**DNA Sequence Validation**  
The analyzer accepts:  
A, T, G, C, N  
   
N is treated as an ambiguous but valid nucleotide. Other characters are reported in the invalid_bases field.  
**Error Handling**  
The program reports errors for:  
- Missing input files  
- Permission problems  
- Empty FASTA files  
- Sequence data before the first FASTA header  
- Empty FASTA headers  
- Duplicate sequence identifiers  
**Limitations**  
- The current version analyzes DNA sequences only.  
- RNA and protein sequences are not currently supported.  
- GC-content calculation includes N bases in the total length.  
- All sequences are loaded into memory, so the program is intended for small and medium-sized FASTA files.  
**Future Improvements**  
- Add automated tests using pytest  
- Support RNA sequences  
- Support compressed .fasta.gz files  
- Add command-line arguments using argparse  
- Plot sequence-length and GC-content distributions  
- Package the program as an installable command-line tool  
**Author**  
**Abdulrahman Ibrahim**  
Zoology graduate and Pre-Master student in Genetics and Genetic Engineering, developing practical skills in bioinformatics, Python, Linux, and biological data analysis.  
GitHub: [https://github.com/abdulrahmanshokri](https://github.com/abdulrahmanshokri "https://github.com/abdulrahmanshokri")  
**License**  
This project is available under the MIT License.  
