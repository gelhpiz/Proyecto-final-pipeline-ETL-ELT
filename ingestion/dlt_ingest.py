import os
import requests
import sys

def download_taxi_data(year: int, month: int, base_dir: str = "bronze"):
    output_dir = os.path.join(base_dir, f"nyc_taxi/yellow_tripdata/year={year}/month={month:02d}")
    os.makedirs(output_dir, exist_ok=True)
    dest_file = os.path.join(output_dir, f"yellow_tripdata_{year}-{month:02d}.parquet")
    if os.path.exists(dest_file):
        print(f"El archivo ya existe: {dest_file}. Omitiendo descarga.")
        return dest_file
    url = f"https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_{year}-{month:02d}.parquet"
    print(f"Descargando {url} -> {dest_file}")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(dest_file, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print("Descarga completada.")
    return dest_file

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python dlt_ingest.py <año> <mes>")
        sys.exit(1)
    year = int(sys.argv[1])
    month = int(sys.argv[2])
    download_taxi_data(year, month)