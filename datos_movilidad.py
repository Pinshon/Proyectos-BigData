import requests
import random
import csv
import time
from datetime import datetime

API_KEY = "pFkir0Ngyyh_yC9HbGfEdxF4G7plCO3upXx34tz0HSk"
BASE_URL = "https://revgeocode.search.hereapi.com/v1/revgeocode"

# Definir límites geográficos de Querétaro
lat_min, lat_max = 20.4, 20.8
lon_min, lon_max = -100.6, -100.2

# Archivo de salida
archivo_salida = "trafico_queretaro_04marzo_tarde.csv"

# Función para obtener datos de tráfico
def obtener_datos_trafico(lat, lon):
    url = f"{BASE_URL}?key={API_KEY}&point={lat},{lon}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Abrir archivo CSV y escribir encabezados
with open(archivo_salida, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Fecha", "Hora", "Latitud", "Longitud", "Velocidad", "Congestión", "Tiempo_5km", "Tiempo_10km"])

    # Generar 10,000 puntos
    for i in range(100):
        lat = round(random.uniform(lat_min, lat_max), 6)
        lon = round(random.uniform(lon_min, lon_max), 6)
        timestamp = datetime.now()

        datos = obtener_datos_trafico(lat, lon)
        if datos and "flowSegmentData" in datos:
            velocidad = datos["flowSegmentData"]["currentSpeed"]
            congestion = (1 - velocidad / datos["flowSegmentData"]["freeFlowSpeed"]) * 100  # Índice de congestión
            
            # Evitar división por cero
            if velocidad > 0:
                tiempo_5km = round(5 / velocidad, 2)  # Tiempo en minutos para 5 km
                tiempo_10km = round(10 / velocidad, 2)  # Tiempo en minutos para 10 km
            else:
                tiempo_5km, tiempo_10km = "NA", "NA"

            writer.writerow([timestamp.date(), timestamp.time(), lat, lon, velocidad, congestion, tiempo_5km, tiempo_10km])

        # Evitar bloqueos por exceso de peticiones
        time.sleep(0.1)

print("Datos guardados en", archivo_salida)
