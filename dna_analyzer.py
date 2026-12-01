# dna_analyzer.py
# Project 1: DNA Sequence Analyzer
#
# A beginner-level tool that:
#   1. Accepts a DNA sequence from the user
#   2. Cleans the input (removes spaces, converts lowercase to uppercase)
#   3. Calculates the sequence length
#   4. Counts each nucleotide: A, T, G, C
#   5. Warns if the sequence contains characters other than A, T, G, C
#
# Concepts used: variables, strings, integers, floats, input(), print(),
# len(), .upper(), .replace(), .count(), and basic if/else.

print("=" * 45)
print("        DNA SEQUENCE ANALYZER")
print("=" * 45)

# Step 1: Get the DNA sequence from the user
raw_sequence = input("Enter a DNA sequence: ")

# Step 2: Clean the input
# .strip()      -> removes spaces/newlines at the start and end
# .replace()    -> removes spaces inside the sequence
# .upper()      -> converts "atgc" to "ATGC" so counting works correctly
dna_sequence = raw_sequence.strip().replace(" ", "").upper()

# Step 3: Check that the user actually entered something
if dna_sequence == "":
    print("Error: No sequence was entered. Please enter a DNA sequence such as ATGCGT.")
else:
    # Step 4: Calculate the sequence length
    sequence_length = len(dna_sequence)

    # Step 5: Count each nucleotide
    adenine_count = dna_sequence.count("A")
    thymine_count = dna_sequence.count("T")
    guanine_count = dna_sequence.count("G")
    cytosine_count = dna_sequence.count("C")

    # Step 6: Find characters that are not A, T, G or C
    valid_total = adenine_count + thymine_count + guanine_count + cytosine_count
    other_count = sequence_length - valid_total

    # Step 7: Display the results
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
