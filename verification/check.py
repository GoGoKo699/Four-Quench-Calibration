"""Compare exact three-spin evolution with normalized features and an iterative fit."""
from itertools import combinations, product
import mpmath as mp

mp.mp.dps = 55
pi = mp.pi
phases = (0, pi, -pi, 2 * pi)
states = list(product((0, 1), repeat=3))
edges = list(combinations(range(3), 2))


def f(z):
    return mp.sinc(z / 2)**2


def h(z):
    return 2 * mp.diff(f, z) / z if z else -mp.mpf(1) / 3


basis = mp.matrix([[1, f(z), mp.diff(f, z), h(z)] for z in phases])
assert abs(mp.det(basis)) > mp.mpf("0.001")
a = mp.lu_solve(basis, mp.matrix([mp.diff(f, z, 2) / 2 for z in phases]))[3]
# Order of coordinates: offsets, contrasts, drives, detunings, couplings.
truth = list(map(mp.mpf, (
    ".03", ".08", ".14", ".91", ".89", ".72", "1.1", ".9", "1.3",
    "-.4", ".32", ".7", "-.8", "0", "1.2"
)))


def signals(theta, z, t):
    b, s, g, d, v = [theta[j:j + 3] for j in range(0, 15, 3)]
    H = mp.zeros(8, 8)
    for row, x in enumerate(states):
        H[row, row] = sum(x[i] * (z + t * d[i]) for i in range(3))
        H[row, row] += sum(t * w * x[i] * x[j] for (i, j), w in zip(edges, v))
        for i in range(3):
            H[row, row ^ (4 >> i)] = g[i] * t
    probs = [abs(u)**2 for u in mp.expm(-1j * H)[:, 0]]
    assert abs(sum(probs) - 1) < mp.mpf("1e-48")

    def moment(*sites):
        return sum(p * mp.fprod(b[i] + s[i] * x[i] for i in sites)
                   for p, x in zip(probs, states))

    means = [moment(i) for i in range(3)]
    return means, [moment(i, j) - means[i] * means[j] for i, j in edges]


def invert_full_signal(theta, t):
    """Evaluate the exact signal, then apply the leading inverse."""
    reports = [signals(theta, z, t) for z in phases]
    b, k, g, d, s = [], [], [], [], []
    for i in range(3):
        coef = mp.lu_solve(basis, mp.matrix([y[0][i] for y in reports]))
        b.append(coef[0])
        k.append(coef[1] / t**2)
        d.append(coef[2] / t**3 / k[i])
        g.append(mp.sqrt(coef[3] / t**4 / k[i] - a * d[i]**2))
        s.append(k[i] / g[i]**2)
    v = [c / (-32 * t**5 * k[i] * k[j] / pi**5)
         for (i, j), c in zip(edges, reports[1][1])]
    return b + s + g + d + v


def error(theta):
    return max(abs(x - y) for x, y in zip(theta, truth))


for t in map(mp.mpf, (".01", ".001", ".0001", ".00001")):
    estimate = invert_full_signal(truth, t)
    assert error(estimate) < 8 * t
    assert estimate[-3] < 0 < estimate[-1]
    print("duration", float(t), "couplings", *map(float, estimate[-3:]))
assert error(estimate) < mp.mpf("1e-4")

# A noiseless interior instance. Degree two permits every edge on three sites.
t = mp.mpf(".001")
target = invert_full_signal(truth, t)
trial = target
for _ in range(5):
    corrected = [x + u - y for x, u, y in
                 zip(trial, target, invert_full_signal(trial, t))]
    assert error(corrected) < error(trial) / 2
    trial = corrected
assert error(trial) < mp.mpf("1e-12")
print("maximum error after five corrections", mp.nstr(error(trial), 6))
