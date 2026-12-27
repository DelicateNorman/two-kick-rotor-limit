"""Positive quadrature and parameter subdivision for the final compact box."""

from flint import arb, ctx, arb_mat
from functools import lru_cache

ctx.prec = 100
N = 128
pi = arb.pi()
center = tuple(map(arb, ["2.80653525369248", "2.88624664382383", "1.39772668449221"]))
target = arb("0.97266306581277168")
error = arb("1e-22")


def nodes():
    for k in range(N):
        v, w = arb.legendre_p_root(N, k, weight=True)
        theta = (v + 1) * pi / 2
        r = theta.sin()
        yield theta, r, w * pi * r / 4


rule = list(nodes())
assert sum(w for _, _, w in rule) < arb("1.001")
assert 8 * arb(17).exp() * arb("1.35") ** (-2 * N) / (1 - 1 / arb("1.35")) < error


def jet(V):
    a, b, c = V
    M = arb_mat(3, 3)
    g = [arb(0) for _ in range(3)]
    Q = arb(0)
    for th, r, w in rule:
        s, k = (th - a * r).sin_cos()
        S, C = (th - b * r - c * s).sin_cos()
        Q += w * C
        D = [c * r * k, -r, -s]
        for i in range(3):
            g[i] -= w * S * D[i]
            for j in range(3):
                M[i, j] -= w * C * D[i] * D[j]
        M[0, 0] -= w * S * c * r * r * s
        M[2, 0] -= w * S * r * k
        M[0, 2] -= w * S * r * k
    return Q, g, M


def local():
    value, g, M = jet(center)
    print("jet", value, g, flush=True)
    for j in (1, 2, 3):
        T = arb_mat(
            [[-M[i, k] - arb("0.04") * (i == k) for k in range(j)] for i in range(j)]
        )
        assert T.det() > 0
    assert sum(abs(x) for x in g) < arb("1.e-11")
    assert value - 3 * arb(3).sqrt() / 4096 > 0
    assert arb(44) * arb(3).sqrt() / 4096 < arb("0.02")
    assert value + error + arb("1.e-20") < target
    assert value - error > arb("0.97266306581277167")


@lru_cache(maxsize=4096)
def angles(a):
    return [(th, r, w, *(th - r * a).sin_cos()) for th, r, w in rule]


count = 0


def cover(v, h):
    global count
    count += 1
    if all(abs(x - y) + d < arb(1) / 4096 for x, y, d in zip(v, center, h)):
        return
    a, b, c = v
    u, j, k = h
    if sum(h) <= 1:
        Q = ga = gb = gc = arb(0)
        for th, r, w, s, cosine in angles(a):
            S, C = (th - b * r - c * s).sin_cos()
            Q += w * C
            ws = w * S
            ga -= ws * r * cosine
            gb += ws * r
            gc += ws * s
        L = abs(c * ga) * u + abs(gb) * j + abs(gc) * k
        # second directional derivative: bound the positive part
        m = (c + k) * u + j + k
        if (
            abs(Q) + L + arb("0.501") * (m * m + (c + k) * u * u + 2 * k * u) + error
            < arb("0.97266306581277167")
        ):
            return
    if max(h) < 2 ** (-30):
        raise ValueError((v, h))
    i = max(range(3), key=lambda idx: h[idx] * (1.5 if idx == 0 else 1.0))
    h = list(h)
    h[i] /= 2
    for sign in (1, -1):
        z = list(v)
        z[i] += sign * h[i]
        cover(z, h)


if __name__ == "__main__":
    local()
    cover([3.0, 3.0, 1.25], [1.0, 2.0, 0.75])
    print("local and compact tests passed", count)
