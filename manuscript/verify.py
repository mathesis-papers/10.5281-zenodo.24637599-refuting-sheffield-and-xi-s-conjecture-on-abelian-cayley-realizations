from itertools import combinations, permutations


def check_icosahedron():
    upper = [f'u{index}' for index in range(5)]
    lower = [f'v{index}' for index in range(5)]
    vertices = ['p', 'q', *upper, *lower]
    edges = set()
    for index in range(5):
        edges.update(frozenset(pair) for pair in (
            ('p', upper[index]), ('q', lower[index]),
            (upper[index], upper[(index + 1) % 5]),
            (lower[index], lower[(index + 1) % 5]),
            (upper[index], lower[index]),
            (upper[index], lower[(index - 1) % 5]),
        ))
    if len(edges) != 30 or any(len(edge) != 2 for edge in edges):
        raise ValueError('Expected 30 unordered edges without loops')
    print('Icosahedral graph: vertex, neighbors, induced edges')
    for vertex in vertices:
        neighbors = [other for other in vertices if frozenset((vertex, other)) in edges]
        count = sum(frozenset(pair) in edges for pair in combinations(neighbors, 2))
        if (len(neighbors), count) != (5, 5):
            raise ValueError(f'Incorrect local counts at {vertex}')
        print(f'{vertex:6}  {len(neighbors):9}  {count:13}')
    print('All 12 vertices have local counts (5, 5).')
    return vertices, edges


def compose(left, right):
    return tuple(left[index] for index in right)


def inverse(permutation):
    return tuple(permutation.index(index) for index in range(4))


def check_alternating_group(vertices, edges):
    group = [p for p in permutations(range(4))
             if sum(p[left] > p[right] for left, right in combinations(range(4), 2)) % 2 == 0]
    identity = tuple(range(4))
    cycle_123 = (1, 2, 0, 3)
    cycle_124 = (1, 3, 2, 0)
    connection_set = {cycle_123, inverse(cycle_123), cycle_124, inverse(cycle_124),
                      compose(cycle_123, cycle_124)}
    if len(group) != 12 or len(connection_set) != 5 or identity in connection_set:
        raise ValueError('Incorrect alternating group or connection set')
    if not connection_set.issubset(group) or {inverse(s) for s in connection_set} != connection_set:
        raise ValueError('Connection set must be inverse-closed in the group')

    def adjacent(left, right):
        return compose(inverse(left), right) in connection_set

    reached = {identity}
    frontier = {identity}
    while frontier:
        frontier = {compose(vertex, step) for vertex in frontier for step in connection_set} - reached
        reached |= frontier
    if reached != set(group):
        raise ValueError('The connection set does not generate A4')

    print('\nA4 Cayley graph: vertex (one-line notation), neighbors, induced edges')
    for vertex in group:
        neighbors = [candidate for candidate in group if adjacent(vertex, candidate)]
        count = sum(adjacent(*pair) for pair in combinations(neighbors, 2))
        if (len(neighbors), count) != (5, 5):
            raise ValueError(f'Incorrect local counts at {vertex}')
        print(f'{"".join(str(index + 1) for index in vertex):6}  {len(neighbors):9}  {count:13}')
    print('The graph is connected and all 12 vertices have local counts (5, 5).')

    images = ('1234', '2143', '2314', '3124', '2431', '4132', '3412',
              '1423', '4321', '3241', '1342', '4213')
    correspondence = dict(zip(vertices, (tuple(int(digit) - 1 for digit in image)
                                         for image in images), strict=True))
    if set(correspondence.values()) != set(group):
        raise ValueError('The displayed map is not a bijection')
    for pair in combinations(vertices, 2):
        if adjacent(*(correspondence[vertex] for vertex in pair)) != (frozenset(pair) in edges):
            raise ValueError(f'The displayed map does not preserve adjacency for {pair}')
    print('The displayed bijection preserves adjacency and nonadjacency.')


if __name__ == '__main__':
    check_alternating_group(*check_icosahedron())
