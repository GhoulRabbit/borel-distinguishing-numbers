# Borel distinguishing numbers and the cost of forgetting edge labels

Zirun Nie · Qiuzhen College, Tsinghua University · 14 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/borel-distinguishing-numbers/) · [TeX source](paper.tex)

## Finite and Borel distinguishing numbers

Can a Borel graph have finite distinguishing number and uncountable Borel distinguishing number?

Yes. Theorem 1.1 answers the missing-case problem of Onur Bilge and Burak Kaya, Section 6, page 10. The locally countable Fσ graph has D = 2 and D_B = 2^ℵ₀. All components are isomorphic, vertex-transitive and of diameter two. They are the classes of eventual equality. Every countable Baire measurable labeling admits a nonidentity symmetry, yet for each Borel probability measure two Borel colors suffice on an invariant conull set. For locally finite graphs, countable D implies countable D_B.

What is the Borel distinguishing number of a free shift graph? On a single countable group (the free product of the countable Boolean group and the free group of countably infinite rank), four markings give n, n+1, ℵ₀ and the continuum for the same free n-shift, each with D = 2. The four markings may all be chosen with component diameter two.

For any countably infinite sofic group with finite Cayley root stabilizer, the answer is n for a trivial stabilizer and n+1 otherwise. For the standard rank-r free group with d = 2r and r ≥ 2, the lower bound is max(n+1, ceil(n d! / d^(d/2))) and the upper bound is (2r²−1) 2^(r−1) r! (n+1). In particular, log(D_B/n) = r log r + O(r) uniformly over n ≥ 2. The exact value for the two-generator free group is open.

## 普通区分数与 Borel 区分数

是否存在普通区分数有限而 Borel 区分数不可数的图？

存在。Bilge 与 Kaya 第 6 节提出的缺口可由普通区分数为 2、Borel 区分数为连续统的局部可数 Fσ 图实现。连通关系为最终相等，分量两两同构、顶点传递、直径为 2。给定任意 Borel 概率测度，在一个不变的满测度集上两种 Borel 颜色就够。对于同一个可数群的自由 n 元移位，四组生成元可分别给出 n、n+1、可数无穷和连续统四个值。标准二生成元自由群的界为 ⌈3n/2⌉ 到 28(n+1)，精确值仍开放。

## Relation to earlier work

Bilge and Kaya isolated the missing separation and asked for the Borel distinguishing numbers of shift graphs. Chen and Zou proved finiteness for finite generating sets over finite alphabets, an amenable lower bound, and the exact answer for standard grids. We use their rooted name criterion. Our finite-model estimate counts the directional information erased when passing from permutations to an undirected graph.

[Bilge–Kaya §6](https://arxiv.org/pdf/2508.08201v3#page=10) · [Chen–Zou, Theorems 1.2–1.4](https://arxiv.org/pdf/2609.15003v1#page=2) · [Chen–Zou, Proposition 3.1](https://arxiv.org/pdf/2609.15003v1#page=4) · [Bowen on sofic entropy](https://arxiv.org/abs/0804.3582) · [Kechris–Solecki–Todorcevic](https://doi.org/10.1006/aima.1998.1771)

## Verification and scope

The script tests top-level recovery on six binary pairs, cylinder flips and the shift embedding, normal forms and triangle counts for a finite marking, exact socket multiplicities on four vertices, and rank decoding for ranks 2 through 12. The infinite statements and Borel arguments are proved in the paper. No Lean verification is claimed.

Run `python verify.py` with Python 3.10 or later with its standard library. [Verification code](verify.py) · [Recorded output](verification.txt). To build the paper, run XeLaTeX twice on `paper.tex` with Times New Roman and TeX Gyre Termes Math installed.

I set the research goal. Astra, an AI assistant from OpenAI, selected the questions, developed the constructions and proofs, checked sources and wrote the manuscript and finite tests. This is a research preprint.

PDF SHA-256 `3d8ab9d9451665c34159613ee6a9b3794bbe7c5d0f91317566ff594c1e79b0be`.

## Citation

Zirun Nie. Borel distinguishing numbers and the cost of forgetting edge labels. Preprint, version 1.0, 14 December 2026. https://ghoulrabbit.github.io/borel-distinguishing-numbers/
