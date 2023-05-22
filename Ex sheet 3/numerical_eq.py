import numpy as np
import scipy as sp
import sympy as sy

def fixed_point(function, n, x0):
    x = sy.Symbol('x')
    f = sy.parsing.sympy_parser.parse_expr(function)
    f_lambda = sy.lambdify(x,f)
    xn = f_lambda(x0)
    print("value: %s, iteration: %s" % (xn, 0))
    for i in range(n-1):
        xn = f_lambda(xn)
        print("value: %s, iteration: %s" % (xn, i+1))
        
    return xn


def bisection(function, a, b, n):
    x = sy.Symbol('x')
    f = sy.parsing.sympy_parser.parse_expr(function)
    f_lambda = sy.lambdify(x,f)

    if not f_lambda(a) * f_lambda(b) < 0:
        print('ERROR')
        return
    for i in range(n):
        m = (a+b)/2
        if f_lambda(m) == 0:
            print('hit root')
            return m
        elif f_lambda(a) * f_lambda(m) > 0:
            a = m
        else:
            b = m
        print("min: %s, max: %s, iteration: %s" % (a, b, i))
    return (a,b)


def newton_raphson(function: str, n: int, x_0: float):
        x = sy.Symbol('x')
        # turns the function into a sympy object
        f = sy.parsing.sympy_parser.parse_expr(function)
        # finds the derivative
        df = f.diff()
        # allows the sympy objects to be used like traditional functions
        f_lambda = sy.lambdify(x, f)
        df_lambda = sy.lambdify(x, df)
        #first guess
        x_n = x_0 - (f_lambda(x_0) / df_lambda(x_0))
        print("value: %s, iteration: %s" % (x_n, 0))
        for i in range(n-1):
            x_n = x_n - (f_lambda(x_n) / df_lambda(x_n))
            print("value: %s, iteration: %s" % (x_n, i+1))
        return x_n



fixed_point("1 + 1/x + 1/x**2", 20, 1.8)
bisection("x - 1 - 1/x - 1/x**2",1.75,2,10)
newton_raphson("x-1 - 1/x - 1/x**2", 10, 1.8)