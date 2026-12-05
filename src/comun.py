import csv, os
DATA = os.path.join(os.path.dirname(__file__), "..", "data")
RES = os.path.join(os.path.dirname(__file__), "..", "results")

def lluvia():
    d = {}
    for r in csv.DictReader(open(os.path.join(DATA, "lluvia_talca.csv"))):
        if r["P_mm"] != "":
            d[int(r["t_h"])] = float(r["P_mm"])
    return d

def caudal():
    return {int(r["t_dias"]): float(r["Q_m3_s"])
            for r in csv.DictReader(open(os.path.join(DATA, "caudal_maule.csv")))}

def guardar(nombre, texto):
    os.makedirs(RES, exist_ok=True)
    open(os.path.join(RES, nombre), "w", encoding="utf-8").write(texto)
    print(texto)
    