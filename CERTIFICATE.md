# Simple 1-rotational resolvable 2-(160, 5, 4) and 2-(190, 5, 4) designs

## Claim and scope

There exists a simple resolvable $2$-$(v, 5, 4)$ balanced incomplete block design — an $\mathrm{RBIBD}(v, 5, 4)$ — for both $v = 160$ and $v = 190$. In each design, every round (parallel class) partitions all $v$ points into five-element blocks, every unordered pair of distinct points occurs together in exactly $4$ blocks, and all blocks and rounds are pairwise distinct (no repeated blocks or repeated rounds).

| Order $v$ | Index $\lambda$ | Rounds $r$ | Blocks/round | Total blocks $b$ | Distinct blocks | Distinct rounds | Unordered pairs | Multiplier symmetry |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 160 | 4 | 159 | 32 | 5,088 | 5,088 (simple) | 159 | 12,720 | $\mathbb{Z}_{159} \rtimes \langle 76 \rangle$ (order $636$) |
| 190 | 4 | 189 | 38 | 7,182 | 7,182 (simple) | 189 | 17,955 | $\mathbb{Z}_{189} \rtimes \langle 37 \rangle$ (order $567$) |

[Abel (2007), Theorem 3.3, p. 145](https://ajc.maths.uq.edu.au/pdf/37/ajc_v37_p141.pdf#page=5) listed four possible exceptions at index four. [Keranen and Laffin (2011), p. 14](https://arxiv.org/pdf/1105.1470v1#page=14) also leave 160 and 190 out of the existence statement preceding Theorem 7.3. The [other two orders, 135 and 195](https://github.com/cbnnexus/rbibd-block-size-five-index-two/tree/d50f407b5d24dde2db4abd41bea58e7184bf1b39), admit doubled index-two resolutions. Combining these four constructions with Abel's theorem gives the following conclusion for **designs allowing repeated blocks**. For $v \ge 5$, a resolvable $2$-$(v,5,4)$ design exists exactly when $5$ divides $v$ and $v \notin \{10,15\}$, counting the trivial four copies of one block at $v=5$.

The two examples here are simple. Distinct blocks can still share four points. Exactly 318 four-subsets occur twice at order 160, and 189 at order 190. These constructions impose no tournament row balance and do not address the index-one case on 45 points. No historical priority is claimed.

## Unified construction and pair-count proof

Let $v \in \{160, 190\}$ and set $m = v - 1 \in \{159, 189\}$, so $m$ is odd, $\gcd(m, 5) = 1$, and $m = 5t + 4$ with $t = 31$ (for $v = 160$) or $t = 37$ (for $v = 190$). Label the $v$ points by $\mathbb{Z}_m \cup \{\infty\}$, using integer labels $0, 1, \dots, m - 1$ for $\mathbb{Z}_m$ and $m$ for $\infty$.

**Proposition (1-rotational cyclic partitioned difference family construction).** See [Buratti, Yan and Wang (2010), Theorem 5.3](https://doi.org/10.37236/411) for the correspondence under a transitive action on rounds. Suppose $\mathcal{P} = \{B_0, B_1, \dots, B_t\}$ is a partition of $\mathbb{Z}_m$ with $|B_0| = 4$ and $|B_1| = \dots = |B_t| = 5$ such that the multiset of all nonzero ordered differences

$$
\Delta \mathcal{P} = \biguplus_{i=0}^{t} \{x - y \pmod m : x, y \in B_i,\; x \neq y\}
$$

covers every element of $\mathbb{Z}_m \setminus \{0\}$ exactly $4$ times (equivalently, since $m$ is odd, every unsigned cyclic distance $d \in \{1, \dots, (m-1)/2\}$ occurs exactly $4$ times across all unordered pairs inside the blocks of $\mathcal{P}$). Form the base parallel class

$$
R_0 = \{B_0 \cup \{\infty\}, B_1, \dots, B_t\}
$$

and define $m$ rounds $R_s = \{B + s : B \in R_0\}$ for $s \in \mathbb{Z}_m$, where $\infty + s = \infty$ and finite elements are shifted modulo $m$. Then $( \mathbb{Z}_m \cup \{\infty\}, \biguplus_{s \in \mathbb{Z}_m} R_s )$ is a resolvable $2$-$(v, 5, 4)$ BIBD.

*Proof.*
1. Because $\mathcal{P}$ partitions $\mathbb{Z}_m$, $R_0$ partitions $\mathbb{Z}_m \cup \{\infty\}$ into $t + 1 = v/5$ blocks of size $5$. Adding $s \pmod m$ while fixing $\infty$ is a bijection on $\mathbb{Z}_m \cup \{\infty\}$, so every $R_s$ ($s = 0, \dots, m-1$) is a partition of all $v$ points into $v/5$ five-element blocks. There are $m = v - 1 = 4(v - 1)/(5 - 1)$ rounds and $m(v/5)$ blocks in total.
2. For any finite point $x \in \mathbb{Z}_m$, the pair $\{x, \infty\}$ occurs in round $R_s$ if and only if $x \in B_0 + s$, i.e., $s \equiv x - a \pmod m$ for some $a \in B_0$. Because $B_0$ has $4$ distinct elements, $\{x, \infty\}$ occurs in exactly $4$ rounds (hence $4$ blocks).
3. For any two distinct finite points $x, y \in \mathbb{Z}_m$, the ordered difference $d = y - x \pmod m$ is nonzero. By hypothesis there are exactly $4$ ordered pairs $(u, w)$ belonging to blocks of $\mathcal{P}$ such that $w - u \equiv d \pmod m$. Each such pair admits a unique shift $s \equiv x - u \equiv y - w \pmod m$ mapping $\{u, w\}$ onto $\{x, y\}$. Because the blocks of $\mathcal{P}$ are pairwise disjoint, distinct pairs $(u, w)$ correspond to distinct occurrences across blocks/rounds. Hence $\{x, y\}$ occurs in exactly $4$ blocks. $\square$

### Multiplier reduction

To compress each starter partition $\mathcal{P}$ further, we require $\mathcal{P}$ to be invariant under multiplication by a unit $w \in \mathbb{Z}_m^*$ of order $e$.
- For $v = 160$, $m = 159 = 3 \times 53$ and we take $w = 76$ ($76 \equiv 1 \pmod 3$, $76 \equiv 23 \pmod{53}$), which has multiplicative order $e = 4$ modulo $159$ ($\langle 76 \rangle = \{1, 76, 52, 136\}$). The $3$ fixed points of $w$ are $\{0, 53, 106\}$, and the remaining $156$ elements form $39$ orbits of size $4$. The starter partition consists of $4$ multiplier-fixed blocks (one $4$-orbit $B_0$, and three $5$-blocks $\{0\} \cup O_1$, $\{53\} \cup O_2$, $\{106\} \cup O_3$) plus $7$ orbits of four $5$-blocks each ($4 + 28 = 32$ blocks).
- For $v = 190$, $m = 189 = 27 \times 7$ and we take $w = 37$ ($37 \equiv 10 \pmod{27}$, $37 \equiv 2 \pmod 7$), which has multiplicative order $e = 3$ modulo $189$ ($\langle 37 \rangle = \{1, 37, 46\}$). The $9$ fixed points of $w$ are $21\mathbb{Z}_{189} = \{0, 21, 42, 63, 84, 105, 126, 147, 168\}$, and the remaining $180$ elements form $60$ orbits of size $3$. Using the $\mathbb{Z}_9$-starter $\{0\}, \{1, 2\}, \{5, 7\}, \{3, 6\}, \{4, 8\}$ scaled by $21$, the starter partition consists of $5$ multiplier-fixed blocks (one $4$-block $\{0\} \cup O_0$ and four $5$-blocks $\{21, 42\} \cup O_1$, $\{105, 147\} \cup O_2$, $\{63, 126\} \cup O_3$, $\{84, 168\} \cup O_4$) plus $11$ orbits of three $5$-blocks each ($5 + 33 = 38$ blocks).

## Finite recipes

The machine-readable certificate is in [recipe.json](recipe.json). All entries are least nonnegative residues modulo $m$. After expansion, the two starters partition the residues. The ordered difference counts are four at each of the 158 and 188 nonzero residues respectively. These finite checks are reproduced by [the independent checker](independent_check.py).

### Order $v = 160$ ($m = 159$, $\infty = 159$, multiplier $w = 76$ of order $4$)

The four **fixed blocks** are invariant under $x \mapsto 76x \pmod{159}$. The first receives $\infty = 159$.

```text
[1, 52, 76, 136]
[0, 14, 92, 110, 155]
[23, 53, 83, 107, 158]
[4, 49, 67, 106, 145]
```

Multiply each of these seven **orbit representatives** by $1, 76, 52, 136 \pmod{159}$ to obtain 28 blocks.

```text
[59, 117, 118, 124, 127]
[8, 20, 21, 77, 144]
[36, 58, 68, 114, 129]
[28, 56, 69, 75, 149]
[34, 41, 111, 139, 140]
[46, 79, 96, 108, 113]
[57, 62, 66, 103, 130]
```

### Order $v = 190$ ($m = 189$, $\infty = 189$, multiplier $w = 37$ of order $3$)

The five **fixed blocks** are invariant under $x \mapsto 37x \pmod{189}$. The first receives $\infty = 189$.

```text
[0, 16, 25, 169]
[21, 42, 80, 89, 125]
[40, 105, 139, 147, 157]
[43, 63, 79, 88, 126]
[44, 84, 116, 134, 168]
```

Multiply each of these eleven **orbit representatives** by $1, 37, 46 \pmod{189}$ to obtain 33 blocks.

```text
[1, 90, 124, 159, 163]
[7, 72, 93, 118, 182]
[68, 110, 128, 142, 166]
[55, 65, 122, 183, 185]
[22, 50, 54, 112, 141]
[8, 20, 95, 96, 103]
[47, 152, 162, 165, 176]
[12, 51, 74, 100, 153]
[87, 123, 138, 154, 160]
[26, 53, 85, 115, 161]
[4, 9, 75, 77, 82]
```

## Checking simplicity and symmetry

The pair-count argument counts occurrences. For simplicity one can also check the starter alone. For each starter block, form all its translates, fixing the extra point, and sort each translated block. Take the lexicographically least tuple as its key. The 32 keys at order 160 are distinct, as are the 38 keys at order 190. Also, a translation stabilizing a block must have order dividing its number of finite points, since its cycles on finite points all have the same length. That number is four or five and both are coprime to $m$. Hence only the identity stabilizes a block. All the translates of all starter blocks are therefore distinct. The [checker](independent_check.py) verifies simplicity directly on the complete schedules by sorting the five labels in every block and counting each tuple.

Translations fix the extra point and act regularly on the finite points and on rounds. Multiplication by $w$ permutes the starter blocks and sends round $s$ to round $ws$. Together these permutations give the subgroups displayed above. We do not determine the full automorphism groups.

## Verification

See [the reproduction instructions](README.md#reproduce-the-checks). The [Lean verification](Designs.lean) counts partners separately for each point. In a partition with five distinct points per block, one block contains another only if they are equal as sets. Checking that each block is contained in exactly one occurrence through a given point thus checks simplicity as well.
