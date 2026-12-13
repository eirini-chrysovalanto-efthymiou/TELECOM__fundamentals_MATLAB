"""Tests for the BioSeq Toolkit. Run with: python3 test_bioseq.py"""
import bioseq


def test_gc_content():
    assert bioseq.gc_content("GGCC") == 100.0
    assert bioseq.gc_content("ATAT") == 0.0
    assert bioseq.gc_content("ATGC") == 50.0
    # N bases are ignored in the denominator
    assert bioseq.gc_content("GCNN") == 100.0


def test_reverse_complement():
    assert bioseq.reverse_complement("ATGC") == "GCAT"
    assert bioseq.reverse_complement("AAAA") == "TTTT"
    # reverse complement applied twice returns the original
    seq = "ATGGCTAGCAAATAA"
    assert bioseq.reverse_complement(bioseq.reverse_complement(seq)) == seq


def test_transcribe():
    assert bioseq.transcribe("ATGC") == "AUGC"


def test_translate():
    # ATG=M, GCT=A, TAA=stop
    assert bioseq.translate("ATGGCTTAA") == "MA*"
    assert bioseq.translate("ATGGCTTAA", stop_at_stop=True) == "MA"


def test_validate():
    assert bioseq.validate("ACGTN") == "ACGTN"
    try:
        bioseq.validate("ACGTX")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for invalid base")


def test_find_orfs():
    # A clean ORF: ATG + 3 codons + stop -> protein of length 4
    seq = "AAATGGCTAGCAAATAAGG"  # contains ATG GCT AGC AAA TAA
    orfs = bioseq.find_orfs(seq, min_len=3)
    assert any(o.protein.startswith("M") for o in orfs)
    longest = max(orfs, key=lambda o: len(o.protein))
    assert longest.protein == "MASK"


def test_kmer_counts():
    counts = bioseq.kmer_counts("AAAA", 2)
    assert counts["AA"] == 3


def _run():
    passed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"  ok  {name}")
            passed += 1
    print(f"\n{passed} tests passed.")


if __name__ == "__main__":
    _run()
