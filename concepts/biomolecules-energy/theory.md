# Biomolecules and Metabolism

**Concept ID:** `biology.metabolism.biomolecules-energy` | **Version:** `0.1.0` | **Level:** Beginner | **Validation:** `L0`  
**Prerequisites:** `biology.cell.cell-structure`, `chemistry.fundamentals.chemical-bonding` (pending integration), `physics.mechanics.energy-conservation`

## 1. Scientific Definition and Learning Objectives

**Metabolism** is the integrated network of enzyme-catalyzed chemical reactions through which living cells acquire, transform, and expend matter and energy to sustain biological order (`openstax2018bio2e_ch6`). Metabolic chemistry operates on four major classes of carbon-based **biomolecules**—carbohydrates, lipids, proteins, and nucleic acids—assembled by **dehydration (condensation) reactions** and dismantled by **hydrolysis reactions** (`openstax2018bio2e_ch3`). All explanations here remain strictly conceptual and theoretical, with zero wet-laboratory or experimental optimization procedures.

Upon completing this concept, learners will be able to:

1. Connect the chemical structures of carbohydrates, lipids, proteins, and nucleic acids to their cellular functions.
2. Explain enzyme catalysis via transition-state stabilization and activation-energy reduction without shifting reaction equilibrium.
3. Apply the first and second laws of thermodynamics, Gibbs free energy, and ATP energy coupling to catabolic and anabolic pathways.
4. Summarize cellular respiration and photosynthesis conceptually as complementary redox and chemiosmotic energy-transfer systems.
5. Evaluate the assumptions and limitations of standard-state bioenergetics, idealized Michaelis–Menten kinetics, and simplified metabolic schematics.

## 2. The Four Classes of Biological Macromolecules

| Biomolecule Class | Primary Building Blocks | Key Covalent Linkages | Core Biological Roles & Structural Nuances |
| --- | --- | --- | --- |
| Carbohydrates | Monosaccharides (e.g., glucose C6H12O6) | Glycosidic bonds (alpha vs. beta) | Energy supply and storage (starch, glycogen via alpha linkages) vs. structural polymers (cellulose via beta 1-4, chitin) |
| Lipids | Fatty acids, glycerol/sphingosine, fused steroid rings | Ester linkages (non-polymer class) | Hydrophobic energy reserves (triacylglycerols), membrane bilayers (phospholipids), fluidity buffering and hormones (cholesterol/steroids) |
| Proteins | 20 canonical amino acids | Peptide bonds | Catalysis (enzymes), transport, cytoskeletal structure, signaling, motility; 4 hierarchical structural levels |
| Nucleic acids | Nucleotides (pentose, phosphate, base) | Phosphodiester bonds | Hereditary information storage (DNA) and expression/catalysis/regulation (mRNA, rRNA, tRNA, miRNA) |

Structure dictates biological function across every class (`openstax2018bio2e_ch3`). Reversing a single stereochemical orientation in glucose linkages transforms digestible helical starch (alpha 1-4 and alpha 1-6 bonds) into rigid unbranched plant-wall cellulose (beta 1-4 bonds). Unlike carbohydrates, proteins, and nucleic acids, **lipids** are grouped by nonpolar hydrophobicity rather than repeating monomer polymerization. **Proteins** fold across four levels (`emblebi2026protein`): **primary**, **secondary** (alpha-helices and beta-sheets), **tertiary**, and **quaternary**; many also require post-translational modifications or contain functional intrinsically disordered regions.

## 3. Thermodynamics, Catabolism vs. Anabolism, and ATP Coupling

Living cells are **open thermodynamic systems** obeying the **first law** (conservation of energy) and **second law** (entropy of the universe increases in every transformation) of thermodynamics (`openstax2018bio2e_ch6`). **Catabolic pathways** are generally **exergonic** ($\Delta G < 0$), whereas **anabolic pathways** are **endergonic** ($\Delta G > 0$). **ATP** couples these pathways via exergonic hydrolysis ($\Delta G^{\circ\prime} = -30.5\text{ kJ/mol}$ at pH 7.0, 298.15 K, `rosing1972atp`):

$$\Delta G = \Delta G^{\circ\prime} + R T \ln\left(\frac{[\text{ADP}][\text{P}_i]}{[\text{ATP}]\,c^\circ}\right)$$

For synthetic cellular concentrations ($[\text{ATP}] = 5\text{ mM}, [\text{ADP}] = 0.5\text{ mM}, [\text{P}_i] = 5\text{ mM}, T = 310.15\text{ K}$, `bipm2019si`), $\Delta G \approx -50.10\text{ kJ/mol}$. Via **energy coupling** ($\Delta G_{\text{net}} = \Delta G_{\text{target}} + n \Delta G_{\text{driver}}$), standard glucose phosphorylation ($+13.8\text{ kJ/mol}$) with 1 ATP gives $-16.7\text{ kJ/mol}$, whereas $+40.0\text{ kJ/mol}$ requires $n = 2$ ($-21.0\text{ kJ/mol}$).

## 4. Enzymes and Conceptual Pathways of Respiration and Photosynthesis

**Enzymes** stabilize transition states and lower activation energy without being consumed or altering $\Delta G$ (`openstax2018bio2e_ch6`). Under idealized single-substrate steady-state conditions (`johnson2011michaelis`), initial velocity follows the **Michaelis–Menten equation**:

$$v = \frac{V_{\max}[S]}{K_m + [S]}$$

At $[S] = K_m$, $v = V_{\max}/2$; reaching 90 percent of $V_{\max}$ requires $[S] = 9 K_m$.

* **Cellular Respiration (Conceptual):** Glycolysis (cytosol), pyruvate oxidation, and the citric acid cycle (matrix) reduce NAD+ to NADH and FAD to FADH2; the inner-membrane electron transport chain passes electrons to O2 while pumping H+ ions, and **chemiosmotic** proton return through **ATP synthase** phosphorylates ADP (`mitchell1961chemiosmotic`, `openstax2018bio2e_ch7`). Fixed integer ATP yields per glucose are intentionally avoided because proton leak and shuttles vary.
* **Photosynthesis (Conceptual):** Chloroplast light-dependent reactions generate ATP and NADPH (splitting H2O and releasing O2), powering light-independent carbon fixation reducing CO2 into organic sugars.

## 5. Common Misconceptions, Assumptions, and Model Limitations

ATP does not store energy inside an explosive "high-energy bond"—release stems from the greater stability of hydrated ADP + Pi products relative to ATP + H2O. Enzymes cannot make endergonic steps spontaneous without coupling, and low internal cellular entropy obeys the second law by exporting heat. Simplified models omit Mg2+ chelation, local pH shifts, cooperativity, allosteric regulation, and branched metabolic networks (`rosing1972atp`, `johnson2011michaelis`).
