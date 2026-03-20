import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
import matplotlib.pyplot as plt
import numpy as np

def optimisation_multivariable_graph():
    # 🔹 Choix du nombre de variables
    n = int(input("Entrez le nombre de variables : "))
    vars_symbols = sp.symbols(' '.join(f'x{i+1}' for i in range(n)))

    # 🔹 Saisie de la fonction
    expression = input(f"Entrez votre fonction f({', '.join(str(v) for v in vars_symbols)}) : ")
    expression = expression.replace('²', '**2').replace('^', '**')

    # 🔹 Parser avec multiplication implicite
    transformations = standard_transformations + (implicit_multiplication_application,)
    local_dict = {v.name: v for v in vars_symbols}
    f = parse_expr(expression, transformations=transformations, local_dict=local_dict)

    print("\nFonction :", f)

    # 🔹 Gradient
    gradient = [sp.diff(f, var) for var in vars_symbols]
    print("\nGradient :")
    for var, deriv in zip(vars_symbols, gradient):
        print(f"df/d{var} =", deriv)

    # 🔹 Points critiques
    points_critiques = sp.solve(gradient, vars_symbols, dict=True)
    print("\nPoints critiques :")
    print(points_critiques)

    # 🔹 Hessienne
    H = sp.Matrix([[sp.diff(f, vi, vj) for vj in vars_symbols] for vi in vars_symbols])
    print("\nHessienne :")
    sp.pprint(H)

    # 🔹 Nature des points critiques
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

    # 🔹 Graphiques pour 1 ou 2 variables seulement
    if n == 1:
        x1_vals = np.linspace(-10, 10, 400)
        f_lambd = sp.lambdify(vars_symbols[0], f, 'numpy')
        y_vals = f_lambd(x1_vals)
        plt.plot(x1_vals, y_vals, label="f(x1)")
        for p in points_critiques:
            plt.scatter(float(p[vars_symbols[0]]), float(f_lambd(float(p[vars_symbols[0]]))), color='red')
        plt.xlabel('x1')
        plt.ylabel('f(x1)')
        plt.title("Optimisation 1 variable")
        plt.legend()
        plt.grid()
        plt.show()
    elif n == 2:
        x1_vals = np.linspace(-10, 10, 100)
        x2_vals = np.linspace(-10, 10, 100)
        X1, X2 = np.meshgrid(x1_vals, x2_vals)
        f_lambd = sp.lambdify(vars_symbols, f, 'numpy')
        Z = f_lambd(X1, X2)
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(X1, X2, Z, cmap='viridis', alpha=0.7)
        for p in points_critiques:
            ax.scatter(float(p[vars_symbols[0]]), float(p[vars_symbols[1]]),
                       float(f_lambd(float(p[vars_symbols[0]]), float(p[vars_symbols[1]]))),
                       color='red', s=50)
        ax.set_xlabel('x1')
        ax.set_ylabel('x2')
        ax.set_zlabel('f(x1,x2)')
        plt.title("Optimisation 2 variables")
        plt.show()
    else:
        print("\nGraphique non disponible pour plus de 2 variables.")

# ===== UTILISATION =====
optimisation_multivariable_graph()