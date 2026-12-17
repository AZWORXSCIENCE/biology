# Mission 07 — Biology batch research readiness

Founder-approved draft-only scope under [Decision 0004](https://github.com/AZWORXSCIENCE/science/blob/6a3fed786834901d25ef646458331cd5377fcde4/decisions/0004-fundamental-sciences-draft-activation.md); merged Core pinned at [Core 1.1.0](https://github.com/AZWORXSCIENCE/core/tree/e4df870760fdefb39745a0663983d85fba404466). The owner supplied the six-concept Gemini research handoff. Only scoped integration of those concepts, structural/computational validation and safe bounded educational models are authorized. All records remain L0 / NOASSERTION. No new Deep Research, release, license grant or independent scientific certification. Material PRs require separate owner merge approval.

| Planned concept ID | English | Indonesian | Prerequisites |
|---|---|---|---|
| biology.cell.cell-structure | Cell structure and organization | Struktur dan organisasi sel | chemistry.fundamentals.chemical-bonding |
| biology.cell.membrane-transport | Cell membranes and transport | Membran dan transport sel | biology.cell.cell-structure; chemistry.quantitative.solution-concentration |
| biology.metabolism.biomolecules-energy | Biomolecules and metabolism | Biomolekul dan metabolisme | biology.cell.cell-structure; chemistry.fundamentals.chemical-bonding; physics.mechanics.energy-conservation |
| biology.genetics.dna-gene-expression | DNA and gene expression | DNA dan ekspresi gen | biology.cell.cell-structure; biology.metabolism.biomolecules-energy |
| biology.genetics.inheritance | Inheritance and genetic variation | Pewarisan dan variasi genetik | biology.genetics.dna-gene-expression; math.probability.discrete-intro |
| biology.evolution.natural-selection | Evolution and natural selection | Evolusi dan seleksi alam | biology.genetics.inheritance |

Historical five-domain research preparation preserved below; owner has provided the research handoff. Use the pinned [Core 1.1.0](https://github.com/AZWORXSCIENCE/core/tree/e4df870760fdefb39745a0663983d85fba404466) for schema validation and keep all packages L0 / NOASSERTION.

- [Unified prompt](https://github.com/AZWORXSCIENCE/science/blob/82a77f3ac3baf70677a04e3f9ccb8ba47d58cde8/proposals/mission-07-fundamentals-gemini-prompt.md)
- [Inventory](https://github.com/AZWORXSCIENCE/science/blob/82a77f3ac3baf70677a04e3f9ccb8ba47d58cde8/proposals/mission-07-fundamentals-inventory.json)
- [Batch plan](https://github.com/AZWORXSCIENCE/science/blob/82a77f3ac3baf70677a04e3f9ccb8ba47d58cde8/proposals/mission-07-fundamentals-batch.md)

Next: scoped candidate implementation PR, structure/numerical tests and separate owner merge approval. No release or validation promotion.
