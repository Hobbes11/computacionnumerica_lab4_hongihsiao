from comun import lluvia, caudal, guardar

def central(f, t, h):
    return (f[t+h] - f[t-h])/(2*h)

P, Q = lluvia(), caudal()
out = "## P3.1 P'(t) con h = 3 h\n\n| t [h] | P(t+3) | P(t-3) | P'(t) [mm/h] |\n|---|---|---|---|\n"
vals = {}
for t in [6, 18, 30, 54, 78]:
    vals[t] = central(P, t, 3)
    out += f"| {t} | {P[t+3]} | {P[t-3]} | {vals[t]:.4f} |\n"
tmax = max(vals, key=vals.get)

p1h = central(P, 78, 1)
out += f"\n## P3.2\nP'(78) h=1: ({P[79]} - {P[77]})/2 = {p1h:.4f} mm/h\nP'(78) h=3: {vals[78]:.4f} mm/h\n"

A = 232e6
caudal_m3h = vals[tmax]*0.001*A
out += f"\n## P3.3\n{vals[tmax]:.4f} mm/h x 0.001 m x 232.000.000 m2 = {caudal_m3h:,.4f} m3/h\n"
out += f"(con h=1: {p1h*0.001*A:,.4f} m3/h)\n"
out += "\n## P3.4 Q'(t) con h = 1 dia\n\n| t [dias] | Q(t+1) | Q(t-1) | Q'(t) [(m3/s)/dia] |\n|---|---|---|---|\n"
dq = {}
for t in range(1, 8):
    dq[t] = central(Q, t, 1)
    out += f"| {t} | {Q[t+1]} | {Q[t-1]} | {dq[t]:.4f} |\n"
guardar("p3_resultados.md", out)
