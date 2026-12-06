from comun import caudal, guardar

Q = caudal()
H = 86400.0
y = [Q[i] for i in range(13)]
MM3 = 1e6

def bloques(y, n, coefs, denom):
    total = 0.0
    for b in range(0, len(y)-1, n):
        total += n*H/denom*sum(c*v for c, v in zip(coefs, y[b:b+n+1]))
    return total

V1 = bloques(y, 1, [1, 1], 2)
V2 = bloques(y, 2, [1, 4, 1], 6)
V3 = bloques(y, 3, [1, 3, 3, 1], 8)
V4 = bloques(y, 4, [7, 32, 12, 32, 7], 90)
out = "## P4 Volumenes (h = 86.400 s)\n\n| Regla | Bloques | V [m3] | V [Mm3] |\n|---|---|---|---|\n"
for nom, bl, v in [("Trapecio", 12, V1), ("Simpson 1/3", 6, V2), ("Simpson 3/8", 4, V3), ("Newton-Cotes n=4", 3, V4)]:
    out += f"| {nom} | {bl} | {v:,.4f} | {v/MM3:,.4f} |\n"
base = 268.15*12*H
exceso = V2 - base
out += f"\n## P4.5\nVolumen base = 268,15 x 12 x 86400 = {base:,.4f} m3 = {base/MM3:.4f} Mm3\n"
out += f"Exceso = {V2/MM3:.4f} - {base/MM3:.4f} = {exceso/MM3:.4f} Mm3\n"
out += f"Exceso / Colbun (1544 Mm3) = {exceso/MM3/1544*100:.4f} %\n"
guardar("p4_resultados.md", out)
