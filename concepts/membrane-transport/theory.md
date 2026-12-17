# Cell Membranes and Transport

**Concept ID:** `biology.cell.membrane-transport` | **Version:** `0.1.0` | **Level:** Beginner | **Validation:** `L0`  
**Prerequisites:** `biology.cell.cell-structure`, `chemistry.quantitative.solution-concentration` (pending integration)

## 1. Scientific Definition and Learning Objectives

The **plasma membrane** is a dynamic, selectively permeable molecular boundary—roughly 5 to 10 nm thick—that encloses the cytoplasm, separates intracellular chemistry from the extracellular medium, and regulates solute, water, ion, and macromolecule exchange (`openstax2018bio2e_ch5`). Because life depends on maintaining internal ion and metabolite concentrations far from external equilibrium, membrane transport couples physical diffusion gradients with specialized transport proteins and cellular metabolic energy.

Upon completing this concept, learners will be able to:

1. Explain how amphipathic phospholipids self-assemble into a bilayer and describe the updated **fluid mosaic model** of membrane architecture.
2. Classify membrane proteins (integral, peripheral, channels, carriers, pumps) and explain the chemical basis of **selective permeability**.
3. Differentiate **passive transport** (simple diffusion, facilitated diffusion, osmosis), **active transport** (primary and secondary), and **bulk vesicular transport** (endocytosis and exocytosis).
4. Quantify simplified membrane transport using Fick's permeability flux, ideal van 't Hoff osmotic pressure, and electrochemical Gibbs free-energy change.
5. Identify key biophysical assumptions and limitations of simplified linear transport and fluid-mosaic diagrams.

## 2. Phospholipid Bilayer, Fluid Mosaic Model, and Membrane Proteins

Membrane architecture arises spontaneously from the **amphipathic** chemistry of **phospholipids**: each molecule pairs a polar, **hydrophilic** phosphate-containing head group with two nonpolar, **hydrophobic** fatty-acid tails (`openstax2018bio2e_ch5`). In aqueous media, hydrophobic exclusion drives phospholipids to form a **bilayer** with hydrophilic heads facing intracellular and extracellular water and hydrophobic tails sequestered in the core.

In 1972, S. J. Singer and G. L. Nicolson proposed the **fluid mosaic model**, describing biological membranes as two-dimensional fluid matrices of oriented lipids embedded with globular proteins (`singer1972fluidmosaic`). Membrane **fluidity** depends on temperature, fatty-acid tail saturation (cis double bonds introduce kinks that prevent tight packing), and **cholesterol**, which acts as a bidirectional fluidity buffer—preventing tight crystallization at low temperatures while restraining excessive motion at high temperatures (`openstax2018bio2e_ch5`). Modern updates (`nicolson2013fluidmosaic`) emphasize that real membranes are crowded and spatially organized into asymmetric leaflets, cholesterol-enriched microdomains (**lipid rafts**), protein complexes, and cytoskeletal fences that restrict free lateral diffusion.

**Membrane proteins** carry out most specialized transport and signaling functions (`openstax2018bio2e_ch5`): **integral (transmembrane) proteins** span the hydrophobic core as **channel proteins** (ion channels, **aquaporins**), **carrier proteins**, and **active pumps**; **peripheral proteins** associate with polar surfaces or integral proteins; and **glycoproteins and glycolipids** expose outward-facing carbohydrates for cell recognition.

## 3. Selective Permeability, Passive Transport, and Osmosis

The hydrophobic bilayer interior confers **selective permeability**: small nonpolar gases (O2, CO2) cross directly by **simple diffusion**, whereas ions (Na+, K+, Ca2+, Cl-) and large polar molecules (glucose, amino acids) require protein pathways (`openstax2018bio2e_ch5`).

| Transport Mode | Energy Source | Gradient Direction | Membrane Protein Required? | Representative Cargo |
| --- | --- | --- | --- | --- |
| Simple diffusion | Thermal motion (passive) | Down concentration gradient | No | O2, CO2, small nonpolar lipids |
| Facilitated diffusion | Thermal motion (passive) | Down concentration / electrochemical gradient | Yes (channel or carrier) | Glucose (GLUT carriers), K+ channels, H2O (aquaporins) |
| Osmosis | Water potential gradient (passive) | Low to high non-penetrating solute | Bilayer (slow) / Aquaporins (fast) | Water (H2O) |
| Primary active transport | Direct ATP hydrolysis | Against electrochemical gradient | Yes (ATPase pump) | Na+/K+ pump (3 Na+ out, 2 K+ in per ATP) |
| Secondary active transport | Preexisting ion gradient (indirect ATP) | Cargo up gradient; driver ion down gradient | Yes (symporter / antiporter) | Na+-glucose symporter |
| Bulk transport (endo-/exocytosis) | ATP + cytoskeletal remodeling | Independent of small-solute gradients | Vesicle coat & fusion complexes | Proteins, particles, secreted hormones |

**Osmosis** is the passive net diffusion of water across a selectively permeable membrane toward higher non-penetrating solute concentration (**tonicity**): in **hypotonic** solutions, animal cells may lyse while plant cells build **turgor pressure**; in **isotonic** solutions, net water flux is zero; in **hypertonic** solutions, animal cells shrivel and plant cells undergo **plasmolysis** (`openstax2018bio2e_ch5`).

## 4. Active Transport, Bulk Transport, and Quantitative Models

**Primary active transport** hydrolyzes ATP directly to move solutes against **electrochemical gradients**, while **secondary active transport** harvests stored ion gradients via **symporters** or **antiporters**. Large cargo crosses via ATP-dependent **endocytosis** (phagocytosis, pinocytosis, receptor-mediated endocytosis) and **exocytosis** (`openstax2018bio2e_ch5`). Using exact 2019 SI constants $R = 8.314462618\text{ J mol}^{-1}\text{K}^{-1}$ and $F = 96485.33212\text{ C mol}^{-1}$ (`bipm2019si`):

1. **Membrane Fick's First Law:** $J = P(C_{\text{out}} - C_{\text{in}})$. For $P = 1.0 \times 10^{-6}\text{ m/s}$, $C_{\text{out}} = 10.0\text{ mol/m}^3$, and $C_{\text{in}} = 2.0\text{ mol/m}^3$, $J = 8.0 \times 10^{-6}\text{ mol/(m}^2\cdot\text{s)}$.
2. **van 't Hoff Ideal Osmotic Pressure:** $\Pi = i M R T$. For $i = 1, M = 300\text{ mol/m}^3\text{ (0.30 mol/L)}, T = 310.15\text{ K}$, $\Pi \approx 773.62\text{ kPa}$.
3. **Electrochemical Free Energy of Transport:** $\Delta G_{\text{transport}} = R T \ln(C_{\text{in}}/C_{\text{out}}) + z F \Delta\psi$. Accumulating an uncharged solute ($z=0$) tenfold inside at $310.15\text{ K}$ costs $+5.938\text{ kJ/mol}$ (active), whereas a monovalent cation ($z=+1$) across $\Delta\psi = -0.070\text{ V}$ yields $\Delta G_{\text{transport}} \approx -0.816\text{ kJ/mol}$ (spontaneous inward).

## 5. Common Misconceptions, Assumptions, and Model Limitations

Students often confuse **osmolarity** (total dissolved solute particles) with **tonicity** (effect of non-penetrating solutes on cell volume), or assume molecular motion stops at equilibrium rather than balancing to zero net flux. Linear Fick flux fails for saturable carriers, van 't Hoff breaks down in concentrated or leaky membranes ($\sigma < 1$), and real plasma membranes are crowded and spatially heterogeneous (`nicolson2013fluidmosaic`).
