import subprocess
import sys
import os
from datetime import datetime
import argparse

def run_command(cmd, log_file):
    print(f"Ejecutando: {cmd}")
    result = subprocess.run(cmd, shell=True, stdout=log_file, stderr=subprocess.STDOUT)
    if result.returncode != 0:
        print(f"Error ejecutando: {cmd}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Pipeline completo NYC Taxi")
    parser.add_argument("--year", type=int, required=True, help="Año de los datos")
    parser.add_argument("--month", type=int, required=True, help="Mes (1-12)")
    args = parser.parse_args()

    log_filename = f"execution_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(log_filename, 'w') as log:
        # 1. Ingesta
        run_command(f"python ingestion/dlt_ingest.py {args.year} {args.month}", log)
        
        # 2. Cambiar al directorio dbt y ejecutar
        os.chdir("transformation/dbt_project")
        run_command("dbt deps", log)
        run_command("dbt seed --target blue", log)   # si hubiera seeds
        run_command("dbt run --target blue", log)
        run_command("dbt test --target blue", log)
        run_command("dbt run-operation publish --args '{}' --target green", log)
        os.chdir("../..")
    
    print(f"Pipeline completado con éxito. Log guardado en {log_filename}")
    print(f"Resultados en output/nyc_taxi.duckdb, esquema dbt_green")

if __name__ == "__main__":
    main()