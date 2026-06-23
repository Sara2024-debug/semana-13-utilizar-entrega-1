# Bitácora técnica - Laboratorio avanzado Semana 13

## Datos del estudiante

- Nombre: Sara Nikol Salgado Villada
- Grupo: Grupo mañana
- Fecha: Semana 13
- Entorno utilizado: Visual Studio Code
- Sistema operativo: Windows
- Versión de Python: Python 3.x

## 1. Registro general de acciones

| Nº | Acción realizada | Comando usado | Resultado obtenido | Evidencia | Observación técnica |
|---:|---|---|---|---|---|
| 1 | Abrí el proyecto | No aplica | El proyecto cargó en VS Code | Captura 1 | Identifiqué carpetas y paneles. |
| 2 | Verifiqué Python | `python --version` | Se mostró la versión | Captura 2 | Confirmé Python instalado. |
| 3 | Instalé dependencias | `pip install -r requirements.txt` | Dependencias instaladas | Captura 3 | Se instaló pandas. |
| 4 | Verifiqué entorno | `python src/00_verificar_entorno.py` | Entorno correcto | Captura 4 | Se revisaron carpetas y librerías. |
| 5 | Exploré datos | `python src/01_explorar_datos.py` | Se mostraron archivos CSV | Captura 5 | Se identificaron columnas. |
| 6 | Analicé producción | `python src/02_analizar_produccion.py` | Indicadores calculados | Captura 6 | Se analizaron datos rurales. |
| 7 | Generé reporte | `python src/03_generar_reporte.py` | Reporte generado | Captura 7 | Se creó TXT y CSV. |
| 8 | Depuré errores | `python src/05_script_con_errores.py` | Script corregido | Captura 8 | Se corrigió columna y sintaxis. |
| 9 | Completé reto | `python src/06_reto_estudiante.py` | Dos CSV generados | Captura 9 | Reto finalizado. |

## 2. Registro de errores y depuración

| Nº | Mensaje de error | Línea aproximada | Causa identificada | Solución aplicada | Resultado después de corregir |
|---:|---|---|---|---|---|
| 1 | `KeyError: litros_producidos` | Cálculo de total | La columna no existía | Se cambió a `litros` | Total calculado |
| 2 | `SyntaxError` | Línea del promedio | Faltaba cerrar paréntesis | Se cerró el `print` | Promedio impreso |
| 3 | Reto pendiente | Script 06 | Faltaban TODO | Se completaron cálculos y CSV | Archivos generados |

## 3. Reflexión técnica final

Durante este laboratorio aprendí a usar el entorno de programación de forma más completa. No solo ejecuté scripts, sino que también revisé errores, generé reportes y completé un reto con datos reales. Recomiendo VS Code porque es gratuito, funciona con Python y permite trabajar de manera organizada con carpetas, terminal y archivos de salida.
