import numpy as np
import numpy.typing as npt
import exceptions

# Authored by Rhys Ilott
# The code has complexity of O(n) due to the for loops


# Renamed to be consistent with PEP 8
def tri_diag_solver(a: npt.NDArray, b: npt.NDArray, c: npt.NDArray, r: npt.NDArray) -> npt.NDArray[any]:
    """Takes 4 vectors, 2 of length n, two of length n-1.
    Solves the system Mx = r, where M is the tri-diagonal matrix corresponding to the first 3 vectors this solution is then returned"""
    # Work on float copies so integer inputs are not truncated and the caller's arrays are left unchanged
    a, b, c, r = (np.asarray(v, dtype=float).copy() for v in (a, b, c, r))
    n = len(r)
    if not a.shape == c.shape:  # A simple sanity check to ensure a and c are the same length
        raise exceptions.NonMatchingLengthError(a, c)

    for i in range(1, n):
        omega = a[i - 1] / b[i - 1]
        b[i] = b[i] - (omega*c[i - 1])
        r[i] = r[i] - (omega*r[i - 1])
    xc = b
    xc[-1] = r[-1]/b[-1]
    for j in range(n - 2, -1, -1):
        xc[j] = (r[j] - (c[j]*xc[j + 1])) / b[j]

    return xc


# Checks if the code is being called directly or imported
if __name__ == "__main__":
    # Test inputs
    r = np.array([5, -11, 19, -25])
    z = tri_diag_solver(np.array([-4, -8, -12]), np.array([4, 5, 8, 13]), np.array([-1, -2, -3]), r)
    print(z)
