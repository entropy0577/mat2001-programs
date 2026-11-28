from math_func import MathFunc
import numpy as np

def main():
    y = MathFunc()
    test = list(y.newton_interp([-3, -1, 0, 1, 2], [262, 6, 1, 6, 57]))[1:]
    
    print(test)
    # the same answers are obtained

    A = [[4,5,1,3],[1,3,2,4],[5,7,6,9],[11,12,4,1]]
    B = [[4,5,1,3],[7,9,8,5],[1,8,1,3]]

    print(np.linalg.eig(A))
    print(np.asarray(B) @ np.asarray(A))
    # new line for clarity
    print('')
    # SVD of B
    i, j, k = np.linalg.svd(B)
    j[2] = 0
    # creates the diagonal matrix with right dimension
    j = np.hstack([np.diag(j), np.asarray([[0,0,0]]).transpose()])

    # np.linalg.svd returns V^T already, so no transpose is needed
    print(i @ j @ k)
    
    z = y.newton_raphson('x**3 - 2', 4, 2)

    l = y.decimal_comp(z)

    print('the first %s digits agree' % (l - 1))

    # fprime of u = 12 so we would expect rapid convergence. This means only a few iterations will be required to acheive a very high level of accuracy, meaning the real value and the approximation will agree for many digits.

if __name__ == "__main__":
    main()
