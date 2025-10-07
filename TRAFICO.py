import requests
import csv
import time
import os
from datetime import datetime
import numpy as np

# Claves API
HERE_API_KEY = "pFkir0Ngyyh_yC9HbGfEdxF4G7plCO3upXx34tz0HSk" 
TOMTOM_API_KEY = "XzC1eY1kTNVpxR11uiHWB9wJjh75kCQJ"

# URLs de las APIs
TOMTOM_BASE_URL = "https://api.tomtom.com/traffic/services/4/flowSegmentData/absolute/10/json"
HERE_GEOCODE_URL = "https://revgeocode.search.hereapi.com/v1/revgeocode"

# Definir límites geográficos de Querétaro
lat_min, lat_max = 20.4, 20.8
lon_min, lon_max = -100.6, -100.2

# Elegir cuántos puntos generar
num_puntos = int(input("Ingrese la cantidad de puntos a extraer: "))

# Generar coordenadas distribuidas uniformemente
latitudes = np.linspace(lat_min, lat_max, int(np.sqrt(num_puntos)))
longitudes = np.linspace(lon_min, lon_max, int(np.sqrt(num_puntos)))
coordenadas = [(lat, lon) for lat in latitudes for lon in longitudes]

# Archivo de salida
archivo_salida = "trafico_queretaro_09marzo_tarde.csv"

# Verificar si el archivo ya existe
archivo_existe = os.path.isfile(archivo_salida)

# Función para obtener datos de tráfico de TomTom
def obtener_datos_trafico(lat, lon):
    url = f"{TOMTOM_BASE_URL}?key={TOMTOM_API_KEY}&point={lat},{lon}"
    response = requests.get(url)
    print(f"TomTom response ({lat}, {lon}):", response.status_code)
    if response.status_code == 200:
        return response.json()
    else:
        print("Error TomTom:", response.text)
    return None

# Función para obtener el nombre del lugar usando HERE Maps
def obtener_nombre_lugar(lat, lon):
    url = f"{HERE_GEOCODE_URL}?apiKey={HERE_API_KEY}&at={lat},{lon}"
    response = requests.get(url)
    print(f"HERE response ({lat}, {lon}):", response.status_code)
    if response.status_code == 200:
        datos = response.json()
        if "items" in datos and len(datos["items"]) > 0:
            return datos["items"][0]["address"]["label"]  # Nombre del lugar
    else:
        print("Error HERE:", response.text)
    return "Desconocido"

# Abrir archivo en modo "a" para agregar datos sin borrar los anteriores
with open(archivo_salida, mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Solo escribir encabezados si el archivo no existía antes
    if not archivo_existe:
        writer.writerow(["Fecha", "Hora", "Ubicación", "Velocidad", "Congestión", "Tiempo_5km", "Tiempo_10km"])

    # Iterar sobre cada punto de la malla generada
    for lat, lon in coordenadas:
        timestamp = datetime.now()

        # Obtener datos de tráfico y nombre del lugar
        datos = obtener_datos_trafico(lat, lon)
        ubicacion = obtener_nombre_lugar(lat, lon)

        if datos and "flowSegmentData" in datos:
            velocidad = datos["flowSegmentData"]["currentSpeed"]
            congestion = (1 - velocidad / datos["flowSegmentData"]["freeFlowSpeed"]) * 100  # Índice de congestión

            # Evitar división por cero
            if velocidad > 0:
                tiempo_5km = round(5 / velocidad * 60, 2)  # Tiempo en minutos para 5 km
                tiempo_10km = round(10 / velocidad * 60, 2)  # Tiempo en minutos para 10 km
            else:
                tiempo_5km, tiempo_10km = "NA", "NA"

            writer.writerow([timestamp.date(), timestamp.time(), ubicacion, velocidad, congestion, tiempo_5km, tiempo_10km])
        else:
            print(f"No se recibieron datos válidos para ({lat}, {lon})")

        # Evitar bloqueos por exceso de peticiones
        time.sleep(0.2)

print(f"Datos guardados en {archivo_salida}")
