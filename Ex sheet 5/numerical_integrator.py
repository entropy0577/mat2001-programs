import numpy as np
import sympy as sy

def newton_cotes(f_lambda, a, b, n):
    coef=np.array ( [ [ 1 / 2 , 1 / 2 , 0 , 0 ] , [ 1 / 6 , 4 / 6 , 1 / 6 , 0 ] , [ 1 / 8 , 3 / 8 , 3 / 8 , 1 / 8 ] ] )

    I = 0
    for i in range(n+1):
        x= a + i *(b-a)/n
        I += f_lambda(x) * coef[n-1, i]*(b-a)
    return I



def approx_integral(function, a, b, n, t):
    x = sy.Symbol('x')
    f = sy.parsing.sympy_parser.parse_expr(function)
    f_lambda = sy.lambdify(x,f)

    s = (b-a)/t
    L = 0
    for i in range(t):
        a_l = a + s*i
        b_l = a_l + s

        L += newton_cotes(f_lambda, a_l, b_l, n)
    return L



x= approx_integral("exp(x)",2,11,3,3)

print(x)

