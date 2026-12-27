"""Arb enclosures for the classical two-kick score."""

from flint import arb, ctx

ctx.prec = 80
limit = arb("0.054")


def ball(left, h):
    return arb((left + h) / 2, (h - left) / 2)


def mesh(N):
    for i in range(N - 1):
        x = ball(i / N, (i + 1) / N)
        r = (1 - x * x).sqrt()
        yield x, r


def grad(a, small, x, r):
    # derivative of x sin(a r), divided by a on the first panel
    z = a * r
    if small:
        return r * z.sinc() - (x * x / r) * z.cos()
    return z.sin() - (a * x * x / r) * z.cos()


def variation(a, small, N, M):
    # d is c for a>=1, ac on the small panel.
    # phase is d*(x sin(ar) [ /a ] - asin(x)/d)
    # approximate 1/derivative with a clipped reciprocal.
    total = arb(0)
    prev = arb(0)
    tv = arb(0)
    for x, r in mesh(N):
        u = grad(a, small, x, r)
        bound = u.abs_upper() + 1 / (M * r.abs_lower())
        weight = arb(1) / max(bound, arb(0.8))
        if u.mid() < 0:
            weight = -weight
        if not (weight * bound).abs_upper() < arb("1.00000001"):
            raise ValueError
        total += weight * u - abs(weight) / (M * r)
        tv += abs(weight - prev)
        prev = weight
    tv += abs(prev)
    return ((total / (2 * N) - tv / (4 * M)) / arb("1.00000001")).lower()


def main():
    bounds = []
    assert 27633741218861 < arb.pi() * 2**43 < 27633741218862
    for i in range(512):
        q = variation(ball(i / 8, (i + 1) / 8), i < 8, 256, 24)
        if not q > limit:
            raise ValueError(("variation", i))
        bounds.append(q)
    print("all 512 variation tests pass. minimum", min(bounds))
    if variation(ball(3, 3.125), False, 256, 2) > limit:
        raise ValueError("unresolved test accepted")
    print("smaller cutoff rejected")


if __name__ == "__main__":
    main()
