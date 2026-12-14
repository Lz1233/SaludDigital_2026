# SaludDigital2026

Proyecto Big Data para el Centro Médico Bienestar 2026. Genera y limpia datos ficticios de pacientes, los almacena en MongoDB y los consulta para producir reportes.

## Ejecutar en Windows

Abre la carpeta del proyecto en VS Code. Con MongoDB local en ejecución, prepara un entorno de Python 3.10 o superior.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Selecciona `.venv` como kernel de Jupyter y ejecuta los notebooks de `scripts/` en orden.

## Fases

1. Crear las carpetas del proyecto.
2. Definir el esquema en `data/base.csv`.
3. Generar 100 000 registros ficticios en `data/pacientes.csv`.
4. Limpiar y validar los datos, y guardar `database/pacientes_clean.csv`.
5. Cargar los registros en MongoDB, en `SaludDigital_2026.pacientes`.
6. Generar barras por servicio, distribución por sexo, histograma de edades y una tabla de montos promedio por distrito.

`reports/` contiene los resultados. Las capturas se guardan en `evidence/`, `jenkins/` y `git/`.
