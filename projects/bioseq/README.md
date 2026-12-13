# BioSeq Toolkit

A small, dependency-free **DNA sequence analysis** tool written in pure Python
(standard library only — nothing to install). Point it at a FASTA file and it
reports, for every sequence:

- **length** and **GC content** (unknown `N` bases ignored in the ratio)
- **reverse complement**
- **transcription** to mRNA
- **translation** to protein, using the standard genetic code
- **open reading frames (ORFs)** across all six reading frames (both strands)
- the most common **k-mers**

I built it to practise the kind of sequence handling that a Dry Lab /
bioinformatics workflow relies on, and to have a clean, tested reference I can
read and extend. The demo sequences are synthetic.

## Run it

```bash
python3 bioseq.py demo.fasta
python3 bioseq.py demo.fasta --kmer 3 --min-orf 30
```

## Example output

```
> synthetic_gene_1  (720 bp)
  GC content      : 43.3%
  protein (frame1): MASKGEELFTGVVPILVELDGDVNGHKFSVSGEGEGDATY...
  ORFs (>= 20 aa) : 5
      + frame 1  0-720  239 aa  MASKGEELFTGVVPILVELDGDVN...
  top 3-mers      : GGT:28, AAA:27, AAC:24, TGA:23, GAA:23
```

The longest ORF in the first demo sequence is a 239-amino-acid protein — the
sequence is a synthetic coding region for a well-known fluorescent protein,
chosen so the toolkit has a realistic, recognisable target to work on.

## Tests

```bash
python3 test_bioseq.py
```

Seven unit tests cover GC content, reverse complement, transcription,
translation (including stop codons), input validation, ORF finding, and k-mer
counting.

## How it works

| Function | What it does |
| --- | --- |
| `read_fasta(path)` | parses a FASTA file into `{header: sequence}` |
| `validate(seq)` | rejects sequences with bases outside `A C G T N` |
| `gc_content(seq)` | GC percentage, ignoring `N` |
| `reverse_complement(seq)` | reverse complement on the opposite strand |
| `transcribe(dna)` | DNA coding strand → mRNA |
| `translate(seq)` | codon-by-codon translation to protein |
| `find_orfs(seq, min_len)` | ATG…stop ORFs on all six frames, longest first |
| `kmer_counts(seq, k)` | frequency of every length-`k` substring |

Educational project. The genetic code table is the standard code; the demo data
is synthetic and is there to demonstrate the workflow, not real experimental
results.
