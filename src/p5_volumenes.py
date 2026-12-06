from comun import lluvia, guardar

P = lluvia()
A = 232e6
out = ""
V = P[96]*0.001*A
out += f"## P5.1\nV = {P[96]} mm x 0.001 m/mm x {A:,.0f} m2 = {V:,.4f} m3\nPiscinas = {V:,.4f}/2500 = {V/2500:,.4f}\n"
est, real = 82.91, 82.4
out += "\n## P5.2\n| Dia | con P(48) estimado | con P(48) real | cambio |\n|---|---|---|---|\n"
d23e, d23r = est - P[24], real - P[24]
d24e, d24r = P[72] - est, P[72] - real
out += f"| 23 jun (P(48)-P(24)) | {d23e:.4f} mm | {d23r:.4f} mm | {d23e-d23r:+.4f} mm |\n"
out += f"| 24 jun (P(72)-P(48)) | {d24e:.4f} mm | {d24r:.4f} mm | {d24e-d24r:+.4f} mm |\n"
guardar("p5_resultados.md", out)
