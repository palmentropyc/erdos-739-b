"""Sanity check of Steps 2 and 3 of PROOF.md on random finite instances, with blocks and several functions F_zeta.
Written separately from check_exhaustive.py (adjacency as sets, whole final colouring tested).
An instance: a graph on N vertices, blocks = intervals, functions F_z : V -> n (z < T), H_z = a greedy proper colouring of G_{F_z} in a random order.
A vertex is good for z if F_z(v) is not in Z(v,z). If every vertex has a good z, the colouring (b(v), z(v), H_z(v)) must be proper, where b is a
proper colouring inside each block. Instances in which some vertex has no good z are counted and not used.
Control: with z(v) chosen as the first index, good or not, improper colourings must appear."""
import random, sys, time

T0 = time.time(); LIMIT = 600.0

def greedy(nb, order):
    col = {}
    for v in order:
        used = {col[u] for u in nb[v] if u in col}
        c = 0
        while c in used: c += 1
        col[v] = c
    return col

def instance(rng):
    N = rng.randint(6, 14); T = rng.randint(2, 6); n = rng.randint(3, 6); p = rng.uniform(0.2, 0.8)
    nb = {v: set() for v in range(N)}
    for a in range(N):
        for b in range(a):
            if rng.random() < p: nb[a].add(b); nb[b].add(a)
    cuts = sorted(rng.sample(range(1, N), rng.randint(1, N - 1)))
    block = [sum(1 for c in cuts if c <= v) for v in range(N)]
    b = greedy({v: {u for u in nb[v] if block[u] == block[v]} for v in nb}, range(N))
    good = {v: [] for v in nb}; H = []
    for z in range(T):
        F = [rng.randrange(n) for _ in range(N)]
        order = list(range(N)); rng.shuffle(order)
        h = greedy({v: {u for u in nb[v] if F[u] != F[v]} for v in nb}, order); H.append(h)
        for v in nb:
            first = {}
            for u in sorted(nb[v]):
                if block[u] < block[v]: first.setdefault(h[u], u)
            if F[v] not in {F[u] for u in first.values()}: good[v].append(z)
    def improper(choice):
        colour = {v: (b[v], choice[v], H[choice[v]][v]) for v in nb}
        return any(colour[u] == colour[v] for v in nb for u in nb[v])
    usable = all(good.values())
    return usable, (improper({v: good[v][0] for v in nb}) if usable else False), improper({v: 0 for v in nb})

def main():
    rng = random.Random(739); used = skipped = bad = control = 0
    while used < 20000:
        if time.time() - T0 > LIMIT: print("TIME LIMIT"); return 1
        usable, wrong, ctrl = instance(rng)
        control += ctrl
        if usable: used += 1; bad += wrong
        else: skipped += 1
    print("instances used:", used, " skipped (a vertex without good index):", skipped, " improper colourings:", bad)
    print("control (index chosen without the condition), improper colourings:", control)
    ok = bad == 0 and control > 0
    print("ALL CHECKS PASSED" if ok else "CHECK FAILED")
    return 0 if ok else 1

sys.exit(main())
