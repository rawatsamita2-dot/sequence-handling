"""Report length, GC content and base composition of sequences in a FASTA file."""
import argparse
import sys
from collections import Counter


def read_fasta(path):
    """Yield (name, sequence) for every record in the file."""
    name, parts = None, []
    with open(path, encoding="utf-8-sig") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if name is not None:
                    yield name, "".join(parts)
                name, parts = line[1:], []
            elif name is None:
                sys.exit("Error: not a FASTA file (first line must start with '>')")
            else:
                parts.append(line.upper())
    if name is not None:
        yield name, "".join(parts)


def describe(name, seq):
    """Return a text report for one nucleotide sequence."""
    counts = Counter(seq)
    gc = counts["G"] + counts["C"]
    # Only clear bases count towards GC %, so unknowns like N do not skew it
    known = gc + counts["A"] + counts["T"] + counts["U"]

    lines = [f"Sequence: {name}", f"Length: {len(seq)}"]
    lines.append(f"GC content: {100 * gc / known:.2f}%" if known else "GC content: NA")
    lines.append("Composition:")
    for base in sorted(counts):
        lines.append(f"  {base}: {counts[base]} ({100 * counts[base] / len(seq):.2f}%)")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fasta", help="input nucleotide FASTA file")
    parser.add_argument("-o", "--output", help="also save the report to this file")
    args = parser.parse_args()

    reports = [describe(name, seq) for name, seq in read_fasta(args.fasta)]
    if not reports:
        sys.exit("Error: no sequences found")

    text = f"Number of sequences: {len(reports)}\n\n" + "\n\n".join(reports)
    print(text)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as out:
            out.write(text + "\n")


if __name__ == "__main__":
    main()
