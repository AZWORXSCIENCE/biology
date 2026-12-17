# Scientific Evidence and Verification Record — Inheritance and Genetic Variation

**Concept ID:** `biology.genetics.inheritance` | **Version:** `0.1.0` | **Validation Level:** `L0`

## 1. Research Methodology
Synthesized from OpenStax *Biology 2e* (Chapter 12), Abbott & Fairbanks (2016) translation of Mendel, NHGRI glossary entries, and peer-reviewed reviews on polygenic traits, epistasis, and reduced penetrance.

## 2. Source-to-Claim Mapping
| Scientific Claim | Citation Key | Evidence Type |
| --- | --- | --- |
| Mendel's laws of segregation and independent assortment | `abbott2016mendel`, `openstax2018bio2e_ch12` | Primary translation & authoritative textbook |
| Allele, phenotype, mutation, and polygenic trait definitions | `nhgri2026inheritance` | National research institute glossary |
| Polygenic reconciliation of Mendelian loci with continuous variation | `visscher2019fisher` | Peer-reviewed genetics perspective |
| Epistasis and incomplete penetrance limits | `mackay2014epistasis`, `cooper2013penetrance` | Peer-reviewed reviews |

## 3. Verification, Limitations, and Governance
- Executed `examples.py` against all 8 cases in `test_cases.json` in local Python 3 sandbox; local JSON check passed; remote schema CI pending.
- Uses fictional *Lumiflora ficta* exclusively; no personalized human genetic predictions. Validation `L0`, license `NOASSERTION`, human review deferred.
