# Scientific Evidence and Verification Record — DNA and Gene Expression

**Concept ID:** `biology.genetics.dna-gene-expression` | **Version:** `0.1.0` | **Validation Level:** `L0`

## 1. Research Methodology
Molecular genetics principles were synthesized from OpenStax *Biology 2e* (Chapters 14–16), NHGRI Talking Glossary, EMBL/EMBL-EBI gene regulation resources, and landmark primary literature (Watson & Crick 1953, Meselson & Stahl 1958, Crick et al. 1961, Crick 1970, Baltimore 1970).

## 2. Source-to-Claim Mapping
| Scientific Claim | Citation Key | Evidence Type |
| --- | --- | --- |
| Antiparallel DNA double helix and complementary base pairing | `watson1953dna`, `openstax2018bio2e_ch14` | Primary structural paper & textbook |
| Semiconservative DNA replication via 15N/14N density labeling | `meselson1958replication` | Landmark experimental paper |
| Triplet non-overlapping degenerate genetic code and reading-frame shifts | `crick1961geneticcode`, `openstax2018bio2e_ch15`, `nhgri2026glossary` | Primary paper, textbook & NHGRI glossary |
| Central dogma scope and reverse transcription as a special transfer | `crick1970centraldogma`, `baltimore1970reversetrans` | Landmark primary papers |
| Differential cell-type expression and multi-layer eukaryotic regulation | `openstax2018bio2e_ch16`, `emblebi2026expratlas`, `embl2026krebs` | Textbook & institutional research overviews |

## 3. Verification Actually Performed
- Analytical checks of codon bounds and binary regulatory state counts; execution of `examples.py` against all 9 cases in `test_cases.json` in local Python 3 sandbox.
- Local JSON syntax check performed; formal validation against remote `concept.schema.v1.1.0.json` remains pending CI.

## 4. Model Limitations, Unresolved Questions, and Governance
- Standard nuclear codon table omits minor mitochondrial/ciliate variants and RNA editing; enhancer grammar and uncharacterized lncRNA functions remain active research questions (`embl2026krebs`).
- Strictly educational and non-operational (zero genetic engineering or lab protocols). Validation `L0`, license `NOASSERTION`, human review deferred.
