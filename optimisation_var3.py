import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

def optimisation_complete_3var(expression):
    x, y, z = sp.symbols('x y z')

    # Remplacer puissances et symboles
    expression = expression.replace('²', '**2').replace('^', '**')

    # Parser avec multiplication implicite
    transformations = standard_transformations + (implicit_multiplication_application,)
    f = parse_expr(expression, transformations=transformations)

    print("Fonction f(x,y,z) =", f)

    # Gradient
    fx = sp.diff(f, x)
    fy = sp.diff(f, y)
    fz = sp.diff(f, z)
    print("\nGradient :")
    print("df/dx =", fx)
    print("df/dy =", fy)
    print("df/dz =", fz)

    # Points critiques
    points_critiques = sp.solve([fx, fy, fz], (x, y, z), dict=True)
    print("\nPoints critiques :")
    print(points_critiques)

    # Hessienne
    fxx = sp.diff(fx, x)
    fyy = sp.diff(fy, y)
    fzz = sp.diff(fz, z)
    fxy = sp.diff(fx, y)
    fxz = sp.diff(fx, z)
    fyz = sp.diff(fy, z)

    H = sp.Matrix([[fxx, fxy, fxz],
                   [fxy, fyy, fyz],
                   [fxz, fyz, fzz]])

    print("\nHessienne :")
    sp.pprint(H)

    # Nature des points (approximation via valeurs propres numériques)
    print("\nNature des points critiques :")
    for point in points_critiques:
        H_point = H.subs({x: point[x], y: point[y], z: point[z]})
        eigenvals = H_point.eigenvals()
        vals = [v.evalf() for v in eigenvals.keys()]  # <-- conversion en flottants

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
fonction = input("Entrez votre fonction f(x,y,z) : ")
optimisation_complete_3var(fonction)