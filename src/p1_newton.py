from comun import lluvia, guardar

def dd_tabla(x, y):
    cols = [list(y)]
    for k in range(1, len(x)):
        prev = cols[-1]
        cols.append([(prev[i+1]-prev[i])/(x[i+k]-x[i]) for i in range(len(prev)-1)])
    return cols

def newton_eval(x, coef, t):
    s, prod = 0.0, 1.0
    for c, xi in zip(coef, x):
        s += c*prod
        prod *= (t - xi)
    return s

P = lluvia()
t = 48
S = [39, 42, 45, 51, 54]
y = [P[s] for s in S]

cols = dd_tabla(S, y)
out = "## P1.1 Tabla de diferencias divididas\n\n| x_i | f[x_i] | orden 1 | orden 2 | orden 3 | orden 4 |\n|---|---|---|---|---|---|\n"
for i in range(5):
    fila = [f"{cols[k][i]:.4f}" if i < len(cols[k]) else "" for k in range(5)]
    out += f"| {S[i]} | " + " | ".join(fila) + " |\n"
prog = newton_eval(S, [c[0] for c in cols], t)
Sr = S[::-1]
colsr = dd_tabla(Sr, y[::-1])
regr = newton_eval(Sr, [c[0] for c in colsr], t)
out += f"\nP(48) progresiva = {prog:.4f} mm\nP(48) regresiva  = {regr:.4f} mm\n"
c = [cc[0] for cc in colsr]
terms = [c[0], c[1]*(t-Sr[0]), c[2]*(t-Sr[0])*(t-Sr[1]),
         c[3]*(t-Sr[0])*(t-Sr[1])*(t-Sr[2]), c[4]*(t-Sr[0])*(t-Sr[1])*(t-Sr[2])*(t-Sr[3])]
out += "Terminos regresiva: " + ", ".join(f"{v:.4f}" for v in terms) + "\n"

S6 = S + [57]
y6 = [P[s] for s in S6]
c6 = dd_tabla(S6, y6)
f5 = c6[5][0]
prod = 1.0
for xi in S: prod *= (t - xi)
err_est = f5*prod
out += f"\n## P1.3\nf[x0..x5] = {f5:.6f}\n(t-x0)...(t-x4) = {prod:.4f}\nError estimado = {err_est:.4f} mm\n"

real = 82.4
e_abs = real - regr
out += f"\n## P1.4\nError real (real - estimado) = {e_abs:.4f} mm\n|error| absoluto = {abs(e_abs):.4f} mm\nerror relativo = {abs(e_abs)/real*100:.4f} %\n"
guardar("p1_resultados.md", out)
