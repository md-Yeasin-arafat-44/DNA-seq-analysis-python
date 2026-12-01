DNA Sequence Analysis with Python

A collection of beginner-friendly Python tools for basic DNA sequence analysis and biological data exploration.

About the Project

This repository contains two Python-based tools developed to practice programming concepts through practical applications in biological research.

The projects focus on fundamental DNA sequence analysis, including nucleotide composition, GC content calculation, and DNA motif identification.

Projects

1. DNA Sequence Analyzer

A simple Python program that:

- Accepts a DNA sequence as input.
- Calculates sequence length.
- Counts individual nucleotides (A, T, G, C).
- Handles lowercase input and whitespace.
- Provides warnings for unexpected characters.

Run:
python dna_analyzer.py

2. DNA Sequence Feature Calculator

A Python program for basic DNA sequence feature analysis.

Features:

- DNA sequence length calculation.
- Nucleotide composition analysis.
- GC content calculation.
- Identification of selected DNA motifs.
- Motif position reporting.
- Input cleaning and validation.
- Organized analysis report.

Run:
python dna_feature_calculator.py

Requirements
- No external Python libraries required.

Repository Structure

dna-sequence-analysis-python/
│
├── README.md
├── dna_analyzer.py
└── dna_feature_calculator.py

Limitations

These tools are intended for educational purposes and basic analysis of short DNA sequences. Motif detection uses exact sequence matching and does not establish biological functionality. The tools do not replace established bioinformatics software for comprehensive genome analysis.
Developed as part of my learning journey in Python programming for biological research.


