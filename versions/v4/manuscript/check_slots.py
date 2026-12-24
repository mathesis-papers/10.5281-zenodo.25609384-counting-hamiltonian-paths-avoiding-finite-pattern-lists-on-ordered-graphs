"""Exhaust the decorated edge words on all ordered graphs through order four."""
from itertools import combinations, permutations, product
from verify import PATTERN_LISTS, permutation_patterns, word_patterns


def encode(n, graph):
    slots = {}
    letters = []
    width = max((sum(any(a == x and b >= y for a, b in graph)
                     for x in range(y)) for y in range(n + 1)), default=0)
    for y in range(n):
        neighbors = tuple(sorted(slots[x] for x in slots if (x, y) in graph))
        closing = tuple(slots.pop(x) for x in list(slots)
                        if not any(a == x and b > y for a, b in graph))
        opening = None
        if any(a == y for a, b in graph):
            opening = min(set(range(width)) - set(slots.values()))
            slots[y] = opening
        letters.append((neighbors, closing, opening))
    assert not slots
    return letters, width


def decode(letters):
    slots = {}
    edges = []
    for y, (neighbors, closing, opening) in enumerate(letters):
        edges.extend((slots[s], y) for s in neighbors)
        for s in closing:
            del slots[s]
        if opening is not None:
            assert opening not in slots
            slots[opening] = y
    assert not slots
    return edges


def test_labels(n, edges, marks):
    incoming, outgoing = set(), {}
    for (a, b), m in zip(edges, marks):
        if m == 0:
            continue
        x, y = (a, b) if m == 1 else (b, a)
        if x in outgoing or y in incoming:
            return None
        outgoing[x] = y
        incoming.add(y)
    if n == 0:
        return []
    if len(incoming) != n - 1:
        return None
    reach = []
    for i in range(n):
        reached = set()
        while i not in reached:
            reached.add(i)
            if i not in outgoing:
                break
            i = outgoing[i]
        reach.append(reached)
    start, = set(range(n)) - incoming
    return reach if len(reach[start]) == n else None


def main():
    graphs = decorations = checks = 0
    for n in range(5):
        pairs = list(combinations(range(n), 2))
        for mask in product(range(2), repeat=len(pairs)):
            graph = {e for e, bit in zip(pairs, mask) if bit}
            letters, width = encode(n, graph)
            edges = decode(letters)
            assert sorted(edges) == sorted(graph)
            graphs += 1
            observed = {}
            for marks in product(range(3), repeat=len(edges)):
                decorations += 1
                reach = test_labels(n, edges, marks)
                if reach is not None:
                    observed[marks] = frozenset(word_patterns(reach))
            expected = {}
            for p in permutations(range(n)):
                arcs = set(zip(p, p[1:]))
                if all(tuple(sorted(e)) in graph for e in arcs):
                    key = tuple(1 if e in arcs else 2 if e[::-1] in arcs else 0
                                for e in edges)
                    assert key not in expected
                    expected[key] = permutation_patterns(p)
            assert observed == expected
            for forbidden in PATTERN_LISTS.values():
                assert ({k for k, v in observed.items() if v.isdisjoint(forbidden)}
                        == {k for k, v in expected.items() if v.isdisjoint(forbidden)})
                checks += 1
    for n in range(4, 101):
        fan = {(0, y) for y in range(1, n)} | {(x, x+1) for x in range(1, n-1)}
        letters, width = encode(n, fan)
        assert width == 2 and set(decode(letters)) == fan
    print(f'{graphs} ordered graphs, {decorations} decorations, {checks} avoidance comparisons and 97 fan encodings agree.')


if __name__ == '__main__':
    main()
