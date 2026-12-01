print("=" * 45)
print("        DNA SEQUENCE ANALYZER")
print("=" * 45)

raw_sequence = input("Enter a DNA sequence: ")

dna_sequence = raw_sequence.strip().replace(" ", "").upper()

if dna_sequence == "":
    print("Error: No sequence was entered. Please enter a DNA sequence such as ATGCGT.")

else:
    sequence_length = len(dna_sequence)

    adenine_count = dna_sequence.count("A")
    thymine_count = dna_sequence.count("T")
    guanine_count = dna_sequence.count("G")
    cytosine_count = dna_sequence.count("C")

    valid_total = adenine_count + thymine_count + guanine_count + cytosine_count
    other_count = sequence_length - valid_total

    print()
    print("Sequence      :", dna_sequence)
    print("Length        :", sequence_length, "bp")
    print("-" * 45)
    print("Adenine  (A)  :", adenine_count)
    print("Thymine  (T)  :", thymine_count)
    print("Guanine  (G)  :", guanine_count)
    print("Cytosine (C)  :", cytosine_count)
    print("-" * 45)

    if other_count > 0:
        print("Warning: The sequence contains", other_count,
              "character(s) that are not A, T, G or C.")
        print("Please check your input for typing mistakes.")
    else:
        print("All characters are valid DNA nucleotides.")
