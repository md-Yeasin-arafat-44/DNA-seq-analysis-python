VALID_NUCLEOTIDES = ["A", "T", "G", "C"]

MOTIFS = {
    "Start codon (ATG)": "ATG",
    "Stop codon (TAA)": "TAA",
    "Stop codon (TAG)": "TAG",
    "Stop codon (TGA)": "TGA",
    "Pribnow box (TATAAT)": "TATAAT",
    "Shine-Dalgarno (AGGAGG)": "AGGAGG",
    "EcoRI restriction site (GAATTC)": "GAATTC"
}


def clean_sequence(raw_sequence):
    cleaned = raw_sequence.replace(" ", "")
    cleaned = cleaned.replace("\n", "")
    cleaned = cleaned.replace("\t", "")
    cleaned = cleaned.replace("\r", "")
    return cleaned.upper()


def find_invalid_characters(dna_sequence):
    invalid_characters = []

    for nucleotide in dna_sequence:
        if nucleotide not in VALID_NUCLEOTIDES and nucleotide not in invalid_characters:
            invalid_characters.append(nucleotide)

    return invalid_characters


def count_nucleotides(dna_sequence):
    counts = {}

    for nucleotide in VALID_NUCLEOTIDES:
        counts[nucleotide] = dna_sequence.count(nucleotide)

    return counts


def calculate_gc_content(nucleotide_counts, sequence_length):
    gc_count = nucleotide_counts["G"] + nucleotide_counts["C"]
    return gc_count / sequence_length * 100


def find_motif_positions(dna_sequence, motif):
    positions = []
    motif_length = len(motif)

    for index in range(len(dna_sequence) - motif_length + 1):
        if dna_sequence[index:index + motif_length] == motif:
            positions.append(index + 1)

    return positions


def print_report(dna_sequence, nucleotide_counts, gc_content, motif_results):
    sequence_length = len(dna_sequence)

    print()
    print("=" * 55)
    print("          DNA SEQUENCE FEATURE REPORT")
    print("=" * 55)

    if sequence_length > 60:
        print("Sequence:", dna_sequence[:60] + "...")
    else:
        print("Sequence:", dna_sequence)

    print("Length:", sequence_length, "bp")

    print()
    print("Nucleotide Composition")
    print("-" * 55)

    for nucleotide in VALID_NUCLEOTIDES:
        count = nucleotide_counts[nucleotide]
        percentage = count / sequence_length * 100
        print(f"{nucleotide}: {count} ({percentage:.1f}%)")

    print()
    print(f"GC Content: {gc_content:.2f}%")

    print()
    print("Motif Search")
    print("-" * 55)

    for motif_name in motif_results:
        positions = motif_results[motif_name]

        if len(positions) == 0:
            print(motif_name, ": Not found")
        else:
            print(f"{motif_name}: {len(positions)} found at {positions}")

    print("=" * 55)


def analyze_sequence(raw_sequence):
    dna_sequence = clean_sequence(raw_sequence)

    if dna_sequence == "":
        print("Error: Empty DNA sequence.")
        return False

    invalid_characters = find_invalid_characters(dna_sequence)

    if len(invalid_characters) > 0:
        print("Error: Invalid characters:", invalid_characters)
        print("Only A, T, G and C are allowed.")
        return False

    nucleotide_counts = count_nucleotides(dna_sequence)

    gc_content = calculate_gc_content(
        nucleotide_counts,
        len(dna_sequence)
    )

    motif_results = {}

    for motif_name in MOTIFS:
        motif_results[motif_name] = find_motif_positions(
            dna_sequence,
            MOTIFS[motif_name]
        )

    print_report(
        dna_sequence,
        nucleotide_counts,
        gc_content,
        motif_results
    )

    return True


def main():
    raw_sequence = input("Enter a DNA sequence: ")
    analyze_sequence(raw_sequence)


if __name__ == "__main__":
    main()
