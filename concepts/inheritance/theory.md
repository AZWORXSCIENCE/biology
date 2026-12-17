# Inheritance and Genetic Variation

**Concept ID:** `biology.genetics.inheritance` | **Version:** `0.1.0` | **Level:** Beginner | **Validation:** `L0`  
**Prerequisites:** `biology.genetics.dna-gene-expression`, `math.probability.discrete-intro`

## 1. Scientific Definition and Learning Objectives

**Inheritance** is the transmission of heritable genetic variants from parents to offspring across generations, producing structured patterns of **genetic variation** upon which environmental factors also act (`nhgri2026inheritance`, `openstax2018bio2e_ch12`). All computational illustrations use the fictional meadow plant *Lumiflora ficta* and neutral traits (petal glow `G`/`g` and leaf margin `R`/`r`), avoiding personalized human genetic predictions.

## 2. Alleles, Genotypes, Phenotypes, and Mendelian Laws

An **allele** is a DNA variant at a genomic **locus**. Diploid individuals carry two alleles per autosomal locus (**homozygous** `GG`/`gg` or **heterozygous** `Gg`); **genotype** denotes allelic constitution whereas **phenotype** denotes the observable trait shaped jointly by genotype and environment. From 19,959 F2 pea plants (*Pisum sativum*), Gregor Mendel established the **Law of Segregation** (alleles separate equally into gametes during meiosis) and the **Law of Independent Assortment** (unlinked loci assort independently) (`abbott2016mendel`, `openstax2018bio2e_ch12`).

## 3. Punnett Squares, Probability Rules, and Dominance Patterns

Applying discrete probability product ($P(A \cap B) = P(A)P(B)$) and sum ($P(A \cup B) = P(A) + P(B)$) rules to *Lumiflora ficta*:

| Cross / Mode (*Lumiflora ficta*) | Genotype Distribution | Phenotype Distribution | Ratio |
| --- | --- | --- | --- |
| Monohybrid complete dominance (`Gg x Gg`) | 1/4 GG, 1/2 Gg, 1/4 gg | 3/4 bright glow, 1/4 no glow | 3:1 |
| Monohybrid incomplete dominance (`Gg x Gg`) | 1/4 GG, 1/2 Gg, 1/4 gg | 1/4 bright glow, 1/2 dim intermediate, 1/4 no glow | 1:2:1 |
| Monohybrid codominance (`Gg x Gg`) | 1/4 GG, 1/2 Gg, 1/4 gg | 1/4 cyan spots, 1/2 cyan+amber spots, 1/4 amber spots | 1:2:1 |
| Dihybrid (`GgRr x GgRr`) | 9 genotypes | 9/16, 3/16, 3/16, 1/16 | 9:3:3:1 |
| Dihybrid testcross (`GgRr x ggrr`) | 1/4 each of 4 | 1/4 each of 4 | 1:1:1:1 |

For $n$ independently assorting heterozygous loci, F1 produces $2^n$ gamete types, $3^n$ F2 genotypes, and $2^n$ complete-dominance F2 phenotypes.

## 4. Polygenic Inheritance, Mutation, and Environmental Influences

Most quantitative traits are **polygenic**, reconciling discrete Mendelian loci with continuous variation (`visscher2019fisher`). For $n$ unlinked additive diploid loci ($2n$ haploid copies, probability $p$), total score $K$ follows $P(K=k)=\binom{2n}{k}p^k(1-p)^{2n-k}$ with $\mu=2np$ and $\sigma^2=2np(1-p)$ (for $n=3, p=0.5$: peak $P(K=3)=20/64=0.3125, \mu=3.0, \sigma^2=1.5$). Novel alleles originate via **mutations** (**germline** mutations are heritable; **somatic** mutations are not; `nhgri2026inheritance`), while **environment** modulates **multifactorial** phenotypes (e.g., soil aluminum availability altering hydrangea flower color).

## 5. Limitations of Mendelian Models and Common Misconceptions

Classical ratios fail under **genetic linkage** (modified by meiotic recombination), **epistasis** (`mackay2014epistasis`), and **incomplete penetrance / variable expressivity** (`cooper2013penetrance`). Dominant alleles are not necessarily common or advantageous, and a 1/4 Mendelian probability applies independently to each fertilization rather than guaranteeing 1 in 4 siblings.
