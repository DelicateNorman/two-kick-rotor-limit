import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize


def engine(n):
    j = np.arange(n)
    v = (j[1:]) / np.sqrt((2 * j[1:] - 1) * (2 * j[1:] + 1))
    x, U = eigh_tridiagonal(np.zeros(n), v)
    omega = -0.5j * j * (j + 1)

    def obj(X):
        a, b, s, t = X
        pre = U[0] * np.exp(1j * a * x)
        u = U @ pre * np.exp(s * omega)
        y = np.exp(1j * b * x) * (U.T @ u)
        z = (U @ y) * np.exp(t * omega)
        az = np.r_[0, v * z[:-1]] + np.r_[v * z[1:], 0]
        score = np.vdot(z, az).real
        dt = 2 * np.vdot(az, z * omega).real
        by = U.T @ (az * np.exp(-t * omega))
        db = 2 * np.vdot(by, 1j * x * y).real
        bu = U @ (by * np.exp(-1j * b * x))
        ds = 2 * np.vdot(bu, u * omega).real
        da = 2 * np.vdot(bu * np.exp(-s * omega), U @ (1j * x * pre)).real
        return -score, -np.array([da, db, ds, dt])

    return obj


if __name__ == "__main__":
    obj = engine(120)
    ref = [0.9741, 3.2930, 0.2419 * 2 * np.pi, (0.3042 - 0.2419) * 2 * np.pi]
    print("paper", obj(ref))
    for seed in [
        ref,
        [2, 5, 0.55, 0.24],
        [3, 9, 0.3, 0.1],
        [1, 10, 1.5, 0.13],
        [5, 12, 0.05, 0.085],
        [1, -4, 0.9, -0.39],
    ]:
        m = minimize(obj, seed, jac=True, method="BFGS", tol=1e-10)
        print(m.x, -m.fun)
