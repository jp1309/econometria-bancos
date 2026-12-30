"""Construye datos/panel_bancos.csv desde el repositorio jp1309/bancos.
Uso: python preparar_datos.py [ruta o URL de master_data]"""
import sys
import numpy as np, pandas as pd
R = sys.argv[1] if len(sys.argv) > 1 else "https://raw.githubusercontent.com/jp1309/bancos/main/master_data"
b = pd.read_parquet(R + "/balance.parquet", columns=["banco", "fecha", "codigo", "valor"])
b = b[b.codigo.isin(["1", "11", "14", "21", "3", "2101", "210305", "210310"])].astype({"codigo": str, "banco": str})
w = b.pivot(index=["banco", "fecha"], columns="codigo", values="valor").rename(columns={
    "1": "activos", "11": "fondos_disponibles", "14": "cartera", "21": "depositos", "3": "patrimonio"})
# Denominador del indicador oficial de liquidez: a la vista + a plazo hasta 90 días
w["depositos_cp"] = w[["2101", "210305", "210310"]].sum(axis=1)
w = w.drop(columns=["2101", "210305", "210310"])
c = pd.read_parquet(R + "/camel.parquet").astype({"codigo": str, "banco": str})
c = c[c.codigo.isin(["LIQ", "SOL", "MOR_TOT", "ROA"])].pivot(index=["banco", "fecha"], columns="codigo", values="valor")
c = c.rename(columns={"LIQ": "liquidez", "SOL": "solvencia", "MOR_TOT": "morosidad", "ROA": "roa"})
print(c.describe().round(4))
w = w.join(c).reset_index()
w.columns.name = None
w.to_csv("datos/panel_bancos.csv", index=False)
dif = (w.fondos_disponibles / w.depositos_cp - w.liquidez).abs()
print("Diferencia con el indicador oficial, nov-2025:", dif[w.fecha == "2025-11-30"].max(), "| toda la muestra, proporción con dif > 0.001:", (dif > .001).mean())
print(w.shape, w.fecha.min(), w.fecha.max(), w.duplicated(["banco", "fecha"]).sum())
