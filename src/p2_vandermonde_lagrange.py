import math
from comun import caudal, guardar

def resolver(A, b):
    n = len(b)
    M = [fila[:] + [b[i]] for i, fila in enumerate(A)]
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(M[i][k]))
        M[k], M[p] = M[p], M[k]
        for i in range(k+1, n):
            f = M[i][k]/M[k][k]
            for j in range(k, n+1):
                M[i][j] -= f*M[k][j]
    x = [0.0]*n
    for i in range(n-1, -1, -1):
        x[i] = (M[i][n] - sum(M[i][j]*x[j] for j in range(i+1, n)))/M[i][i]
    return x

def lagrange(xs, ys, t):
    s = 0.0
    for i in range(len(xs)):
        L = 1.0
        for j in range(len(xs)):
            if j != i: L *= (t - xs[j])/(xs[i] - xs[j])
        s += ys[i]*L
    return s

Q = caudal()
out = ""
xs = [0, 1, 2, 3]; ys = [Q[x] for x in xs]
A = [[x**3, x**2, x, 1] for x in xs]
a3, a2, a1, a0 = resolver(A, ys)
out += "## P2.1 Sistema de Vandermonde (columnas: t^3, t^2, t, 1)\n\n"
for fila, y in zip(A, ys): out += f"{fila} | {y}\n"
out += f"\na3 = {a3:.4f}\na2 = {a2:.4f}\na1 = {a1:.4f}\na0 = {a0:.4f}\n"
P3 = lambda t: a3*t**3 + a2*t**2 + a1*t + a0

t = 2.5
out += f"\n## P2.2\nP3(2.5) Vandermonde = {P3(t):.4f} m3/s\nP3(2.5) Lagrange = {lagrange(xs, ys, t):.4f} m3/s\n"
for i in range(4):
    L = 1.0
    for j in range(4):
        if j != i: L *= (t - xs[j])/(xs[i] - xs[j])
    out += f"L{i}(2.5) = {L:.4f}\n"

A_, B_, C_ = 3*a3, 2*a2, a1
disc = B_**2 - 4*A_*C_
r1 = (-B_ + math.sqrt(disc))/(2*A_)
r2 = (-B_ - math.sqrt(disc))/(2*A_)
out += f"\n## P2.3\nP3'(t) = {A_:.4f} t^2 + {B_:.4f} t + {C_:.4f}\ndisc = {disc:.4f}\nraices: t = {r1:.4f}, t = {r2:.4f}\n"
def fecha(t):
    h = 24*t
    d = int(h//24); hh = h - 24*d
    return f"{22+d} jun, {int(hh):02d}:{int(round((hh-int(hh))*60)):02d} (GMT)"
for r in (r1, r2):
    out += f"t={r:.4f}: P3''={2*A_*r+B_:.4f} -> {'maximo' if 2*A_*r+B_ < 0 else 'minimo'}, P3(t)={P3(r):.4f}\n"
ts = r1 if 2*A_*r1+B_ < 0 else r2
out += f"t* = {ts:.4f} dias -> {fecha(ts)}\nP3(t*) = {P3(ts):.4f} m3/s\n"

x2 = [1, 2, 3]; y2 = [Q[x] for x in x2]
A2 = [[x**2, x, 1] for x in x2]
b2, b1, b0 = resolver(A2, y2)
t2 = -b1/(2*b2)
P2 = lambda t: b2*t**2 + b1*t + b0
out += f"\n## P2.4\nP2(t) = {b2:.4f} t^2 + {b1:.4f} t + {b0:.4f}\nP2'(t)=0 -> t* = {t2:.4f} dias -> {fecha(t2)}\nP2(t*) = {P2(t2):.4f} m3/s\n"
guardar("p2_resultados.md", out)
