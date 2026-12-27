# The mathematics behind the two replays

The [report](README.md) explains the decisions. The [input notes](../data/README.md) separate recorded choices, assumed distributions and revealed fields.

## 1. When an average opponent is sufficient

Let room $r$ have weight $w_r$, $m_r$ rivals and count vector $h_r$. Its action shares are $q_r=h_r/m_r$. The decision is a single action $x$ made before observing the room. If $M$ contains the payoffs for each pair of actions, then

```math
\mathbb E[U_r(x)] = \sum_r w_r \sum_y M(x,y)q_r(y)
= \sum_y M(x,y)\bar q(y), \qquad \bar q=\sum_r w_r q_r .
```

Normalise each room first. Pooling all counts would give larger rooms more weight. The identity needs no independence between rivals. It needs the same action evaluated in every room. If players see the room before acting, the average of the best payoffs measures the value with that extra information.

Ranking also involves the payoffs that rivals earn against each other. The two synthetic examples in section 3 keep the average opponent unchanged and change the optimal choice for points.

## 2. Day 4 • throw order

Let $`x,y\in\{1,\ldots,100\}`$, $p=x/100$ and $q=y/100$. An earlier miss leaves the later shot live. Equal steps give equal win and loss probabilities. Hence the signed match value is

```math
M(x,y)=
\begin{cases}
p-(1-p)q & x\lt y,\\
0 & x=y,\\
(1-q)p-q & x\gt y .
\end{cases}
```

For ranking, use the exact integer kernel $10^4M=100(x-y)+\mathrm{sign}(y-x)xy$. Every one of its 10,000 entries is checked against the direct calculation. For 521 rivals the original display is $50+50U$. At 63 this gives 51.71036. The later calendar credits 99.8. That is the share of rivals beaten with ties at half, 520 out of 521. Rank points from the auction's curve only apply from Day 13.

### Equilibrium check

Since $M^\top=-M$, any probability vector $f$ has $f^\top Mf=0$. A symmetric equilibrium requires $Mf\leq0$, otherwise a pure step improves on zero. This is sufficient as well. For every alternative distribution $g$, the weighted average $g^\top Mf$ cannot be positive. Every used step earns exactly zero since the weighted sum of nonpositive terms is zero.

The discrete linear program minimises a constant subject to $f\geq0$, $\sum_x f_x=1$ and $Mf\leq0$. One solution puts positive mass on 65 steps, 34 through 96 plus 98 and 100. The test bounds the largest gain from deviating by $10^{-8}$. Against uniform play the finite sum simplifies to $U(x)=p(1.505-p^2)-0.505$. Its grid maximum is 0.205639 at 71.

### Why the continuous solution looks different

Consider an atomless candidate with support $[a,1]$. Let $`\mu=\int_a^1 qf(q)\,dq`$ and

```math
D(p)=\int_p^1 qf(q)\,dq-\int_a^p qf(q)\,dq.
```

On the support $U(p)=p(1+D(p))-\mu$. Accuracy gained by waiting must exactly offset opponents getting to throw first. Differentiating with $D'(p)=-2pf(p)$ gives

```math
0=1+D(p)-2p^2 f(p),\qquad pf'(p)=-3f(p).
```

Hence $f(p)=c/p^3$. At the endpoint $U(1)=1-2\mu=0$. Normalisation and the mean require $c(a^{-2}-1)/2=1$ and $c(a^{-1}-1)=1/2$. The solution is $a=1/3$ and $c=1/4$. Substitution verifies zero payoff on the support and $`1.5p-0.5\lt 0`$ below it.

![Discrete equilibrium and sampled density](../figures/duel_equilibrium.png)

The sampled comparator assigns mass proportional to $x^{-3}$ to steps 34–100. Its total variation distance from the LP is 0.15157, yet the best deviation earns just 0.000875. Ties now carry positive probability and the grid misses $1/3$. The inequality $`|\max(Mf)-\max(Mg)|\leq\|M(f-g)\|_\infty`$ explains why very different-looking distributions can have similar exploitability. Another game can have a different kernel.

### Two small crowds

The synthetic distributions are $A=\delta_{50}$ and $B=(\delta_{40}+\delta_{60})/2$. Every fixed step has affine payoff against $(1-\lambda)A+\lambda B$. The active lines are

```math
U_{39}=0.085,\quad U_{49}=0.235-0.196\lambda,\quad U_{59}=-0.205+0.354\lambda .
```

The optimum switches from 49 to 39 at $75/98$ and from 39 to 59 at $145/177$. Both alternatives tie at each switch. The crossing of 49 and 59 at 0.8 only earns 0.0782, behind 39 at 0.085. The code checks every action with rational weights at the four interval endpoints. An affine difference that is nonnegative at both ends stays nonnegative between them.

Over the two pure crowds, maximising the lower payoff gives 39. Minimising the maximum difference from each crowd's own best response gives 49. These choices are restricted to deterministic steps. Neither robust criterion solves the equilibrium problem.

### Accounting for the forecast error

Write $d_y=M(63,y)-M(67,y)$, $q$ for the reconstructed shares and $p$ for observed rival shares. The difference between the realised and modelled margins is

```math
\Delta=\sum_y (p_y-q_y)d_y.
```

At 65 the difference is $0.3895-(-0.4155)=0.805$. At 80 it is $0.334-0.406=-0.072$. Moving 1% from 80 to 65 changes the gap by $0.01(0.805+0.072)=0.00877$. Divide the contribution from 64–66 by the **net** swing to obtain 77.3%. Contributions have signs. Such a ratio need not stay between zero and one.

The observed margin over 41 is $6174/(521\times10000)$. Moving a rival from 64 to 62 changes that numerator by $-7856$. The lead flips. Recomputing the standings puts 24 people strictly ahead if I stay at 63. The search counts each distinct occupied origin and legal destination once, with no likelihood assigned.

## 3. Day 22 • paying even when I lose

For bid $`b\in\{0,\ldots,100\}`$ against an opponent distribution $f$, the payoff and the gain from raising a bid below 100 are

```math
U(b)=100\sum_{y\lt b} f(y)+50f(b)-b,\qquad U(b+1)-U(b)=50[f(b)+f(b+1)]-1.
```

A one-unit increase helps when the two endpoint masses sum to more than 2%. For $`a\lt b`$, switching from $a$ to $b$ improves net when mass strictly between the bids plus half the endpoint masses exceeds $(b-a)/100$. At 24 and 83 the effective count is $`135/294=45.92\%`$, short of 59%. These thresholds apply to net. Tournament points require reranking all players.

### Equilibrium benchmark for raw payoffs

For $t\in[0,1]$ put mass $0.02t$ on each even bid from 0 to 98, mass $0.02(1-t)$ on each odd bid from 1 to 99 and none on 100. The payoff at 0 equals $t$. Adjacent pairs through 99 carry 2%, so bids 0 through 99 all earn $t$. Bid 100 earns zero. This verifies a family of symmetric equilibria for the raw pairwise game. No equilibrium for tournament points follows from this argument.

### Rescoring the field

Let $h_y$ count rivals only and $m=\sum_y h_y$. My total for trial $b$ is

```math
T(b)=100\sum_{y\lt b}h_y+50h_b-mb .
```

A rival at $y$ earns $`T(y)+50\,\mathrm{sign}(y-b)`$. The expression for $T(y)$ includes a fictitious tie with that rival's own copy. The correction replaces it with the result against trial bid $b$. Compare integer totals before dividing. Count people strictly ahead ($A$) and other people tied ($E$).

```math
\text{place}=1+A,\qquad u=(A+E/2)/m,\qquad P(u)=-5+\frac{105}{1+2u}.
```

At 83, $A=176$, $E=3$ and $m=294$ give 42.56549 points. Tied auction bids and ties on aggregate net coincide here but need not do so in general. The [contest rules](https://advent.istc.co/rules) give a day score of exactly zero 30 points and leave negative scores on the curve. The project reports that version separately. My 83 netted 8.33, so it scores the same either way.

At bid 24 the incumbent nets 21.23810 against 294 others including 83. A new entrant nets 21.25424 against all 295. Replacing my 83 nets 21.40816 against 294. Now I share first with three rivals and earn 98.93939 points.

### Same average opponent, different optimal bid

The report's example works with or without the exact-zero rule. Draw $(20,45)$ or $(100,100)$ with equal probability. In a separate experiment draw $(20,100)$ or $(45,100)$ equally. Both have marginal mass 1/4 at 20, 1/4 at 45 and 1/2 at 100. Both give mean-net maximisers of 21 and 46. Under **both** versions, the first gives points maximisers 21–24 and the second gives 46–49. See [all 101 scores](results/auction_pairs.csv), groups labelled with suffix b.

The same table has a simpler pair that depends on the rule. Draw $(30,30)$ or $(100,100)$, and separately always $(30,100)$. Bid 31 alone maximises mean net in both. On the curve alone the best bids for points are 100 and then 31–49. The exact-zero rule moves the first to 1–24 and 31–99, because bid 100 nets exactly zero against two 30s.

### Separating placement from curvature

```math
P'(u)=-\frac{210}{(1+2u)^2},\qquad P''(u)=\frac{840}{(1+2u)^3}.
```

The local effect of improving position is nine times greater at the front than at the back. A mean-preserving spread in $u$ weakly increases expected points. Greater variance alone gives no such ordering. Here the means differ. Set $J_b=\mathbb E[P(u_b)]-P(\mathbb E[u_b])$. The exact decomposition, shown with rounded terms, is

```math
\mathbb E[P(u_{82})]-\mathbb E[P(u_4)]
\simeq (59.154832-59.626628)+(6.604637-5.411076)=0.721765.
```

### Separating rival dependence from model weights

The cyclic deal sorts all bids within each family and size, then deals one to each room in ascending archived ID order. The cursor carries across successive bid values. The shuffled variant permutes that same multiset and fills rooms in ID order using NumPy default_rng with seed 20261226, visiting groups in sorted family and size order. Both preserve group counts, room sizes, weights and weighted mean bid shares. They change multiple aspects of dependence. A single shuffle is one sensitivity check.

For family means $V_{bk}$, original weights $w_k$ and interpolation fraction $t$ the point values are

```math
L_b(t)=(1-t)\sum_k w_k V_{bk}+t\sum_k V_{bk}/7 .
```

The code intersects all inequalities $L_b(t)\geq L_j(t)$ over $0\leq t\leq1$. Bid 82 leads until 0.319777034. Bid 5 leads afterwards. They tie at the boundary. Changing weights can also change the average opponent, unlike regrouping within families. Dropping gmain or two_centres and renormalising gives 5. The other five omissions preserve 82.

## 4. Limits

The two main games, the pair 63 and 67, and both diagnostic bands were selected after seeing results. All trial actions are compared in the same fields. Rival responses to my change are held fixed apart from the mechanical rescoring. These hindsight maxima are benchmarks for regret. They cannot establish forecast accuracy on unseen games. The 53,760 simulations share assumptions and cannot be treated as independent observed markets.
