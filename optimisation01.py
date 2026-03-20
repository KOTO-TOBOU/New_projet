import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

def optimisation_complete(expression):
    x, y = sp.symbols('x y')

    # Remplacer les puissances et symboles
    expression = expression.replace('²', '**2').replace('^', '**')

    # Parser avec multiplication implicite
    transformations = standard_transformations + (implicit_multiplication_application,)
    f = parse_expr(expression, transformations=transformations)

    print("Fonction f(x,y) =", f)

    # Gradient
    fx = sp.diff(f, x)
    fy = sp.diff(f, y)
    print("\nGradient :")
    print("df/dx =", fx)
    print("df/dy =", fy)

    # Points critiques
    points_critiques = sp.solve([fx, fy], (x, y), dict=True)
    print("\nPoints critiques :")
    print(points_critiques)

    # Hessienne
    fxx = sp.diff(fx, x)
    fyy = sp.diff(fy, y)
    fxy = sp.diff(fx, y)
    print("\nHessienne :")
    print("fxx =", fxx)
    print("fyy =", fyy)
    print("fxy =", fxy)

    # Nature des points
    print("\nNature des points critiques :")
    for point in points_critiques:
        x0 = point[x]
        y0 = point[y]
        D = fxx.subs({x: x0, y: y0}) * fyy.subs({x: x0, y: y0}) - (fxy.subs({x: x0, y: y0}))**2
        fxx_val = fxx.subs({x: x0, y: y0})
        if D > 0 and fxx_val > 0:
            nature = "Minimum local"
        elif D > 0 and fxx_val < 0:
            nature = "Maximum local"
        elif D < 0:
            nature = "Point selle"
        else:
            nature = "Indéterminé"
        print(f"Point {point} : {nature}")


# ===== UTILISATION =====
fonction = input("Entrez votre fonction f(x,y) : ")
optimisation_complete(fonction)