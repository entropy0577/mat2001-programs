# MAT2001 numerical methods

Python implementations of the numerical methods from MAT2001 (University of Surrey, 2022–23), written for the module's exercise sheets and coursework.

| Folder | Methods |
| --- | --- |
| `Ex sheet 2/` | LU decomposition with partial pivoting; forward and back substitution |
| `Ex sheet 3/` | Root-finding: fixed-point iteration, bisection, Newton–Raphson |
| `Ex sheet 4/` | Polynomial interpolation: Vandermonde system, Newton divided differences |
| `Ex sheet 5/` | Composite Newton–Cotes quadrature (trapezium, Simpson, Simpson 3/8) |
| `mat2001cw1/` | Tridiagonal solver (Thomas algorithm), O(n) |
| `mat2001cw2/` | Newton interpolation, Newton–Raphson convergence for the cube root of 2, low-rank SVD approximation |
| `MAT2001Coursework/` | Facial-expression classifier using a Gaussian kernel: builds and inverts the Gram matrix over training images, then classifies a test image |

## Running

Requires Python 3.10 or newer with NumPy, SciPy, SymPy, Matplotlib and Pillow:

```bash
pip install numpy scipy sympy matplotlib pillow
python mat2001cw1/main.py
```

Each script runs a worked example when executed directly.
