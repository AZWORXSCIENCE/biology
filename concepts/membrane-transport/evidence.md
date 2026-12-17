# Scientific Evidence and Verification Record — Cell Membranes and Transport

**Concept ID:** `biology.cell.membrane-transport` | **Version:** `0.1.0` | **Validation Level:** `L0`

## 1. Research Methodology
Membrane structure, selective permeability, passive/active/bulk transport mechanisms, and simplified transport thermodynamics were synthesized from OpenStax *Biology 2e* (Chapter 5), Singer and Nicolson's 1972 *Science* paper, Nicolson's 2013 modern update, NCBI Bookshelf (*The Cell*), and exact 2019 SI physical constants from the BIPM SI Brochure.

## 2. Source-to-Claim Mapping
| Scientific Claim | Citation Key | Evidence Type |
| --- | --- | --- |
| Phospholipid bilayer, selective permeability, passive, active, and bulk transport | `openstax2018bio2e_ch5`, `cooper2000cell` | Authoritative open textbooks |
| Original fluid mosaic model of membrane structure | `singer1972fluidmosaic` | Landmark peer-reviewed primary paper |
| Crowded membrane domains, lipid rafts, and cytoskeletal constraints | `nicolson2013fluidmosaic` | Peer-reviewed model update |
| Exact 2019 SI defining values of molar gas constant R and Faraday constant F | `bipm2019si` | Primary metrology standard |

## 3. Verification Actually Performed
- Analytical dimensional verification of Fick's membrane flux, van 't Hoff osmotic pressure, and electrochemical transport Delta G.
- Automated execution of `examples.py` against all 8 cases in `test_cases.json` in local Python 3 sandbox (logged in `RESEARCH_SUMMARY.md`).
- Local JSON syntax check performed; formal validation against remote `concept.schema.v1.1.0.json` remains pending CI.

## 4. Model Limitations, Assumptions, and Unresolved Questions
- Idealized equations omit saturable carrier kinetics, non-ideal ionic activity coefficients, membrane curvature stress, and Staverman reflection coefficients (< 1).
- Unresolved biophysical research questions include the exact spatiotemporal lifetimes and signaling roles of nanoscale lipid domains in live cells (`nicolson2013fluidmosaic`).

## 5. AI Assistance Disclosure and Governance Status
- Prepared with AI research assistance for AZWORXSCIENCE Mission 07 (Biology).
- Prerequisite `chemistry.quantitative.solution-concentration` is preserved as pending Chemistry repository integration.
- Validation remains `L0`; license remains `NOASSERTION`; independent human review is deferred.
