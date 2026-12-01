# dna_feature_calculator.py
# Project 2: DNA Sequence Feature Calculator
#
# A beginner-level tool that:
#   1. Accepts a DNA sequence and cleans it (lowercase, spaces, line breaks)
#   2. Validates it (only A, T, G, C are accepted)
#   3. Calculates length and nucleotide composition
#   4. Calculates GC content (%)
#   5. Finds the positions of selected DNA motifs
#   6. Prints an organised report
#
# Concepts used: strings, indexing, slicing, string methods, lists,
# dictionaries, if/else, for loops and functions.
#
# Note: This is a teaching tool for short sequences. It does not replace
# established bioinformatics software for real genome analysis.

VALID_NUCLEOTIDES = ["A", "T", "G", "C"]

# Selected motifs: name -> sequence
# These are standard textbook consensus sequences. Real biological sites
# often differ slightly from the consensus, so an exact match is only a
# simple first screen, not proof of a functional site.
MOTIFS = {
    "Start codon (ATG)": "ATG",
    "Stop codon (TAA)": "TAA",
    "Stop codon (TAG)": "TAG",
    "Stop codon (TGA)": "TGA",
    "Pribnow box / -10 consensus (TATAAT)": "TATAAT",
    "Shine-Dalgarno consensus (AGGAGG)": "AGGAGG",
    "EcoRI restriction site (GAATTC)": "GAATTC",
}


def clean_sequence(raw_sequence):
    """Remove whitespace and convert the sequence to uppercase."""
    cleaned = raw_sequence.replace(" ", "")
    cleaned = cleaned.replace("\n", "")
    cleaned = cleaned.replace("\t", "")
    cleaned = cleaned.replace("\r", "")
    return cleaned.upper()


def find_invalid_characters(dna_sequence):
    """Return a list of unique characters that are not A, T, G or C."""
    invalid_characters = []
    for nucleotide in dna_sequence:
        if nucleotide not in VALID_NUCLEOTIDES and nucleotide not in invalid_characters:
            invalid_characters.append(nucleotide)
    return invalid_characters


def count_nucleotides(dna_sequence):
    """Return a dictionary with the count of each nucleotide."""
    counts = {}
    for nucleotide in VALID_NUCLEOTIDES:
        counts[nucleotide] = dna_sequence.count(nucleotide)
    return counts


def calculate_gc_content(nucleotide_counts, sequence_length):
    """Return GC content as a percentage: (G + C) / length * 100."""
    gc_count = nucleotide_counts["G"] + nucleotide_counts["C"]
    return gc_count / sequence_length * 100


def find_motif_positions(dna_sequence, motif):
    """Return a list of 1-based start positions where the motif occurs.

    Overlapping matches are included (e.g. "AA" occurs at 1, 2, 3 in "AAAA").
    """
    positions = []
    motif_length = len(motif)
    for index in range(len(dna_sequence) - motif_length + 1):
        if dna_sequence[index:index + motif_length] == motif:
            positions.append(index + 1)  # +1 converts Python index to biological position
    return positions


def print_report(dna_sequence, nucleotide_counts, gc_content, motif_results):
    """Print all results in an organised format."""
    sequence_length = len(dna_sequence)
    print()
    print("=" * 55)
    print("            DNA SEQUENCE FEATURE REPORT")
    print("=" * 55)
    if sequence_length > 60:
        print("Sequence (first 60 bp):", dna_sequence[:60] + "...")
    else:
        print("Sequence:", dna_sequence)
    print("Length  :", sequence_length, "bp")

    print()
    print("Nucleotide composition")
    print("-" * 55)
    for nucleotide in VALID_NUCLEOTIDES:
        count = nucleotide_counts[nucleotide]
        percentage = count / sequence_length * 100
        print(f"  {nucleotide}: {count:>6}  ({percentage:5.1f}%)")

    print()
    print(f"GC content: {gc_content:.2f}%")

    print()
    print("Motif search (positions are 1-based)")
    print("-" * 55)
    for motif_name in motif_results:
        positions = motif_results[motif_name]
        if len(positions) == 0:
            print(f"  {motif_name}: not found")
        else:
            print(f"  {motif_name}: {len(positions)} found at {positions}")
    print("=" * 55)


def analyze_sequence(raw_sequence):
    """Clean, validate and analyse one sequence. Returns True on success."""
    dna_sequence = clean_sequence(raw_sequence)

    if dna_sequence == "":
        print("Error: The sequence is empty. Please enter a DNA sequence such as ATGCGT.")
        return False

    invalid_characters = find_invalid_characters(dna_sequence)
    if len(invalid_characters) > 0:
        print("Error: The sequence contains invalid character(s):", invalid_characters)
        print("Only A, T, G and C are allowed (lowercase is fine).")
        print("If your sequence contains N (unknown base), remove it or replace it first.")
        return False

    nucleotide_counts = count_nucleotides(dna_sequence)
    gc_content = calculate_gc_content(nucleotide_counts, len(dna_sequence))

    motif_results = {}
    for motif_name in MOTIFS:
        motif_results[motif_name] = find_motif_positions(dna_sequence, MOTIFS[motif_name])

    print_report(dna_sequence, nucleotide_counts, gc_content, motif_results)
    return True


def main():
    raw_sequence = input("Enter a DNA sequence: ")
    analyze_sequence(raw_sequence)


if __name__ == "__main__":
    main()
