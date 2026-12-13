#!/usr/bin/env python3
"""BioSeq Toolkit — a small, dependency-free DNA sequence analysis tool.

Pure Python standard library (no installs). It reads FASTA files and reports,
for each sequence: length, GC content, reverse complement, the transcribed RNA,
the translated protein, the open reading frames (ORFs) across all six frames,
and the most common k-mers.

Usage:
    python3 bioseq.py demo.fasta
    python3 bioseq.py demo.fasta --kmer 3 --min-orf 30

The tool is educational, written to practise the kind of sequence handling a
Dry Lab / bioinformatics workflow relies on. The demo sequences are synthetic.
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from dataclasses import dataclass

# Standard genetic code (DNA codons -> amino acid; '*' marks a stop codon).
CODON_TABLE = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
    "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
    "TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
    "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
    "CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}
COMPLEMENT = {"A": "T", "T": "A", "G": "C", "C": "G", "N": "N"}
VALID = set("ACGTN")


def read_fasta(path: str) -> dict[str, str]:
    """Parse a FASTA file into an ordered {header: sequence} mapping."""
    records: dict[str, str] = {}
    header = None
    chunks: list[str] = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    records[header] = "".join(chunks)
                header = line[1:].split()[0] if len(line) > 1 else "seq"
                chunks = []
            else:
                chunks.append(line.upper())
    if header is not None:
        records[header] = "".join(chunks)
    return records


def validate(seq: str) -> str:
    """Return the sequence if every base is valid; raise ValueError otherwise."""
    bad = set(seq) - VALID
    if bad:
        raise ValueError(f"invalid bases: {', '.join(sorted(bad))}")
    return seq


def gc_content(seq: str) -> float:
    """GC content as a percentage, ignoring unknown (N) bases."""
    known = [b for b in seq if b in "ACGT"]
    if not known:
        return 0.0
    gc = sum(1 for b in known if b in "GC")
    return 100.0 * gc / len(known)


def reverse_complement(seq: str) -> str:
    return "".join(COMPLEMENT[b] for b in reversed(seq))


def transcribe(dna: str) -> str:
    """DNA -> mRNA (template read is assumed already given as coding strand)."""
    return dna.replace("T", "U")


def translate(seq: str, stop_at_stop: bool = False) -> str:
    """Translate a coding sequence frame into a protein string."""
    protein = []
    for i in range(0, len(seq) - 2, 3):
        aa = CODON_TABLE.get(seq[i:i + 3], "X")
        if aa == "*" and stop_at_stop:
            break
        protein.append(aa)
    return "".join(protein)


@dataclass
class ORF:
    strand: str   # '+' or '-'
    frame: int    # 0, 1 or 2
    start: int    # 0-based start on the analysed strand
    end: int      # exclusive end (includes the stop codon)
    protein: str  # translated protein, without the stop


def _orfs_on_strand(seq: str, strand: str, min_len: int) -> list[ORF]:
    found: list[ORF] = []
    n = len(seq)
    for frame in range(3):
        i = frame
        while i < n - 2:
            if seq[i:i + 3] == "ATG":
                j = i
                while j < n - 2:
                    codon = seq[j:j + 3]
                    if CODON_TABLE.get(codon) == "*":
                        aa = translate(seq[i:j])
                        if len(aa) >= min_len:
                            found.append(ORF(strand, frame, i, j + 3, aa))
                        i = j + 3
                        break
                    j += 3
                else:
                    i += 3
            else:
                i += 3
    return found


def find_orfs(seq: str, min_len: int = 10) -> list[ORF]:
    """Find ORFs (ATG ... stop) on all six reading frames.

    min_len is the minimum protein length (in amino acids, stop excluded).
    """
    orfs = _orfs_on_strand(seq, "+", min_len)
    orfs += _orfs_on_strand(reverse_complement(seq), "-", min_len)
    orfs.sort(key=lambda o: len(o.protein), reverse=True)
    return orfs


def kmer_counts(seq: str, k: int = 3) -> Counter:
    return Counter(seq[i:i + k] for i in range(len(seq) - k + 1))


def summarise(name: str, seq: str, k: int, min_orf: int) -> str:
    lines = [f"> {name}  ({len(seq)} bp)"]
    lines.append(f"  GC content      : {gc_content(seq):.1f}%")
    rc = reverse_complement(seq)
    lines.append(f"  reverse comp.   : {rc[:40]}{'...' if len(rc) > 40 else ''}")
    rna = transcribe(seq)
    lines.append(f"  mRNA            : {rna[:40]}{'...' if len(rna) > 40 else ''}")
    prot = translate(seq, stop_at_stop=True)
    lines.append(f"  protein (frame1): {prot[:40]}{'...' if len(prot) > 40 else ''}")
    orfs = find_orfs(seq, min_orf)
    lines.append(f"  ORFs (>= {min_orf} aa) : {len(orfs)}")
    for o in orfs[:3]:
        lines.append(
            f"      {o.strand} frame {o.frame + 1}  {o.start}-{o.end}  "
            f"{len(o.protein)} aa  {o.protein[:24]}{'...' if len(o.protein) > 24 else ''}"
        )
    top = kmer_counts(seq, k).most_common(5)
    lines.append(f"  top {k}-mers      : " + ", ".join(f"{m}:{c}" for m, c in top))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="BioSeq Toolkit — DNA sequence analysis")
    ap.add_argument("fasta", help="path to a FASTA file")
    ap.add_argument("--kmer", type=int, default=3, help="k-mer size (default 3)")
    ap.add_argument("--min-orf", type=int, default=20,
                    help="minimum ORF length in amino acids (default 20)")
    args = ap.parse_args(argv)

    records = read_fasta(args.fasta)
    if not records:
        print("No sequences found.", file=sys.stderr)
        return 1
    print(f"BioSeq Toolkit — {len(records)} sequence(s) from {args.fasta}\n")
    for name, seq in records.items():
        try:
            validate(seq)
        except ValueError as exc:
            print(f"> {name}: skipped ({exc})\n")
            continue
        print(summarise(name, seq, args.kmer, args.min_orf))
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
