import requests
import pandas as pd
from datetime import datetime, timedelta

# 🔑 Tu API Key de Outscraper
API_KEY = 'ZTAzZDcwODRhNjE1NDUyODk1MDA1ZWNlYjM4MWQ2YTV8ZWRiMWUyNzE1Nw'
url = "https://api.app.outscraper.com"

# 📍 Municipios base
municipios = ["Querétaro", "Corregidora", "El Marqués", "Pedro Escobedo", "San Juan del Río"]

# ➗ Generar todas las combinaciones origen-destino (25 en total)
rutas = [(origen, destino) for origen in municipios for destino in municipios]

# ⏰ Turnos con intervalos de 15 minutos
turnos = {
    "matutino": ("06:00", "09:00"),
    "vespertino": ("14:00", "18:00"),
    "nocturno": ("19:00", "22:00")
}

def generar_intervalos(hora_inicio, hora_fin, intervalo_min=15):
    h_inicio = datetime.strptime(hora_inicio, "%H:%M")
    h_fin = datetime.strptime(hora_fin, "%H:%M")
    intervalos = []
    while h_inicio < h_fin:
        intervalos.append(h_inicio.strftime("%H:%M"))
        h_inicio += timedelta(minutes=intervalo_min)
    return intervalos

# Generar horarios para cada turno
horarios_por_turno = {turno: generar_intervalos(inicio, fin) for turno, (inicio, fin) in turnos.items()}

# 📅 8 días de datos (para superar 10,000 registros)
hoy = datetime.today()
fechas = [(hoy - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(8)]

# 📦 Datos recolectados
datos_trafico = []

# 🔄 Solicitudes
total_esperado = len(rutas) * len(fechas) * sum(len(horas) for horas in horarios_por_turno.values())
print(f"Total de registros esperados: {total_esperado}\n")

for origen, destino in rutas:
    for fecha in fechas:
        for turno, horas in horarios_por_turno.items():
            for hora in horas:
                datetime_str = f"{fecha}T{hora}:00"
                url = "https://api.app.outscraper.com/maps/traffic-time"
                params = {
                    "origin": origen,
                    "destination": destino,
                    "datetime": datetime_str,
                }
                headers = {
                    "X-API-KEY": API_KEY,
                }
                response = requests.get(url, headers=headers, params=params)
                if response.status_code == 200:
                    data = response.json()
                    if 'data' in data and data['data']:
                        duracion_segundos = data['data'][0].get('duration_seconds')
                        distancia_metros = data['data'][0].get('distance_meters')
                        datos_trafico.append({
                            "origen": origen,
                            "destino": destino,
                            "fecha": fecha,
                            "hora": hora,
                            "turno": turno,
                            "duracion_min": duracion_segundos / 60 if duracion_segundos else None,
                            "distancia_km": distancia_metros / 1000 if distancia_metros else None
                        })
                else:
                    print(f"Error ({response.status_code}): {response.text}")

# 📊 Convertir y guardar
df = pd.DataFrame(datos_trafico)
df.to_csv("datos_trafico_10400.csv", index=False)
print("✅ Datos guardados en 'datos_trafico_10400.csv'")
