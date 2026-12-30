# Sequence handling

A Python script that reads a nucleotide FASTA file and reports the length,
GC content and base composition of each sequence.

## How to run
Needs Python 3.6 or newer. No extra libraries.

    python fasta_stats.py sequence.fasta -o output.txt

## Dataset
Enterobacteria phage lambda, complete genome (NCBI accession NC_001416.1):
https://www.ncbi.nlm.nih.gov/nuccore/NC_001416.1

## Decisions
- Files with several sequences are reported one by one.
- Lowercase bases are treated the same as uppercase.
- GC % is calculated over A, C, G, T and U only, so unknown bases such as N do not change it.
- Composition lists every character found, so unusual letters stay visible.
- Protein FASTA files are not supported, as GC content does not apply to them.
