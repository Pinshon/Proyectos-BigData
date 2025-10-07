import os
import pandas as pd
import numpy as np
from dash import Dash, dcc, html, Input, Output, callback
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# =============================================================================
# 1. EXTRACCIÓN Y CARGA DE DATOS - ESPECÍFICO PARA TUS COLUMNAS
# =============================================================================

class TrafficDataLoader:
    """Clase para manejar la extracción y carga de datos"""
    
    def __init__(self, carpeta="datos_trafico"):
        self.carpeta = carpeta
        self.raw_data = None
        
    def cargar_datos(self):
        """Carga todos los CSV de la carpeta"""
        try:
            # Crear directorios necesarios
            os.makedirs("data_lake", exist_ok=True)
            os.makedirs("data_warehouse", exist_ok=True)
            
            if not os.path.exists(self.carpeta):
                print(f"⚠️ Creando carpeta {self.carpeta}...")
                os.makedirs(self.carpeta, exist_ok=True)
                return self._generar_datos_ejemplo()
                
            archivos_csv = [os.path.join(self.carpeta, f) for f in os.listdir(self.carpeta) 
                           if f.endswith(".csv")]
            
            if not archivos_csv:
                print("📁 No hay archivos CSV, generando datos de ejemplo...")
                return self._generar_datos_ejemplo()
            
            print(f"📂 Cargando {len(archivos_csv)} archivos...")
            df_list = []
            for f in archivos_csv:
                try:
                    df_temp = pd.read_csv(f)
                    print(f"   ✅ {os.path.basename(f)}: {len(df_temp)} registros")
                    df_list.append(df_temp)
                except Exception as e:
                    print(f"   ❌ Error leyendo {f}: {e}")
            
            if not df_list:
                print("❌ No se pudieron cargar archivos, generando datos de ejemplo...")
                return self._generar_datos_ejemplo()
                
            self.raw_data = pd.concat(df_list, ignore_index=True)
            
            # Verificar que tenemos las columnas esperadas
            columnas_esperadas = ['Fecha', 'Hora', 'Ubicación', 'Velocidad', 'Congestión', 'Tiempo_5km', 'Tiempo_10km']
            columnas_faltantes = [col for col in columnas_esperadas if col not in self.raw_data.columns]
            
            if columnas_faltantes:
                print(f"⚠️ Columnas faltantes: {columnas_faltantes}")
                print("🔄 Generando datos de ejemplo con estructura correcta...")
                return self._generar_datos_ejemplo()
            
            print(f"✅ Datos cargados correctamente: {len(self.raw_data)} registros")
            print("📊 Estructura de datos:")
            print(f"   - Fecha: {self.raw_data['Fecha'].dtype}")
            print(f"   - Hora: {self.raw_data['Hora'].dtype}")
            print(f"   - Ubicación: {self.raw_data['Ubicación'].dtype}")
            print(f"   - Velocidad: {self.raw_data['Velocidad'].dtype}")
            print(f"   - Congestión: {self.raw_data['Congestión'].dtype}")
            print(f"   - Tiempo_5km: {self.raw_data['Tiempo_5km'].dtype}")
            print(f"   - Tiempo_10km: {self.raw_data['Tiempo_10km'].dtype}")
            
            # Guardar datos consolidados
            self.raw_data.to_csv("data_lake/trafico_raw.csv", index=False)
            print("💾 Datos guardados en data_lake/trafico_raw.csv")
            
            return self.raw_data
            
        except Exception as e:
            print(f"❌ Error cargando datos: {e}")
            return self._generar_datos_ejemplo()
    
    def _generar_datos_ejemplo(self):
        """Genera datos de ejemplo con la estructura correcta"""
        print("🔄 Generando datos de tráfico de ejemplo...")
        
        np.random.seed(42)
        n_registros = 5000
        
        # Generar fechas realistas (últimos 30 días)
        fechas_base = [datetime.now().date() - timedelta(days=x) for x in range(30)]
        fechas = np.random.choice(fechas_base, n_registros)
        
        # Generar horas realistas (formato HH:MM)
        horas = [f"{h:02d}:{m:02d}" for h, m in zip(
            np.random.randint(6, 22, n_registros),  # Horas entre 6 AM y 10 PM
            np.random.randint(0, 60, n_registros)   # Minutos
        )]
        
        data = {
            'Fecha': fechas,
            'Hora': horas,
            'Ubicación': np.random.choice([
                'Av. Universidad Querétaro', 'Blvd. Bernardo Quintana Querétaro',
                'Av. Corregidora Corregidora', 'Carretera Libre a Celaya El Marqués',
                'Av. 5 de Febrero Querétaro', 'Calle Pedro Escobedo Pedro Escobedo',
                'Anillo Vial Fray Junípero Serra Querétaro', 'Av. Paseo de la República'
            ], n_registros),
            'Velocidad': np.random.uniform(5, 80, n_registros).round(1),
            'Congestión': np.random.uniform(0.1, 1.0, n_registros).round(2),
            'Tiempo_5km': np.random.uniform(8, 45, n_registros).round(1),
            'Tiempo_10km': np.random.uniform(15, 80, n_registros).round(1)
        }
        
        self.raw_data = pd.DataFrame(data)
        os.makedirs("data_lake", exist_ok=True)
        self.raw_data.to_csv("data_lake/trafico_raw.csv", index=False)
        print(f"✅ Datos de ejemplo generados: {len(self.raw_data)} registros")
        
        return self.raw_data

# =============================================================================
# 2. PROCESAMIENTO Y TRANSFORMACIÓN - ESPECÍFICO PARA TUS COLUMNAS
# =============================================================================

class TrafficDataProcessor:
    """Clase para procesar y transformar datos con tu estructura"""
    
    def __init__(self, df):
        self.df = df.copy()
        self.procesar_datos()
    
    def procesar_datos(self):
        """Aplica todas las transformaciones necesarias"""
        print("🔄 Procesando datos...")
        
        # 1. Crear Fecha_Hora unificada
        self.df['Fecha_Hora'] = pd.to_datetime(
            self.df['Fecha'].astype(str) + ' ' + self.df['Hora'].astype(str),
            errors='coerce'
        )
        
        # 2. Eliminar registros con Fecha_Hora inválida
        original_len = len(self.df)
        self.df = self.df.dropna(subset=['Fecha_Hora'])
        if len(self.df) < original_len:
            print(f"⚠️ Eliminados {original_len - len(self.df)} registros con fecha/hora inválida")
        
        # 3. Extraer componentes de fecha/hora
        self.df['Dia_Semana'] = self.df['Fecha_Hora'].dt.day_name()
        self.df['Mes'] = self.df['Fecha_Hora'].dt.month_name()
        self.df['Hora_Num'] = self.df['Fecha_Hora'].dt.hour
        
        # 4. Clasificar municipios
        self.df["Municipio"] = self.df["Ubicación"].apply(self._clasificar_municipio)
        
        # 5. Clasificar franja horaria
        self.df["Franja_Horaria"] = self.df["Hora_Num"].apply(self._clasificar_horario)
        
        # 6. Clasificar nivel de congestión
        self.df["Nivel_Congestion"] = self.df["Congestión"].apply(self._clasificar_congestion)
        
        # 7. Clasificar nivel de velocidad
        self.df["Nivel_Velocidad"] = self.df["Velocidad"].apply(self._clasificar_velocidad)
        
        # 8. Calcular métricas adicionales
        self.df["Ratio_Tiempo"] = self.df["Tiempo_10km"] / self.df["Tiempo_5km"]
        self.df["Eficiencia_Viaje"] = self.df["Velocidad"] / (self.df["Congestión"] + 0.1)  # Evitar división por cero
        
        # 9. Asegurar tipos de datos numéricos
        columnas_numericas = ['Velocidad', 'Congestión', 'Tiempo_5km', 'Tiempo_10km']
        for col in columnas_numericas:
            self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
        
        # 10. Guardar datos procesados
        os.makedirs("data_warehouse", exist_ok=True)
        self.df.to_csv("data_warehouse/trafico_procesado.csv", index=False)
        
        print(f"✅ Datos procesados: {len(self.df)} registros")
        print(f"🏙️ Municipios encontrados: {self.df['Municipio'].unique().tolist()}")
        print(f"🕐 Franjas horarias: {self.df['Franja_Horaria'].unique().tolist()}")
    
    def _clasificar_municipio(self, ubicacion):
        """Clasifica la ubicación en municipios"""
        ubicacion = str(ubicacion).lower()
        if "querétaro" in ubicacion:
            return "Querétaro"
        elif "corregidora" in ubicacion:
            return "Corregidora"
        elif "el marqués" in ubicacion or "el marques" in ubicacion:
            return "El Marqués"
        elif "pedro escobedo" in ubicacion:
            return "Pedro Escobedo"
        else:
            return "OTROS"
    
    def _clasificar_horario(self, hora):
        """Clasifica la hora en franjas horarias"""
        if 6 <= hora < 10:
            return "Matutino (6:00-9:59)"
        elif 10 <= hora < 14:
            return "Mediodía (10:00-13:59)"
        elif 14 <= hora < 18:
            return "Vespertino (14:00-17:59)"
        elif 18 <= hora < 22:
            return "Nocturno (18:00-21:59)"
        else:
            return "Madrugada (22:00-5:59)"
    
    def _clasificar_congestion(self, valor):
        """Clasifica el nivel de congestión"""
        if valor < 0.3:
            return "Baja"
        elif valor < 0.7:
            return "Media"
        else:
            return "Alta"
    
    def _clasificar_velocidad(self, velocidad):
        """Clasifica el nivel de velocidad"""
        if velocidad < 20:
            return "Muy Lenta"
        elif velocidad < 40:
            return "Lenta"
        elif velocidad < 60:
            return "Moderada"
        else:
            return "Rápida"

# =============================================================================
# 3. DASHBOARD INTERACTIVO
# =============================================================================

# Inicializar pipeline de datos
print("🚀 Iniciando Pipeline de Datos...")
loader = TrafficDataLoader()
raw_df = loader.cargar_datos()
processor = TrafficDataProcessor(raw_df)
df = processor.df

print(f"📊 Dataset final: {len(df)} registros")

# Crear aplicación Dash
app = Dash(__name__)
app.title = "Sistema Inteligente de Monitoreo de Tráfico - Querétaro"

# CSS personalizado
styles = {
    'metric-box': {
        'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'borderRadius': '10px',
        'padding': '15px',
        'textAlign': 'center',
        'color': 'white',
        'fontWeight': 'bold',
        'margin': '5px',
        'boxShadow': '0 4px 8px rgba(0,0,0,0.1)',
        'fontSize': '12px',
        'flex': '1'
    }
}

# Layout del dashboard
app.layout = html.Div([
    # Header
    html.Div([
        html.H1("🚦 Sistema Inteligente de Monitoreo de Tráfico - Querétaro", 
                style={'textAlign': 'center', 'color': '#2C3E50', 'marginBottom': 10}),
        html.P("Análisis en Tiempo Real de Velocidad, Congestión y Tiempos de Viaje", 
               style={'textAlign': 'center', 'color': '#7F8C8D', 'fontSize': 16}),
    ], style={'backgroundColor': '#f8f9fa', 'padding': '20px', 'borderRadius': '10px', 'marginBottom': '20px'}),
    
    # Filtros
    html.Div([
        html.Div([
            html.Label("🏙️ Municipio:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
            dcc.Dropdown(
                id='dropdown-municipio',
                options=[{'label': 'TODOS', 'value': 'TODOS'}] + 
                        [{'label': m, 'value': m} for m in sorted(df['Municipio'].unique())],
                value='TODOS',
                clearable=False
            )
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            html.Label("🕐 Franja Horaria:", style={'fontWeight': 'bold', 'marginBottom': '5px'}),
            dcc.Dropdown(
                id='dropdown-franja',
                options=[{'label': 'TODAS', 'value': 'TODAS'}] + 
                        [{'label': f, 'value': f} for f in sorted(df['Franja_Horaria'].unique())],
                value='TODAS',
                clearable=False
            )
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
    ], style={'margin': '20px 0'}),
    
    # KPI Metrics
    html.Div([
        html.Div(id='kpi-velocidad', style=styles['metric-box']),
        html.Div(id='kpi-congestion', style=styles['metric-box']),
        html.Div(id='kpi-tiempo-5km', style=styles['metric-box']),
        html.Div(id='kpi-tiempo-10km', style=styles['metric-box']),
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'gap': '10px', 'margin': '20px 0'}),
    
    # Primera fila de gráficos
    html.Div([
        html.Div([
            dcc.Graph(id='grafica-velocidad-congestion')
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            dcc.Graph(id='grafica-evolucion-temporal')
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
    ]),
    
    # Segunda fila de gráficos
    html.Div([
        html.Div([
            dcc.Graph(id='grafica-comparativa-municipios')
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            dcc.Graph(id='grafica-heatmap-horario')
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
    ]),
    
    # Tercera fila
    html.Div([
        html.Div([
            dcc.Graph(id='grafica-tiempos-viaje')
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
        
        html.Div([
            dcc.Graph(id='grafica-distribucion-velocidad')
        ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px'}),
    ]),
    
], style={'padding': '20px', 'fontFamily': 'Arial, sans-serif'})

# =============================================================================
# 4. CALLBACKS PARA INTERACTIVIDAD
# =============================================================================

@app.callback(
    [Output('kpi-velocidad', 'children'),
     Output('kpi-congestion', 'children'),
     Output('kpi-tiempo-5km', 'children'),
     Output('kpi-tiempo-10km', 'children'),
     Output('grafica-velocidad-congestion', 'figure'),
     Output('grafica-evolucion-temporal', 'figure'),
     Output('grafica-comparativa-municipios', 'figure'),
     Output('grafica-heatmap-horario', 'figure'),
     Output('grafica-tiempos-viaje', 'figure'),
     Output('grafica-distribucion-velocidad', 'figure')],
    [Input('dropdown-municipio', 'value'),
     Input('dropdown-franja', 'value')]
)
def update_dashboard(municipio_seleccionado, franja_seleccionada):
    # Aplicar filtros
    filtered_df = df.copy()
    if municipio_seleccionado != 'TODOS':
        filtered_df = filtered_df[filtered_df['Municipio'] == municipio_seleccionado]
    if franja_seleccionada != 'TODAS':
        filtered_df = filtered_df[filtered_df['Franja_Horaria'] == franja_seleccionada]
    
    # Calcular KPIs
    velocidad_promedio = f"💨 Velocidad\n{filtered_df['Velocidad'].mean():.1f} km/h"
    congestion_promedio = f"🚗 Congestión\n{filtered_df['Congestión'].mean():.1%}"
    tiempo_5km = f"⏱️ 5km\n{filtered_df['Tiempo_5km'].mean():.1f} min"
    tiempo_10km = f"⏱️ 10km\n{filtered_df['Tiempo_10km'].mean():.1f} min"
    
    # 1. Gráfico de velocidad vs congestión
    fig_velocidad_congestion = px.scatter(
        filtered_df, x='Congestión', y='Velocidad', color='Municipio',
        title='📊 Relación entre Velocidad y Congestión',
        labels={'Congestión': 'Nivel de Congestión', 'Velocidad': 'Velocidad (km/h)'},
        opacity=0.6
    )
    fig_velocidad_congestion.update_layout(height=400)
    
    # 2. Evolución temporal de congestión
    evolucion_data = filtered_df.groupby('Fecha')['Congestión'].mean().reset_index()
    fig_evolucion = px.line(
        evolucion_data, x='Fecha', y='Congestión',
        title='📈 Evolución Temporal de la Congestión',
        labels={'Congestión': 'Congestión Promedio', 'Fecha': 'Fecha'}
    )
    fig_evolucion.update_layout(height=400, hovermode='x unified')
    
    # 3. Comparativa entre municipios
    if municipio_seleccionado == 'TODOS':
        comparativa_data = df.groupby('Municipio').agg({
            'Velocidad': 'mean',
            'Congestión': 'mean',
            'Tiempo_5km': 'mean'
        }).reset_index()
        
        fig_comparativa = px.bar(
            comparativa_data, x='Municipio', y=['Velocidad', 'Congestión'],
            title='🏙️ Comparativa entre Municipios',
            barmode='group',
            labels={'value': 'Valor Promedio', 'variable': 'Métrica'}
        )
    else:
        comparativa_data = filtered_df.groupby('Franja_Horaria').agg({
            'Velocidad': 'mean',
            'Congestión': 'mean'
        }).reset_index()
        
        fig_comparativa = px.bar(
            comparativa_data, x='Franja_Horaria', y=['Velocidad', 'Congestión'],
            title=f'🕐 Métricas por Franja Horaria - {municipio_seleccionado}',
            barmode='group',
            labels={'value': 'Valor Promedio', 'variable': 'Métrica'}
        )
    fig_comparativa.update_layout(height=400)
    
    # 4. Heatmap de congestión
    try:
        heatmap_data = filtered_df.groupby(['Dia_Semana', 'Franja_Horaria'])['Congestión'].mean().unstack()
        dias_orden = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        heatmap_data = heatmap_data.reindex(dias_orden)
        
        fig_heatmap = px.imshow(
            heatmap_data, 
            title='🔥 Heatmap: Congestión por Día y Franja Horaria',
            color_continuous_scale='RdYlGn_r',
            aspect="auto"
        )
        fig_heatmap.update_layout(height=400)
    except:
        fig_heatmap = px.bar(title='⚠️ No hay datos suficientes para el heatmap')
        fig_heatmap.update_layout(height=400)
    
    # 5. Tiempos de viaje
    tiempos_data = filtered_df[['Tiempo_5km', 'Tiempo_10km']].mean().reset_index()
    tiempos_data.columns = ['Tipo_Viaje', 'Tiempo_Promedio']
    fig_tiempos = px.bar(
        tiempos_data, x='Tipo_Viaje', y='Tiempo_Promedio', 
        color='Tipo_Viaje',
        title='⏰ Tiempos Promedio de Viaje',
        labels={'Tiempo_Promedio': 'Minutos'},
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig_tiempos.update_layout(height=400)
    
    # 6. Distribución de velocidad
    fig_dist_velocidad = px.histogram(
        filtered_df, x='Velocidad', nbins=20,
        title='📈 Distribución de Velocidades',
        labels={'Velocidad': 'Velocidad (km/h)'},
        color_discrete_sequence=['#2E86AB']
    )
    fig_dist_velocidad.update_layout(height=400, bargap=0.1)
    
    return (velocidad_promedio, congestion_promedio, tiempo_5km, tiempo_10km,
            fig_velocidad_congestion, fig_evolucion, fig_comparativa, fig_heatmap, 
            fig_tiempos, fig_dist_velocidad)

# =============================================================================
# 5. EJECUCIÓN
# =============================================================================

if __name__ == '__main__':
    print("🎯 Dashboard listo! Abre http://127.0.0.1:8050 en tu navegador")
    app.run(debug=True, port=8050)