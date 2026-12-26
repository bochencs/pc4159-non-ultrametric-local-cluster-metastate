"""Small exact tests for the finite identities used in PROOF-4159.md."""

from fractions import Fraction
from itertools import combinations, product


def test_contours(points):
    """Decompose the cut by plaquette adjacency and invert each piece by rays."""
    dimension = len(points[0])
    basis = [tuple(int(i == j) for i in range(dimension)) for j in range(dimension)]
    cuts = {}
    squares = {}
    for vertex in points:
        cuts[vertex] = set()
        for i, direction in enumerate(basis):
            for step in (-1, 1):
                base = vertex if step == 1 else tuple(a - b for a, b in zip(vertex, direction))
                edge = (base, i)
                cuts[vertex].add(edge)
                squares[edge] = set()
                for j, transverse in enumerate(basis):
                    if i == j:
                        continue
                    for shift in (0, -1):
                        origin = tuple(a + shift * b for a, b in zip(base, transverse))
                        squares[edge].add((origin, min(i, j), max(i, j)))

    regions = components = 0
    for size in range(len(points) + 1):
        for selection in combinations(points, size):
            edges = set()
            for vertex in selection:
                edges.symmetric_difference_update(cuts[vertex])
            recovered = set()
            regions += 1
            while edges:
                component = {edges.pop()}
                faces = set.union(*(squares[e] for e in component))
                while True:
                    new = {e for e in edges if squares[e] & faces}
                    if not new:
                        break
                    for edge in new:
                        faces.update(squares[edge])
                    component.update(new)
                    edges -= new
                # The ray is parallel to the first axis.
                inside = {v for v in points if sum(i == 0 and x[1:] == v[1:]
                                                  and x[0] >= v[0] for x, i in component) % 2}
                cut = set()
                for vertex in inside:
                    cut.symmetric_difference_update(cuts[vertex])
                assert cut == component
                recovered.symmetric_difference_update(inside)
                components += 1
            assert recovered == set(selection)
    return regions, components


def test_gauge_and_exchange():
    """Check the sign change and flagged two-copy involution on six sites."""
    site_count = 6
    # Bits encode minus spins. Exterior sites are 4 and 5 for the exchange.
    inner = 0b001111
    strong = (0b000011, 0b001100, 0b110000)
    random_terms = (0b000001, 0b100010, 0b001101, 0b101011, 0b111111)
    weights = (3, -2, 5, -1, -7)
    configurations = range(1 << site_count)
    characters = [[1 - 2 * (bin(s & a).count("1") % 2)
                   for a in configurations] for s in configurations]
    gauge_tests = 0
    for s, flip in product(configurations, repeat=2):
        for a in range(1, 1 << site_count):
            assert characters[s ^ flip][a] * characters[flip][a] == characters[s][a]
            gauge_tests += 1

    # Use exp(g_A)=2^weight to keep all two-replica activation weights rational.
    factors = {}
    for a, w in zip(random_terms, weights):
        for t in (-2, 0, 2):
            inactive = Fraction(2) ** (-2 * abs(w))
            active = Fraction(2) ** (w * t) - inactive
            assert active >= 0
            factors[a, t] = inactive, active

    masks = list(range(1 << len(random_terms)))
    swaps = {}
    for disagreement in configurations:
        for flags in masks:
            # Component of site 0, if this site is a disagreement.
            connected = disagreement & 1
            terms = strong + tuple(a for i, a in enumerate(random_terms) if (flags >> i) & 1)
            while True:
                before = connected
                for a in terms:
                    if connected & a:
                        connected |= disagreement & a
                if connected == before:
                    break
            swaps[disagreement, flags] = 0 if connected & ~inner else connected

    exchanges = nontrivial = 0
    for s, t in product(configurations, repeat=2):
        sums = {a: characters[s][a] + characters[t][a] for a in strong + random_terms}
        for flags in masks:
            flip = swaps[s ^ t, flags]
            x, y = s ^ flip, t ^ flip
            assert swaps[x ^ y, flags] == flip
            assert (x ^ flip, y ^ flip) == (s, t)
            for a in strong:
                assert sums[a] == characters[x][a] + characters[y][a]
            for i, a in enumerate(random_terms):
                enabled = (flags >> i) & 1
                assert factors[a, sums[a]][enabled] == factors[a, characters[x][a] + characters[y][a]][enabled]
            exchanges += 1
            nontrivial += bool(flip)
    return gauge_tests, exchanges, nontrivial


def test_centered_flips():
    """Try every cut and mark pattern in a 2-by-3 rectangle."""
    edges = (0b000011, 0b000110, 0b011000, 0b110000, 0b001001, 0b010010, 0b100100)
    def cut(vertices):
        return {edge for edge in edges if bin(edge & vertices).count("1") == 1}

    checks = repaired = 0
    # A marked deterministic weight is 1-1/p, here p=1/256.
    for flags in range(1 << len(edges)):
        marked = {e for i, e in enumerate(edges) if (flags >> i) & 1}
        for u in range(64):
            old = cut(u)
            removed = 0
            for e in marked & old:
                removed |= e
            while True:
                before = removed
                for e in marked:
                    if e & removed:
                        removed |= e
                if removed == before:
                    break
            v = u & ~removed
            new = cut(v)
            assert not new & marked
            count = sum(bool(e & removed) for e in marked)
            assert len(old ^ new) <= 8 * count
            for spins in range(64):
                defects = cut(spins)
                if not old <= defects:
                    continue
                # Direct evaluation of the full deterministic energy before and after.
                def exponent(state):
                    return sum((-255 if edge in marked else 1) *
                               (1 if bin(state & edge).count("1") != 1 else -1)
                               for edge in edges)
                gain = exponent(spins ^ v) - exponent(spins)
                assert gain >= 2 * (len(old) - 8 * count)
                checks += 1
                repaired += v != u
    return checks, repaired


def test_sign_correlation():
    # The midpoint grid exactly integrates these piecewise constant products.
    grid = 64
    def sign(x, y):
        x, y = x % grid, y % grid
        if x < grid // 16 or x >= 15 * grid // 16:
            return 1
        if 7 * grid // 16 <= x < 9 * grid // 16:
            return -1
        return 1 if y < grid // 4 or y >= 3 * grid // 4 else -1

    means = [Fraction(sum(sign(x, y) for y in range(grid)), grid) for x in range(grid)]
    common = []
    for delta in range(grid):
        radius = Fraction(min(delta, grid - delta), grid)
        projected = sum(means[x] * means[x - delta] for x in range(grid)) / grid
        assert projected == 2 * (max(0, Fraction(1, 8) - radius)
                                 - max(0, radius - Fraction(3, 8)))
        pairs = sum(sign(x, y) * sign(x, y - delta) for x, y in product(range(grid), repeat=2))
        common.append(Fraction(pairs, grid * grid))
        assert common[-1] == 1 - 3 * radius

    error = Fraction(1, 64)
    intervals = range(3 * grid // 16, grid // 4 + 1)
    triples = 0
    for first, second in product(intervals, repeat=2):
        assert common[first + second] + error <= -Fraction(7, 64)
        assert min(common[first], common[second]) - error >= Fraction(15, 64)
        triples += 1
    return 2 * grid, triples


if __name__ == '__main__':
    for dimensions in [(3, 3), (2, 2, 1, 2)]:
        points = list(product(*(range(n) for n in dimensions)))
        print('Grid', dimensions, 'regions and contours', test_contours(points))
    print('Gauge identities, exchanges and nontrivial exchanges', test_gauge_and_exchange())
    print('Centered flips and modified cuts', test_centered_flips())
    print('Torus correlation integrals and triple endpoint tests', test_sign_correlation())
