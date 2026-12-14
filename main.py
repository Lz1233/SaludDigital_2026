import argparse
import os
import subprocess
import sys
from pathlib import Path

import nbformat

RAIZ = Path(__file__).resolve().parent
NOTEBOOKS = (
    "1_Crear_Carpetas.ipynb",
    "2_Crear_Estructura.ipynb",
    "3_Generar_Data_Pacientes.ipynb",
    "4_Proceso_ETL.ipynb",
    "5_Loading_MongoDB.ipynb",
    "6_Reportes.ipynb",
)


def main():
    argumentos = argparse.ArgumentParser(description="Ejecuta los notebooks de SaludDigital2026.")
    argumentos.add_argument("--fase", type=int, choices=range(1, len(NOTEBOOKS) + 1))
    argumentos.add_argument("--proyecto", type=Path, default=RAIZ)
    opciones = argumentos.parse_args()
    proyecto = opciones.proyecto.resolve()
    seleccionados = NOTEBOOKS if opciones.fase is None else (NOTEBOOKS[opciones.fase - 1],)

    entorno = {**os.environ, "MPLBACKEND": "Agg"}
    for nombre in seleccionados:
        print(f"Ejecutando {nombre}", flush=True)
        notebook = nbformat.read(proyecto / "scripts" / nombre, as_version=4)
        codigo = "\n\n".join(celda.source for celda in notebook.cells if celda.cell_type == "code")
        subprocess.run([sys.executable, "-c", codigo], cwd=proyecto, env=entorno, check=True)


if __name__ == "__main__":
    main()
