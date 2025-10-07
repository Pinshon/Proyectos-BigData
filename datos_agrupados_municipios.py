import pandas as pd

# Cargar el archivo original
df = pd.read_csv('trafico_queretaro_08marzo_tarde.csv')  # 🔁 Cambia por tu ruta real

# Normalizar la columna de municipio
df['municipio'] = df['municipio'].str.lower().str.strip()

# Diccionario de clasificación
municipios_interes = {
    'querétaro': 'Querétaro',
    'queretaro': 'Querétaro',
    'corregidora': 'Corregidora',
    'el marqués': 'El Marqués',
    'el marques': 'El Marqués',
    'pedro escobedo': 'Pedro Escobedo'
}

# Clasificación de municipios
df['municipio_clasificado'] = df['municipio'].map(municipios_interes)
df['municipio_clasificado'] = df['municipio_clasificado'].fillna('OTROS')

# Guardar nuevo CSV con la columna clasificada
df.to_csv('datos_clasificados_por_municipio.csv', index=False)

print("✅ Archivo guardado como 'datos_clasificados_por_municipio.csv'")
