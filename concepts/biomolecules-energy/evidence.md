# Scientific Evidence and Verification Record — Biomolecules and Metabolism

**Concept ID:** `biology.metabolism.biomolecules-energy` | **Version:** `0.1.0` | **Validation Level:** `L0`

## 1. Research Methodology
Macromolecular chemistry, biological thermodynamics, ATP coupling, Michaelis–Menten enzyme kinetics, and conceptual respiration/photosynthesis pathways were compiled from OpenStax *Biology 2e* (Chapters 3, 6, and 7), EMBL-EBI protein structure documentation, BIPM SI defining constants, and primary peer-reviewed bioenergetics papers.

## 2. Source-to-Claim Mapping
| Scientific Claim | Citation Key | Evidence Type |
| --- | --- | --- |
| Four biomolecule classes, covalent linkages, and protein folding hierarchy | `openstax2018bio2e_ch3`, `emblebi2026protein` | Open textbook & EMBL-EBI training resource |
| Laws of thermodynamics in open biological systems and conceptual catalysis | `openstax2018bio2e_ch6`, `openstax2018bio2e_ch7` | Authoritative open textbook |
| Biochemical standard free energy of ATP hydrolysis and Mg2+/pH dependence | `rosing1972atp` | Peer-reviewed biochemical measurement |
| Hyperbolic Michaelis–Menten enzyme kinetics and historical basis | `johnson2011michaelis` | Peer-reviewed translation & kinetic reanalysis |
| Chemiosmotic coupling of proton gradients to ATP synthesis | `mitchell1961chemiosmotic` | Landmark peer-reviewed primary paper |
| Exact 2019 SI molar gas constant R | `bipm2019si` | Primary metrology standard |

## 3. Verification Actually Performed
- Analytical verification of non-standard ATP hydrolysis Delta G, stoichiometric energy coupling, and Michaelis–Menten saturation points.
- Execution of `examples.py` against all 9 cases in `test_cases.json` in local Python 3 sandbox (logged in `RESEARCH_SUMMARY.md`).
- Local JSON syntax check performed; formal validation against remote `concept.schema.v1.1.0.json` remains pending CI.

## 4. Model Limitations, Assumptions, and Unresolved Questions
- Standard-state bioenergetics neglects variable intracellular Mg2+ chelation, ionic strength, and local pH microdomains.
- Unresolved research questions include systems-level flux control across crowded metabolic microenvironments and intrinsically disordered protein dynamics.

## 5. AI Assistance Disclosure and Governance Status
- Prepared with AI research assistance for AZWORXSCIENCE Mission 07 (Biology).
- Strictly theoretical and conceptual; zero wet-lab procedures or experimental optimization instructions.
- Validation remains `L0`; license remains `NOASSERTION`; independent human review is deferred.
