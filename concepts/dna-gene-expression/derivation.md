# Combinatorial Bounds and Mechanistic Reasoning in Gene Expression

**Concept ID:** `biology.genetics.dna-gene-expression` | **Version:** `0.1.0`

## 1. Combinatorial Lower Bound for Minimum Codon Word Length
For an alphabet of size $A$ encoding $S_{\text{req}}$ distinct outputs via uniform length-$k$ words:
$$A^k \ge S_{\text{req}} \implies k_{\min} = \left\lceil \log_A(S_{\text{req}}) \right\rceil$$
For $A = 4$ and $S_{\text{req}} = 21$, $4^2 = 16 < 21 \le 64 = 4^3$, proving $k_{\min} = 3$ with redundancy ratio $64/21 \approx 3.0476$.

## 2. Mechanistic Reasoning for Complementary Pairing and Reading Frames
Antiparallel Watson–Crick pairing imposes a deterministic base-complement mapping from 3'-to-5' DNA template to 5'-to-3' RNA. Because ribosomes advance in fixed 3-nt steps from `AUG`, any insertion/deletion $m \not\equiv 0 \pmod{3}$ shifts all downstream codons (`crick1961geneticcode`).

## 3. Idealized Binary Regulatory State Count
Approximating $n$ independently regulated genes as binary OFF/ON switches yields $\Omega_{\text{reg}} = 2^n$ profiles ($2^{10} = 1024$). Real eukaryotic regulation is continuous, stochastic, and cooperative (`embl2026krebs`), so artificial closed-form differential equations are intentionally avoided at introductory level.
