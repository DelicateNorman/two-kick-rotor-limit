"""Ball certificates for finite quantum controls. All inputs are decimal strings."""

from flint import arb, acb, ctx

ctx.prec = 800


def apply_x(v):
    z = [acb(0) for _ in range(len(v) + 1)]
    for j, c in enumerate(v):
        t = c / (2 * j + 1)
        if j:
            z[j - 1] += j * t
        z[j + 1] += (j + 1) * t
    return z


def kick(v, k):
    t = v.copy()
    z = v.copy()
    b = arb(1)
    for m in range(1, 1500):
        b *= abs(k) / m
        if b < arb("1e-30"):
            return z, b, m - 1
        t = apply_x(t)
        z.append(acb(0))
        for j in range(len(t)):
            t[j] *= acb(0, k / m)
            z[j] += t[j]
    raise ValueError("Taylor budget exceeded")


def wait(v, s):
    return [c * acb(0, -s * (j * (j + 1) // 2)).exp() for j, c in enumerate(v)]


def case(a, b, s, t, fraction=False):
    a, b, s, t = map(arb, (a, b, s, t))
    if fraction:
        s *= 2 * arb.pi()
        t *= 2 * arb.pi()
    c, e, i = kick([acb(1)], a)
    d, f, j = kick(wait(c, s), b)
    z = wait(d, t)
    M = sum(
        x.conjugate() * y / (2 * n + 1) for n, (x, y) in enumerate(zip(z, apply_x(z)))
    )
    err = e + (1 + e) * f
    ans = M.real + arb(0, (2 + err) * err)
    print("orders", i, j, "orientation", ans.str(23), flush=True)
    return ans


if __name__ == "__main__":
    ref = case(".9741", "3.293", ".2419", ".0623", True)
    mid = case(".991133251", "53.9541185", "1.71420024", ".0257180531")
    high = case("25", "249", ".1074", ".0056")
    assert ref > arb(".9077") and ref < arb(".9078")
    assert mid > arb(".96675886") and mid < arb(".96675887")
    assert high > arb(".9703")
    assert not high > arb(".971")
