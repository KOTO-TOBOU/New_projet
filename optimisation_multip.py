import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

def optimisation_multivariable():
    n = int(input("Entrez le nombre de variables : "))
    vars_symbols = sp.symbols(' '.join(f'x{i+1}' for i in range(n)))

    expression = input(f"Entrez votre fonction f({', '.join(str(v) for v in vars_symbols)}) : ")
    expression = expression.replace('²', '**2').replace('^', '**')

    transformations = standard_transformations + (implicit_multiplication_application,)

    # 🔹 Passer les symboles dans local_dict
    local_dict = {v.name: v for v in vars_symbols}
    f = parse_expr(expression, transformations=transformations, local_dict=local_dict)

    print("\nFonction :", f)

    gradient = [sp.diff(f, var) for var in vars_symbols]
    print("\nGradient :")
    for var, deriv in zip(vars_symbols, gradient):
        print(f"df/d{var} =", deriv)

    points_critiques = sp.solve(gradient, vars_symbols, dict=True)
    print("\nPoints critiques :")
    print(points_critiques)

    H = sp.Matrix([[sp.diff(f, vi, vj) for vj in vars_symbols] for vi in vars_symbols])
    print("\nHessienne :")
    sp.pprint(H)

    print("\nNature des points critiques :")
    for point in points_critiques:
        H_point = H.subs({v: point[v] for v in vars_symbols})
        eigenvals = H_point.eigenvals()
        vals = [v.evalf() for v in eigenvals.keys()]

        if all(v > 0 for v in vals):
            nature = "Minimum local"
        elif all(v < 0 for v in vals):
            nature = "Maximum local"
        elif any(v > 0 for v in vals) and any(v < 0 for v in vals):
            nature = "Point selle"
        else:
            nature = "Indéterminé"

        print(f"Point {point} : {nature}")

# ===== UTILISATION =====
optimisation_multivariable()