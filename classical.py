import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize, differential_evolution

u, w = roots_legendre(360)
q = np.arccos(u)
r = np.sqrt(1 - u * u)


def score(X):
    a, b, c = X
    return w @ np.cos(q - b * r - c * np.sin(q - a * r)) / 2


if __name__ == "__main__":
    for seed in (
        [2.68, 2.82, 1.39],
        [1.0, 1.2, 1.8],
        [3.0, 3.0, 1.3],
        [0.4, 0.4, 4.0],
        [5.0, 3.0, 1.3],
        [-0.4, 0.5, 0.7],
    ):
        m = minimize(lambda x: -score(x), seed, method="BFGS", tol=1.0e-11)
        print(m.x, -m.fun)
    for k in range(3):
        m = differential_evolution(
            lambda x: -score(x),
            [(-8, 8), (-8, 8), (-8, 8)],
            seed=k,
            popsize=25,
            tol=1e-9,
        )
        print("wide", m.x, -m.fun)
