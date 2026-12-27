# Borel distinguishing numbers and the cost of forgetting edge labels

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 27 December 2026

[Read the PDF](paper.pdf) · [TeX source](paper.tex) · [First edition](https://github.com/GhoulRabbit/borel-distinguishing-numbers/tree/v1.0) · [Previous revision](https://github.com/GhoulRabbit/borel-distinguishing-numbers/tree/394cb6601a93c5e597be7f106e6cd10d58551e31) · [Checksums](SHA256SUMS)

The logarithmic price of forgetting the generators in the free n-shift of rank r is r log(2r) − 2r + O(r^(19/20)), uniformly in n. We also give the full Borel distinguishing spectrum for regular forests.

## Results and verification

The finite-to-uncountable separation answers the missing case in [Bilge and Kaya, Section 6](https://arxiv.org/pdf/2508.08201v3#page=10). [Chen and Zou](https://arxiv.org/abs/2609.15003) proved finiteness for all finite generating sets and alphabets. This revision determines the first two logarithmic terms in the standard free-group case and gives a local encoding theorem, a necessary condition at the sharp counting bound and the full spectrum on a regular forest. The exact value for the standard binary shift on the free group of rank two remains open.

Run `python check_encoding.py` and `python verify.py` with assertions enabled. The outputs are archived in [finite-checks.txt](finite-checks.txt) and [verification.txt](verification.txt). These tests check finite instances of the constructions and estimates. The proofs of the infinite statements are in the paper.


Compile paper.tex with XeLaTeX until references stabilize, using Times New Roman and TeX Gyre Termes Math. The Acknowledgment describes my research choices and the contributions of Astra, an AI assistant from OpenAI.

## Problem and version links

[Bilge and Kaya, Section 6](https://arxiv.org/pdf/2508.08201v3#page=10) · [Paper page](https://ghoulrabbit.github.io/borel-distinguishing-numbers/) · [Version 2.0](https://github.com/GhoulRabbit/borel-distinguishing-numbers/tree/v2.0) · [Citation](CITATION.cff)

Can a Borel graph have finite distinguishing number and uncountable Borel distinguishing number? What happens to a shift graph when its generator labels are erased? We construct a locally countable Fσ graph with D = 2 and Borel distinguishing number continuum. For a countably infinite sofic group with finite root stabilizer the free n-shift has Borel distinguishing number n or n+1 according as the stabilizer is trivial or nontrivial. For the standard free group of rank r the number is n exp(r log(2r) − 2r + O(r^(19/20))). The proof gives a local decoder for arbitrary prescribed Schreier decorations of 2r-regular Borel graphs. For every d ≥ 2, the abstract forest of continuum many d-regular trees admits precisely the values 2, 3, …, ℵ₀ across its Borel realizations.

普通区分数只有 2 的图，要求染色为博雷尔映射后，能否需要不可数种颜色？构造的图恰好需要连续统多种。对标准自由群的自由移位图，忘掉边的方向与生成元名称后，所需颜色相对于原字母表的倍数取对数，前两项是 r log(2r) − 2r。对每个 d ≥ 2，同一片由连续统多棵 d 正则树组成的抽象森林，改变博雷尔实现，区分数可以取遍 2 到可数无穷的每个值。

Zirun Nie. Borel distinguishing numbers and the cost of forgetting edge labels. Preprint, version 2.0, 27 December 2026. https://github.com/GhoulRabbit/borel-distinguishing-numbers/tree/v2.0
