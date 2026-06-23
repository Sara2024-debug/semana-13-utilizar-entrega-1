"""
05_script_con_errores.py - versión corregida.

Errores corregidos:
1. Columna inexistente `litros_producidos`.
2. Paréntesis sin cerrar en el print del promedio.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

df = pd.read_csv(DATA_DIR / "produccion_leche.csv")

total = df["litros"].sum()
print("Total de leche:", total)

promedio = df["litros"].mean()
print("Promedio de leche:", promedio)

print("Script corregido y ejecutado correctamente.")
