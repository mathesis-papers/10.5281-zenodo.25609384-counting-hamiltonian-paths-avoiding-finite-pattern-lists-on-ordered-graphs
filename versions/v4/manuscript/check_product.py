"""Test ordered products on finite tries of the admitted successor words."""
from collections import Counter
from itertools import combinations, permutations, product
from verify import PATTERN_LISTS, direct_word_test, permutation_patterns


def multiply(left, right):
    entries = Counter()
    for (a, b), x in left.items():
        for (c, d), y in right.items():
            if b == c:
                entries[a, d] += x * y
    return entries


def count(words, graph, n):
    if n == 0:
        return int(() in words)
    matrices = []
    for i in range(n):
        arcs = {(w[:i], w[:i+1]) for w in words
                if w[i] == 0 or tuple(sorted((i, i+w[i]))) in graph}
        matrices.append(Counter(arcs))
    while len(matrices) > 1:
        matrices = [multiply(matrices[i], matrices[i+1])
                    if i+1 < len(matrices) else matrices[i]
                    for i in range(0, len(matrices), 2)]
    return sum(matrices[0].values())


def main():
    checks = 0
    for n in range(5):
        for m in range(3):
            edges = [(a, b) for a, b in combinations(range(n), 2) if b-a <= m]
            codes = direct_word_test(m, n)
            for bits in product([False, True], repeat=len(edges)):
                graph = {e for e, present in zip(edges, bits) if present}
                paths = [permutation_patterns(p) for p in permutations(range(n))
                         if all(tuple(sorted(pair)) in graph for pair in zip(p, p[1:]))]
                for forbidden in PATTERN_LISTS.values():
                    words = [w for w, seen in codes.items() if seen.isdisjoint(forbidden)]
                    expected = sum(seen.isdisjoint(forbidden) for seen in paths)
                    if count(words, graph, n) != expected:
                        raise AssertionError((n, m, graph, forbidden))
                    checks += 1
    print(f'All {checks} ordered products agree with direct path counts.')


if __name__ == '__main__':
    main()
