from itertools import combinations, permutations, product
from verify import PATTERN_LISTS, permutation_patterns, word_reachability, word_patterns


def verify_graphs():
    graph_count = 0
    comparisons = 0
    for size in range(5):
        for width in range(3):
            possible_edges = tuple((u, v) for u, v in combinations(range(size), 2)
                                   if v - u <= width)
            direct = []
            for word in product(range(-width, width + 1), repeat=size):
                reachable = word_reachability(word)
                if reachable is None:
                    continue
                edges = frozenset(tuple(sorted((u, u + d))) for u, d in enumerate(word) if d)
                direct.append((word, edges, frozenset(word_patterns(reachable))))
            encoded = []
            for perm in permutations(range(size)):
                edges = frozenset(tuple(sorted(pair)) for pair in zip(perm, perm[1:]))
                if any(v - u > width for u, v in edges):
                    continue
                code = [0] * size
                for u, v in zip(perm, perm[1:]):
                    code[u] = v - u
                encoded.append((tuple(code), edges, permutation_patterns(perm)))
            for bits in product((False, True), repeat=len(possible_edges)):
                graph = frozenset(edge for edge, bit in zip(possible_edges, bits) if bit)
                graph_count += 1
                for forbidden in PATTERN_LISTS.values():
                    left = {word for word, edges, patterns in encoded
                            if edges <= graph and patterns.isdisjoint(forbidden)}
                    right = {word for word, edges, patterns in direct
                             if edges <= graph and patterns.isdisjoint(forbidden)}
                    assert left == right, (size, width, graph, forbidden)
                    comparisons += 1
    print(f'All {comparisons} exact word-set comparisons agree across {graph_count} ordered graphs (0 <= n <= 4, 0 <= m <= 2, ten forbidden lists).')


if __name__ == '__main__':
    verify_graphs()
