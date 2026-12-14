from pathlib import Path

import pandas as pd

from scripts.mongodb_config import abrir_pacientes

RAIZ = Path(__file__).resolve().parents[1]
REPORTES = (
    "pacientes_atendidos_por_servicio.png",
    "distribución_por_sexo.png",
    "distribución_de_edades.png",
    "promedio_de_montos_por_distrito.png",
)


def main():
    originales = pd.read_csv(RAIZ / "data" / "pacientes.csv")
    limpios = pd.read_csv(RAIZ / "database" / "pacientes_clean.csv")

    if len(originales) != 100_000 or not 0 < len(limpios) < len(originales):
        raise RuntimeError("La cantidad de registros generados o limpios es incorrecta.")
    if limpios.isna().any().any() or not limpios["id_paciente"].is_unique:
        raise RuntimeError("Hay valores nulos o identificadores duplicados en el CSV limpio.")
    if not limpios["edad"].between(0, 120).all() or not limpios["monto"].ge(0).all():
        raise RuntimeError("Hay edades o montos fuera del rango admitido.")
    pd.to_datetime(limpios["fecha_atencion"], format="%Y-%m-%d", errors="raise")

    with abrir_pacientes() as pacientes:
        total = pacientes.count_documents({})
        if total != len(limpios):
            raise RuntimeError(f"{pacientes.full_name} contiene {total} documentos y se esperaban {len(limpios)}.")

    for archivo in REPORTES:
        ruta = RAIZ / "reports" / archivo
        with ruta.open("rb") as reporte:
            if reporte.read(8) != bytes.fromhex("89504e470d0a1a0a"):
                raise RuntimeError(f"El archivo {archivo} no es un PNG válido.")

    print(f"Validación correcta. {len(limpios):,} pacientes y {len(REPORTES)} reportes.")


if __name__ == "__main__":
    main()
