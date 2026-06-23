"""
06_reto_estudiante.py - reto avanzado resuelto.

Resultado:
- reportes/reto_ventas_por_producto.csv
- reportes/reto_maiz_por_finca.csv
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reportes"
REPORT_DIR.mkdir(exist_ok=True)

ventas = pd.read_csv(DATA_DIR / "ventas_productos.csv")
maiz = pd.read_csv(DATA_DIR / "cosecha_maiz.csv")

ventas["precio_unitario_cop"] = pd.to_numeric(ventas["precio_unitario_cop"], errors="coerce")
ventas["cantidad"] = pd.to_numeric(ventas["cantidad"], errors="coerce")
ventas_validas = ventas.dropna(subset=["precio_unitario_cop", "cantidad"]).copy()
ventas_validas["valor_total_cop"] = ventas_validas["cantidad"] * ventas_validas["precio_unitario_cop"]

ventas_por_producto = (
    ventas_validas.groupby("producto")["valor_total_cop"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
ventas_por_producto.to_csv(REPORT_DIR / "reto_ventas_por_producto.csv", index=False, encoding="utf-8")

maiz["kilos_cosechados"] = pd.to_numeric(maiz["kilos_cosechados"], errors="coerce")
maiz_valido = maiz.dropna(subset=["kilos_cosechados"]).copy()

maiz_por_finca = (
    maiz_valido.groupby("finca")["kilos_cosechados"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
maiz_por_finca.to_csv(REPORT_DIR / "reto_maiz_por_finca.csv", index=False, encoding="utf-8")

print("Reto completado correctamente.")
print("Archivo generado: reportes/reto_ventas_por_producto.csv")
print("Archivo generado: reportes/reto_maiz_por_finca.csv")
