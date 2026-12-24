from itertools import combinations, permutations, product


PATTERN_LISTS = {
    'unrestricted': (),
    'empty pattern': ((),),
    'singleton pattern': ((1,),),
    '12': ((1, 2),),
    '21': ((2, 1),),
    '123': ((1, 2, 3),),
    '132': ((1, 3, 2),),
    '1234': ((1, 2, 3, 4),),
    '123 and 132': ((1, 2, 3), (1, 3, 2)),
    '1234567': (tuple(range(1, 8)),),
}
PATTERNS = sorted({pattern for patterns in PATTERN_LISTS.values() for pattern in patterns})


def permutation_patterns(permutation):
    return frozenset(
        pattern for pattern in PATTERNS
        if any(type_pattern(subsequence) == pattern
               for subsequence in combinations(permutation, len(pattern)))
    )


def type_pattern(subsequence):
    return tuple(sorted(subsequence).index(value) + 1 for value in subsequence)


def word_reachability(word):
    if not word:
        return ()
    size = len(word)
    if word.count(0) != 1:
        return None
    targets = {value: value + jump for value, jump in enumerate(word) if jump}
    if any(not 0 <= target < size for target in targets.values()):
        return None
    starts = set(range(size)) - set(targets.values())
    if len(starts) != 1:
        return None
    reachable = [{value} for value in range(size)]
    for value, target in targets.items():
        reachable[value].add(target)
    for middle in range(size):
        for current in range(size):
            if middle in reachable[current]:
                reachable[current].update(reachable[middle])
    if len(reachable[next(iter(starts))]) != size:
        return None
    return reachable


def word_patterns(reachable):
    for pattern in PATTERNS:
        for increasing_values in combinations(range(len(reachable)), len(pattern)):
            vertices = tuple(increasing_values[rank - 1] for rank in pattern)
            if all(second in reachable[first] for first, second in zip(vertices, vertices[1:])):
                yield pattern
                break


def permutation_codes(jump_bound, size):
    codes = {}
    for permutation in permutations(range(size)):
        edges = tuple(zip(permutation, permutation[1:]))
        if any(abs(second - first) > jump_bound for first, second in edges):
            continue
        word = [0] * size
        for first, second in edges:
            word[first] = second - first
        key = tuple(word)
        if key in codes:
            raise AssertionError(('noninjective encoding', jump_bound, permutation))
        codes[key] = permutation_patterns(permutation)
    return codes


def direct_word_test(jump_bound, size):
    codes = {}
    for word in product(range(-jump_bound, jump_bound + 1), repeat=size):
        reachable = word_reachability(word)
        if reachable is not None:
            codes[word] = frozenset(word_patterns(reachable))
    return codes


def main():
    comparisons = 0
    print('Exact word-set comparisons: 0 <= m <= 2 and 0 <= n <= 6.')
    print('Forbidden lists: ' + '; '.join(PATTERN_LISTS))
    print('m n ' + ' '.join(f'[{name}]' for name in PATTERN_LISTS))
    for jump_bound in range(3):
        for size in range(7):
            direct = direct_word_test(jump_bound, size)
            encoded = permutation_codes(jump_bound, size)
            if direct != encoded:
                raise AssertionError(('word set or pattern incidence differs', jump_bound, size))
            counts = []
            for patterns in PATTERN_LISTS.values():
                first = {word for word, seen in encoded.items() if seen.isdisjoint(patterns)}
                second = {word for word, seen in direct.items() if seen.isdisjoint(patterns)}
                if first != second:
                    raise AssertionError((jump_bound, size, patterns))
                counts.append(len(first))
                comparisons += 1
            print(jump_bound, size, *counts)
    print(f'All {comparisons} comparisons agree.')


if __name__ == '__main__':
    main()
