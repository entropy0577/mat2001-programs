import numpy as np
import numpy.typing as npt
import typing as tp
import sympy as sy
import math



# two lists used over a dictionary due to dictionaries being unordered in python <= 3.6
class MathFunc:
    cuberoot2 = 2 ** (1/3)
     

    # calculates the difference quotient recursively 
    def dif_quot(self, x_list: npt.ArrayLike, y_list: npt.ArrayLike, count: int) -> float:
        if count <= 0:
            return y_list[0]
        else:
            return (self.dif_quot(x_list[1:], y_list[1:], count-1) - self.dif_quot(x_list[:-1], y_list[:-1], count-1)) / (x_list[count] - x_list[0])

    # implements the difference quotient function to return all the needed coeficents.
    def newton_interp(self, x_list :npt.ArrayLike, y_list: npt.ArrayLike) -> tp.Iterator[float]:
        for i in range(len(x_list) + 1):
            yield self.dif_quot(x_list[:(i+1)],y_list[:(i+1)], len(x_list[:i]) - 1)
    
    def newton_raphson(self, function: str, n: int, x_0: float):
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
        for i in range(n - 1):  # the first step above counts as iteration 1, giving n in total
            x_n = x_n - (f_lambda(x_n) / df_lambda(x_n))
        return x_n



    def decimal_comp(self, f: float):
        count = 0
        for i,j in zip(str(f), str(self.cuberoot2)):
            if i != j:
                break
            count += 1
        return count