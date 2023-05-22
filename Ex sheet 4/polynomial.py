import numpy as np
import sympy as sy

def vandermonde(x,y):
    V = np.vander(x, len(x), increasing=True)
    Vinv = np.linalg.inv(V)

    z = Vinv@y
    z = np.round(z, decimals=8)

    p = np.polynomial.Polynomial(z)

    return p

def newton(x,y):
    for i in range(len(x) + 1):
        yield dif_quot(x[:(i+1)],y[:(i+1)], len(x[:i]) - 1)


def dif_quot(x_list, y_list, count) -> float:
    if count <= 0:
        return y_list[0]
    else:
        return (dif_quot(x_list[1:], y_list[1:], count-1) - dif_quot(x_list[:-1], y_list[:-1], count-1)) / (x_list[count] - x_list[0])
    
def newton_poly(xli, y):
    coeff = list(newton(xli,y))[1:]
    expr = "{x0}+".format(x0=str(coeff[0]))
    for i in range(1,len(coeff)):
        expr += str(coeff[i]) + "*"
        for j in range(len(xli[0:i])):
            temp = "(x-{x0})".format(x0=str(xli[j]))
            if not j == len(xli[0:i]) - 1:
                temp+="*"
            
            expr += temp
            
        expr+= "+"
    expr = expr[:-1]
    print(expr)
    x = sy.Symbol('x')
    my_poly = sy.polys.polytools.poly_from_expr(expr)
    return my_poly    

x = newton_poly([-3, -1, 0, 1, 2], [262, 6, 1, 6, 57])
print(x)
