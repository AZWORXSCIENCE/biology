# Pewarisan Sifat dan Variasi Genetik

**ID Konsep:** `biology.genetics.inheritance` | **Versi Sumber Inggris:** `0.1.0` | **Tingkat:** Pemula | **Validasi:** `L0`  
**Prasyarat:** `biology.genetics.dna-gene-expression`, `math.probability.discrete-intro`

## 1. Definisi Ilmiah dan Tujuan Pembelajaran

**Pewarisan sifat** adalah perpindahan variasi genetik dari induk ke keturunan antar generasi. Seluruh contoh komputasi memakai tumbuhan fiktif *Lumiflora ficta* (sifat netral pendaran kelopak `G`/`g` dan tepi daun `R`/`r`) tanpa prediksi genetik personal manusia.

## 2. Hukum Mendel, Peluang Pewarisan, dan Pola Dominansi

**Alel** adalah variasi DNA pada suatu **lokus**; individu diploid dapat **homozigot** (`GG`, `gg`) atau **heterozigot** (`Gg`). **Genotipe** menyatakan susunan alel, sedangkan **fenotipe** menyatakan sifat teramati hasil interaksi genotipe dan lingkungan. **Hukum Segregasi** dan **Hukum Pemilahan Bebas** Mendel mengikuti kaidah perkalian dan penjumlahan peluang: `Gg x Gg` menghasilkan rasio fenotipe **3:1** (dominansi penuh) atau **1:2:1** (dominansi tak penuh dan kodominansi), `GgRr x GgRr` menghasilkan **9:3:3:1**, dan uji silang `GgRr x ggrr` menghasilkan **1:1:1:1**.

## 3. Pewarisan Poligenik, Mutasi, Lingkungan, dan Keterbatasan Model

Sifat **poligenik** menggabungkan banyak lokus sehingga membentuk distribusi kontinu; model aditif ideal dengan $n$ lokus diploid bebas mengikuti distribusi binomial $P(K=k)=\binom{2n}{k}p^k(1-p)^{2n-k}$ ($\mu=2np, \sigma^2=2np(1-p)$). **Mutasi garis benih** (*germline*) dapat diwariskan sedangkan **mutasi somatik** tidak, dan faktor lingkungan membentuk sifat **multifaktorial**. Model Mendel klasik terbatas oleh **tautan genetik**, **epistasis**, dan **penetransi tak penuh**; alel dominan juga tidak selalu paling umum di populasi.
