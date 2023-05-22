import numpy as np
from scipy import linalg as la

def lu_solver(M, b):
    p, L, U = la.lu(M)
    # A = pLU, Ax=b => pLUx = b => (Ux = y) =>
    ptranpose = np.transpose(p) 
    c = ptranpose.dot(b)
    y=for_sub(L,c)
    x=back_sub(U,y)
    return x
    

def for_sub(L,b):
    n = len(b) 
    b[0] = b[0]/L[0,0]
    for i in range(1, n):
        b[i] = (b[i] - L[i,0:i] @ b[0:i]) / L[i,i]
    return b

def back_sub(U, b):
    n = len(b) - 1
    b[n] = b[n] / U[n, n]
    for i in range(n-1, -1, -1):
        b[i] = (b[i] - U[i, i+1 : n+1] @ b[i+1:n+1]) / U[i, i]
    return b


M = np.array([[7, -2, 1],
              [14, -7, -3],
              [-7, 11, 18]])
b = np.array([12, 17, 5])

x=lu_solver(M, b)
print(x)