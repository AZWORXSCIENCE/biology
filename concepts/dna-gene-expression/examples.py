"""
AZWORXSCIENCE — biology.genetics.dna-gene-expression (v0.1.0)
Strictly educational, non-operational combinatorial and toy reading-frame illustrations.
Standard library only. Bounded short synthetic sequences (<= 60 nt); no sequence design or protocols.
"""

from __future__ import annotations

from typing import Dict, List

DNA_TO_RNA_TEMPLATE = {"A": "U", "T": "A", "C": "G", "G": "C"}

STANDARD_CODON_TABLE: Dict[str, str] = {
    "UUU": "Phe", "UUC": "Phe", "UUA": "Leu", "UUG": "Leu",
    "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
    "AUU": "Ile", "AUC": "Ile", "AUA": "Ile", "AUG": "Met",
    "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",
    "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser",
    "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
    "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
    "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
    "UAU": "Tyr", "UAC": "Tyr", "UAA": "STOP", "UAG": "STOP",
    "CAU": "His", "CAC": "His", "CAA": "Gln", "CAG": "Gln",
    "AAU": "Asn", "AAC": "Asn", "AAA": "Lys", "AAG": "Lys",
    "GAU": "Asp", "GAC": "Asp", "GAA": "Glu", "GAG": "Glu",
    "UGU": "Cys", "UGC": "Cys", "UGA": "STOP", "UGG": "Trp",
    "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg",
    "AGU": "Ser", "AGC": "Ser", "AGA": "Arg", "AGG": "Arg",
    "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly",
}

MAX_TOY_SEQ_LEN = 60


def minimum_codon_length(alphabet_size: int = 4, required_signals: int = 21) -> Dict[str, float | int]:
    """Compute minimum uniform codon length k_min = ceil(log_A(S_req)) and redundancy ratio."""
    if isinstance(alphabet_size, bool) or not isinstance(alphabet_size, int) or alphabet_size < 2:
        raise ValueError("alphabet_size must be an integer >= 2.")
    if isinstance(required_signals, bool) or not isinstance(required_signals, int) or required_signals < 1:
        raise ValueError("required_signals must be an integer >= 1.")
    k = 1
    while (alphabet_size ** k) < required_signals:
        k += 1
    total = alphabet_size ** k
    return {"k_min": k, "total_codons": total, "redundancy_ratio": total / required_signals}


def transcribe_toy_template(dna_3_to_5: str) -> str:
    """Transcribe a short synthetic 3'-to-5' DNA template into a 5'-to-3' RNA string."""
    if not isinstance(dna_3_to_5, str) or not dna_3_to_5.strip():
        raise ValueError("dna_3_to_5 must be a non-empty string.")
    seq = dna_3_to_5.strip().upper()
    if len(seq) > MAX_TOY_SEQ_LEN:
        raise ValueError(f"Educational toy sequences are bounded to <= {MAX_TOY_SEQ_LEN} nt.")
    invalid = sorted(set(seq) - set(DNA_TO_RNA_TEMPLATE.keys()))
    if invalid:
        raise ValueError(f"Invalid DNA bases: {invalid}. Allowed: A, T, C, G.")
    return "".join(DNA_TO_RNA_TEMPLATE[b] for b in seq)


def translate_toy_mrna(mrna_5_to_3: str) -> List[str]:
    """Translate a short synthetic 5'-to-3' mRNA from the first AUG until the first STOP codon."""
    if not isinstance(mrna_5_to_3, str) or not mrna_5_to_3.strip():
        raise ValueError("mrna_5_to_3 must be a non-empty string.")
    seq = mrna_5_to_3.strip().upper()
    if len(seq) > MAX_TOY_SEQ_LEN:
        raise ValueError(f"Educational toy sequences are bounded to <= {MAX_TOY_SEQ_LEN} nt.")
    invalid = sorted(set(seq) - {"A", "U", "C", "G"})
    if invalid:
        raise ValueError(f"Invalid RNA bases: {invalid}. Allowed: A, U, C, G.")
    start_idx = seq.find("AUG")
    if start_idx == -1:
        return []
    residues: List[str] = []
    for i in range(start_idx, len(seq) - 2, 3):
        aa = STANDARD_CODON_TABLE[seq[i : i + 3]]
        residues.append(aa)
        if aa == "STOP":
            break
    return residues


def binary_regulatory_states(n_genes: int) -> int:
    """Compute Omega_reg = 2^n for n independent binary on/off genes (1 <= n <= 50)."""
    if isinstance(n_genes, bool) or not isinstance(n_genes, int) or n_genes < 1 or n_genes > 50:
        raise ValueError("n_genes must be an integer between 1 and 50.")
    return 1 << n_genes


if __name__ == "__main__":
    print(minimum_codon_length(4, 21))
    mrna = transcribe_toy_template("TACCGAACTTTTATT")
    print(mrna, translate_toy_mrna(mrna), translate_toy_mrna("AUGAGCUUGAAAAUAA"))
    print("Omega(10):", binary_regulatory_states(10))
