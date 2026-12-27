# A positive answer to Galvin's question for all graphs with at most 2^tau vertices, after adding Cohen subsets of tau

Second partial result on Erdős Problem 739 (Galvin). Everything is proved by hand; no step is computational. Not formalized. No large cardinal is used.

## 1. Statement

chi is the chromatic number. A subgraph may lose vertices and edges. For a graph G and a function F on V(G), let G_F be the spanning subgraph whose edges are the edges uv of G
with F(u) != F(v). If F takes values in a cardinal n, then F itself is a proper colouring of G_F, so chi(G_F) <= n.

Fn(I, tau, <tau) is the set of partial functions from I to tau with fewer than tau elements, ordered by reverse inclusion (adding Cohen subsets of tau).

**Theorem 1.** Let tau be an infinite regular cardinal, lambda > tau a regular cardinal, R = Fn(lambda, tau, <tau), and let Q be a partial order such that R x Q has the tau^+-chain condition.
Let W be a generic extension by R x Q in which tau is still a cardinal. Then in W: if G is a graph with at most lambda vertices and chi(G) > tau, then for every infinite cardinal n <= tau
there is F : V(G) -> n with chi(G_F) = n. So G has subgraphs of every infinite chromatic number n <= tau.

**Corollary 2.** Assume GCH in the ground model and let tau < lambda be infinite regular cardinals. After forcing with Fn(lambda, tau, <tau) no cardinal is collapsed, 2^{<tau} = tau, 2^tau = lambda, and every graph
with at most 2^tau vertices and chromatic number greater than tau has subgraphs of every infinite chromatic number n <= tau.
For tau = aleph_1: it is consistent (relative to ZFC) that CH holds, 2^{aleph_1} is any prescribed regular aleph_k with 2 <= k < omega (or any regular cardinal of the ground model above aleph_1), and every graph with at most 2^{aleph_1} vertices and
uncountable chromatic number has a subgraph of chromatic number aleph_1.

**Corollary 3.** It is consistent that 2^{aleph_0} = 2^{aleph_1} = 2^{aleph_2} = aleph_3 and every graph with at most aleph_3 vertices and uncountable chromatic number has a subgraph of chromatic number aleph_1.

**Corollary 4.** If ZFC is consistent, so is ZFC + GCH + "for every infinite regular cardinal tau, every graph G with |V(G)| = chi(G) = tau^+ has subgraphs of every infinite chromatic number n <= tau^+".

**What this says about 739.** Problem 739 asks whether chi(G) = m implies subgraphs of every infinite chromatic number n < m. A failure at (m, n) = (aleph_2, aleph_1), for a graph with aleph_2 vertices, is consistent with
2^{aleph_0} = 2^{aleph_1} = 2^{aleph_2} = aleph_3 (Komjáth 1988, values as recorded in Formal Conjectures) and with CH + 2^{aleph_1} = 2^{aleph_2} = aleph_3 (our first submission on 739). By Corollaries 2 and 3 (tau = aleph_1, lambda = aleph_3), with the same values of
2^{aleph_0}, 2^{aleph_1}, 2^{aleph_2} the answer can be positive for all graphs with at most aleph_3 vertices. So these values do not decide the pair (aleph_2, aleph_1), even for graphs with aleph_2 vertices.

## 2. What was known, and what follows from it at once

- S. Shelah, *Incompactness for chromatic numbers of graphs* (Sh:347, opened), Theorem 4.1: under V = L, if G is a graph on a regular lambda > omega with chi(G) >= theta >= omega and chi(G|alpha) < theta for all alpha < lambda, then G has a subgraph
  with chromatic number theta. Section 5 of the same paper quotes Foreman and Laver
  (from an almost huge cardinal, GCH and every graph of size and chromatic number aleph_2 has a subgraph of size and chromatic number aleph_1).
- P. Komjáth, *Subgraph chromatic number* (2002; opened in the author's copy dated 30 August 2009), page 1, lists the positive results known to him: under V = L, a graph X with fewer than kappa^{+kappa} vertices and chi(X) > kappa has an induced subgraph with chromatic number kappa
  (he credits Sh:347), and Foreman has a model in which every graph with an induced subgraph of chromatic number aleph_2 has one of chromatic number aleph_1 (M. Foreman, *An aleph_1-dense ideal on aleph_2*, 1998, not opened; the hypothesis is a large cardinal). The paper also shows by ccc forcing which sets of uncountable cardinals can be
  the set of chromatic numbers of the induced subgraphs of a graph.
- M. Eskew and Y. Hayut (arXiv 2410.14359, Corollary 74): if for every n < omega there is a normal ideal on omega_{n+1} whose quotient algebra is that of Col(omega_n, omega_{n+1}), then every graph with aleph_{m+k} vertices and chromatic number aleph_m has a subgraph with aleph_{n+k} vertices and chromatic number aleph_n, for n <= m < omega.
  GCH holds below aleph_omega under this hypothesis, whose consistency is obtained from large cardinals.
- *Corollary 4 is mostly known.* Under V = L (so without large cardinals) it follows from Theorem 4.1 for n = tau: if some G|alpha, alpha < tau^+, has chi >= tau, this chi is tau; otherwise the theorem applies to G. For n < tau take a subgraph with chi >= n of least size kappa. If kappa is regular, the theorem applies. If kappa is singular with cf(kappa) <= n,
  the subgraph is a union of cf(kappa) pieces with fewer than n colours each, so chi = n. What remains is the case that some singular kappa < tau has cf(kappa) > n; the first instance is n = aleph_1 and tau > aleph_{omega_2}. We include Corollary 4 because it holds for all regular tau in one model and because its proof does not use V = L.
- For n = aleph_0 the answer to Galvin's question is positive in ZFC by the de Bruijn-Erdős theorem (take the union of finite subgraphs with chromatic numbers 1, 2, 3, ...). So the case tau = aleph_0 of our statements has no content.
- V = L implies 2^{aleph_1} = aleph_2. We found no statement of a positive answer for all graphs with at most 2^{aleph_1} vertices when 2^{aleph_1} > aleph_2, nor one with the continuum above aleph_1.
- Submission 96a4h8 on 739 (J. Lopez, 22 December 2026, marked unverified on the site; paper opened, sections 1 and 2 read): from a huge cardinal, GCH and a positive answer for all graphs of every size. If correct, its conclusion is stronger than that of Corollary 4; its hypothesis is
  a huge cardinal. It does not cover Corollary 3 or the case lambda > tau^+ of Corollary 2, because GCH holds in its model. Its Proposition: if mu is infinite, kappa = mu^+ and the graph on the functions kappa -> mu, two functions being adjacent when they agree on fewer than kappa places, has chromatic number <= kappa,
  then every graph with chi = kappa^+ has a subgraph with chi = kappa. We do not use it.
- Yi Yu (Zenodo 24733751): under GCH the answer is positive when n is singular and m = n^+.
- P. Komjáth, *Consistency results on infinite graphs* (1988), read through its review (MaRDI portal, item Q1117946; the paper was not opened): the negative consistency result, with 2^{aleph_0} = aleph_3. The review lists no positive result on this question.
- The description "Y has chi(Y) <= n iff Y is a subgraph of some G_F with F : V -> n" is in Shelah's proof of Theorem 4.1, and the idea of choosing F(v) different from the F-values of one representative neighbour for each colour is also there. There F is built along a
  guessing sequence that exists in L; here F is Cohen generic, and many such F are used at the same time.

## 3. Two standard facts

Notation: P = R x Q; C : lambda -> tau is the function given by the generic filter on R, and K the generic filter on Q. For A a subset of lambda, R_A = Fn(A, tau, <tau). An *A-name* is an (R_A x Q)-name; its value depends only on C|A and K. The cardinal n is fixed, and
C'(xi) = C(xi) if C(xi) < n, and C'(xi) = 0 otherwise.

**Fact A (supports).** Let Y be a set in V and let x be a P-name for a function from Y to the ordinals. There is in V a function S assigning to each y in Y a subset S(y) of lambda with |S(y)| <= tau such that the value x(y) depends only on C|S(y) and K; more precisely, for each subset B of Y in V the
restriction x|B has a (union of S(y), y in B)-name, chosen uniformly in V.
*Proof.* Let M_y be a maximal antichain of conditions deciding x(y). It has at most tau elements. Let S(y) be the union of dom(r), (r,q) in M_y. Then x(y) is the value decided by the unique (r,q) in M_y with r contained in C and q in K. QED

**Fact B (a fresh coordinate).** Let e : tau -> lambda be injective, e in V, and let (Z_zeta : zeta < tau) in V be a sequence such that Z_zeta is a (lambda \ {e(zeta)})-name for a subset of n. If p in P forces that n is a cardinal and that |Z_zeta| < n for all zeta < tau, then p forces that C'(e(zeta)) is not in Z_zeta for some zeta < tau.
*Proof.* Otherwise some (r,q) <= p forces C'(e(zeta)) in Z_zeta for all zeta < tau. As |dom(r)| < tau, there is zeta with e(zeta) not in dom(r). Write e = e(zeta) and A = lambda \ {e}. Since (r,q) <= p forces that n is a cardinal and |Z_zeta| < n, it forces that Z_zeta is not all of n; so some (r',q') <= (r,q) and some x < n satisfy (r',q') forces x not in Z_zeta.
As Z_zeta is an A-name, already (r'|A, q') forces this. Now r is contained in r'|A, so (r'|A together with (e,x), q') is a condition below (r,q), and it forces C'(e) = x, which is not in Z_zeta. Contradiction. QED

It is essential in Fact B that Z_zeta is given by a name that does not mention the coordinate e(zeta). (The models V[C|A][K] and W are equal, so "Z_zeta belongs to V[C|A][K]" would say nothing.)

## 4. Proof of Theorem 1

Cardinals above tau are preserved by the chain condition, and tau is a cardinal in W by assumption. Let n <= tau be an infinite cardinal of W. Suppose that in W the graph G has at most lambda vertices, chi(G) > tau, and that no F : V(G) -> n has chi(G_F) = n. We derive chi(G) <= tau, a contradiction.
Let mu = |V(G)|; we may take V(G) = mu. Then mu > tau.

By the supposition, chi(G_F) < n for every F : mu -> n in W.

**Step 1: the functions F_zeta.** We shall choose in V an injective e : mu x tau -> lambda and put F_zeta(v) = C'(e(v,zeta)) for v < mu, zeta < tau. In W choose for each zeta a cardinal sigma_zeta < n and a proper colouring H(.,zeta) : mu -> sigma_zeta of G_{F_zeta}. So H : mu x tau -> tau.
Fix P-names for G (as a function on pairs) and for H, which every condition forces to be functions of these types, and a condition p_0 = (r_0,q_0) in the generic filter forcing that n and tau are cardinals and everything said so far about G, F_zeta and H.
Let T(u,v) be the support given by Fact A for the pair {u,v} (whether uv is an edge), and S(v) the union of the supports for H(v,zeta), zeta < tau. All these sets have size <= tau.

We also choose in V an increasing continuous sequence of subsets D_i of mu, starting with the empty set and with union mu. The sets D_{i+1} \ D_i are called blocks. For v < mu let D(v) be the D_i with v in D_{i+1} \ D_i. For v < mu and zeta < tau let

  Z(v,zeta) = { F_zeta(w) : w = min{ u in D(v) : uv is an edge of G and H(u,zeta) = eps } for some eps for which this set is not empty }.

So Z(v,zeta) is a subset of n, with at most |sigma_zeta| < n elements. The choices of e and of the D_i will satisfy

  (*) for all v < mu and zeta < tau, the set Z(v,zeta) has a (lambda \ {e(v,zeta)})-name, chosen uniformly in V;
  (**) in W, every block B satisfies chi(G[B]) <= tau.

*Case 1: mu < lambda.* Let A be the union of all T(u,v). Then |A| <= mu·tau < lambda. Let e : mu x tau -> lambda \ A be any injective function in V. (T depends only on the name of G, not on e.) Call a subset D of mu closed if u in D and e(v,zeta) in S(u) for some zeta imply v in D. Each u puts at most tau vertices v into D, so the closure
of a single vertex has at most tau elements, and unions of closed sets are closed. Let D_{i+1} be the union of D_i and the closure of {i}, for i < mu, with unions at limits. Every D_i is closed and every block has at most tau elements, which gives (**).
For (*): let v be given and D(v) = D_i. The definition of Z(v,zeta) uses the edges between v and D_i, whose supports lie in A and do not contain e(v,zeta); the values H(u,zeta) with u in D_i, whose supports do not contain e(v,zeta) because D_i is closed and v is not in D_i; and the values F_zeta(w) with w in D_i,
that is, the coordinates e(w,zeta), different from e(v,zeta) because w != v and e is injective.

*Case 2: mu = lambda.* First, chi(G[X]) <= tau for every set X of fewer than lambda vertices. Otherwise, by Case 1 for G[X], there is F : X -> n with chi(G[X]_F) = n. Extend F to V(G) by the value 0. Then G_F contains G[X]_F, and chi(G_F) <= n because F takes values in n; so chi(G_F) = n, against the supposition. Choose e by recursion on (v,zeta) in the lexicographic order of lambda x tau, which has type lambda, so that e is injective, e(v,zeta) >= v, and e(v,zeta) is not in T(u,v) for any u < v. This is possible because at each step
fewer than lambda values are excluded. (Again T does not depend on e.) As lambda is regular and |S(u)| <= tau < lambda, the set of alpha < lambda such that S(u) is contained in alpha for all u < alpha is closed and unbounded in lambda. Together with 0 it is a club; let (D_i : i < lambda) be its increasing enumeration, D_0 = 0.
Blocks are bounded intervals, so (**) holds by what was just shown. For (*): let D(v) = alpha, so alpha <= v. The edges uv with u < alpha <= v have supports T(u,v) that do not contain e(v,zeta); the supports of H(u,zeta) with u < alpha are contained in alpha, and e(v,zeta) >= v >= alpha; the coordinates e(w,zeta) with w < alpha differ from e(v,zeta).

**Step 2: a good index for each vertex.** Fix v < mu. By (*), Fact B applies to p_0, the function e(v,.) and the names Z(v,zeta), zeta < tau. So in W there is zeta < tau with F_zeta(v) not in Z(v,zeta). Let zeta(v) be the least one.

**Step 3: a colouring of G with tau colours.** By (**) there is in W a function b : mu -> tau that is a proper colouring of G[B] for every block B. Colour v by

  ( b(v), zeta(v), H(v, zeta(v)) ), an element of tau x tau x tau.

This is a proper colouring of G. Let uv be an edge and suppose that u and v have the same colour. They are not in the same block, because of b. Say the block of u comes before the block of v, so u is in D(v). Put zeta = zeta(u) = zeta(v) and eps = H(u,zeta) = H(v,zeta).
The set { u' in D(v) : u'v is an edge of G and H(u',zeta) = eps } contains u; let w be its least element. Then F_zeta(w) is in Z(v,zeta) and F_zeta(v) is not, so F_zeta(w) != F_zeta(v), and wv is an edge of G_{F_zeta}. Hence H(w,zeta) != H(v,zeta). But both are eps. Contradiction.

So chi(G) <= tau in W, against the assumption. QED

**Remark (where chi(G) > tau is used).** The proof shows: in W, if |V(G)| <= lambda and G has no spanning subgraph G_F, F : V(G) -> n, with chi(G_F) = n, then chi(G) <= tau. For n = tau this leaves no gap: chi(G) >= tau implies that G has a subgraph with chromatic number tau, because G itself is one if chi(G) = tau. For n < chi(G) <= tau the theorem says nothing.

## 5. Proofs of the corollaries

**Corollary 2.** Take Q trivial. By GCH, tau^{<tau} = tau, so R is <tau-closed and has the tau^+-chain condition (Delta-system lemma). So cardinals are preserved, no new sequence of length < tau of ordinals is added and 2^{<tau} = tau remains true. R has size lambda, and lambda^tau = lambda by GCH and the regularity of lambda, so
counting names 2^tau <= lambda; and 2^tau >= lambda because lambda distinct subsets of tau are added. (For tau = aleph_1 and lambda = aleph_3 the same count of names gives 2^{aleph_2} = aleph_3.) Theorem 1 applies with |V(G)| <= lambda = 2^tau. For tau = aleph_1 a graph with uncountable chromatic number has chi = aleph_1, or chi > tau and the theorem applies with n = aleph_1. Starting from L gives consistency relative to ZFC. QED

**Corollary 3.** Assume GCH in V. Take tau = aleph_1, lambda = aleph_3, Q = Fn(aleph_3, 2, <aleph_0) (Cohen reals). R x Q has the aleph_2-chain condition: among aleph_2 conditions (r_i,q_i) there are aleph_2 with pairwise compatible q_i (Delta-system lemma for finite sets), and among these two with compatible r_i.
R is countably closed and preserves aleph_1; Q is the same set in V[C], has the countable chain condition there, and preserves aleph_1. So all cardinals are preserved. In W, 2^{aleph_0} >= aleph_3, and 2^{aleph_2} <= (aleph_3^{aleph_1})^{aleph_2} = aleph_3 by counting names. Theorem 1 applies. QED

**Corollary 4.** Assume GCH in V. Let E be the Easton product (Easton supports) of the orders Fn(kappa^+, kappa, <kappa) over all infinite regular cardinals kappa. It is standard (Easton) that E preserves ZFC, cardinals, cofinalities and GCH. Let tau be an infinite regular cardinal, and write E = E_{>tau} x R x E_{<tau}
with R = Fn(tau^+, tau, <tau). The factor E_{>tau} is tau-closed (closed under descending sequences of length <= tau), so in V_1 = V[E_{>tau}] there are no new subsets of tau, R is still Fn(tau^+, tau, <tau) and 2^{<tau} = tau. The factor E_{<tau} has size at most tau: it is trivial if tau = aleph_0; if tau = sigma^+ it is contained in a product of at most sigma
sets of size at most sigma^+, and (sigma^+)^sigma = sigma^+; if tau is an uncountable limit cardinal then, being regular, it is strongly inaccessible under GCH, and supports are bounded below tau. R has the tau^+-chain condition in V_1, so R x E_{<tau} has it. So Theorem 1, over the ground model V_1 with lambda = tau^+ and Q = E_{<tau}, applies to the whole extension: a graph with
|V(G)| = chi(G) = tau^+ has subgraphs of every infinite chromatic number n <= tau. For n = tau^+ take G. QED

## 6. Limits

- Nothing is said about graphs with more than 2^tau vertices. The proof needs tau coordinates of the Cohen function for each vertex that do not influence the edges to earlier vertices.
- Nothing is said about n < m = chi(G) <= tau. In Corollary 2 with tau = aleph_1 this case is empty except for n = aleph_0, m = aleph_1, which is covered by the de Bruijn-Erdős theorem.
- Corollary 4 concerns graphs whose size equals their chromatic number and is a successor of a regular cardinal. Whether GCH alone implies a positive answer to Problem 739 stays open.
