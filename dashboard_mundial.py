import streamlit as st
import numpy as np
import csv

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="Simulador Mundial 2026", layout="wide")

# Datos base de equipos (Mundial 2026 - 48 Selecciones)
equipos_2026 = {
    'Argentina': {'ranking': 1, 'goles_prom': 2.4, 'posesion': 60.0, 'tiros_arco': 6.5, 'exp': 18, 'valor': 800, 'cont': 2},
    'Francia': {'ranking': 2, 'goles_prom': 2.5, 'posesion': 58.0, 'tiros_arco': 6.2, 'exp': 16, 'valor': 1100, 'cont': 3},
    'Brasil': {'ranking': 3, 'goles_prom': 2.2, 'posesion': 59.0, 'tiros_arco': 6.0, 'exp': 22, 'valor': 1000, 'cont': 2},
    'Inglaterra': {'ranking': 4, 'goles_prom': 2.4, 'posesion': 62.0, 'tiros_arco': 5.8, 'exp': 16, 'valor': 1300, 'cont': 3},
    'Belgica': {'ranking': 5, 'goles_prom': 2.0, 'posesion': 56.0, 'tiros_arco': 5.5, 'exp': 14, 'valor': 550, 'cont': 3},
    'Portugal': {'ranking': 6, 'goles_prom': 2.3, 'posesion': 58.0, 'tiros_arco': 6.0, 'exp': 9, 'valor': 950, 'cont': 3},
    'Paises Bajos': {'ranking': 7, 'goles_prom': 2.1, 'posesion': 57.0, 'tiros_arco': 5.4, 'exp': 12, 'valor': 600, 'cont': 3},
    'España': {'ranking': 8, 'goles_prom': 2.2, 'posesion': 65.0, 'tiros_arco': 5.8, 'exp': 17, 'valor': 900, 'cont': 3},
    'Croacia': {'ranking': 9, 'goles_prom': 1.8, 'posesion': 54.0, 'tiros_arco': 4.8, 'exp': 7, 'valor': 350, 'cont': 3},
    'EEUU': {'ranking': 11, 'goles_prom': 1.7, 'posesion': 52.0, 'tiros_arco': 4.5, 'exp': 12, 'valor': 320, 'cont': 1},
    'Colombia': {'ranking': 12, 'goles_prom': 1.9, 'posesion': 53.0, 'tiros_arco': 5.0, 'exp': 6, 'valor': 280, 'cont': 2},
    'Marruecos': {'ranking': 13, 'goles_prom': 1.6, 'posesion': 48.0, 'tiros_arco': 4.2, 'exp': 7, 'valor': 320, 'cont': 4},
    'Mexico': {'ranking': 14, 'goles_prom': 1.5, 'posesion': 51.0, 'tiros_arco': 4.3, 'exp': 18, 'valor': 200, 'cont': 1},
    'Uruguay': {'ranking': 15, 'goles_prom': 1.8, 'posesion': 50.0, 'tiros_arco': 4.5, 'exp': 15, 'valor': 450, 'cont': 2},
    'Alemania': {'ranking': 16, 'goles_prom': 2.2, 'posesion': 60.0, 'tiros_arco': 6.1, 'exp': 20, 'valor': 850, 'cont': 3},
    'Senegal': {'ranking': 17, 'goles_prom': 1.6, 'posesion': 49.0, 'tiros_arco': 4.0, 'exp': 4, 'valor': 280, 'cont': 4},
    'Japon': {'ranking': 18, 'goles_prom': 1.9, 'posesion': 52.0, 'tiros_arco': 4.6, 'exp': 8, 'valor': 250, 'cont': 5},
    'Suiza': {'ranking': 19, 'goles_prom': 1.5, 'posesion': 50.0, 'tiros_arco': 4.2, 'exp': 13, 'valor': 220, 'cont': 3},
    'Iran': {'ranking': 20, 'goles_prom': 1.7, 'posesion': 45.0, 'tiros_arco': 4.0, 'exp': 7, 'valor': 60, 'cont': 5},
    'Corea del Sur': {'ranking': 22, 'goles_prom': 1.6, 'posesion': 50.0, 'tiros_arco': 4.3, 'exp': 12, 'valor': 180, 'cont': 5},
    'Australia': {'ranking': 23, 'goles_prom': 1.5, 'posesion': 48.0, 'tiros_arco': 3.8, 'exp': 7, 'valor': 50, 'cont': 5},
    'Austria': {'ranking': 25, 'goles_prom': 1.8, 'posesion': 52.0, 'tiros_arco': 4.5, 'exp': 8, 'valor': 260, 'cont': 3},
    'Suecia': {'ranking': 26, 'goles_prom': 1.6, 'posesion': 50.0, 'tiros_arco': 4.2, 'exp': 13, 'valor': 300, 'cont': 3},
    'Ecuador': {'ranking': 31, 'goles_prom': 1.5, 'posesion': 48.0, 'tiros_arco': 4.0, 'exp': 5, 'valor': 180, 'cont': 2},
    'Turquia': {'ranking': 32, 'goles_prom': 1.7, 'posesion': 51.0, 'tiros_arco': 4.4, 'exp': 3, 'valor': 240, 'cont': 3},
    'Egipto': {'ranking': 33, 'goles_prom': 1.4, 'posesion': 47.0, 'tiros_arco': 3.7, 'exp': 4, 'valor': 150, 'cont': 4},
    'Argelia': {'ranking': 34, 'goles_prom': 1.6, 'posesion': 49.0, 'tiros_arco': 4.1, 'exp': 5, 'valor': 190, 'cont': 4},
    'Escocia': {'ranking': 36, 'goles_prom': 1.3, 'posesion': 46.0, 'tiros_arco': 3.5, 'exp': 9, 'valor': 210, 'cont': 3},
    'Chequia': {'ranking': 39, 'goles_prom': 1.4, 'posesion': 48.0, 'tiros_arco': 3.8, 'exp': 11, 'valor': 160, 'cont': 3},
    'Noruega': {'ranking': 42, 'goles_prom': 1.9, 'posesion': 52.0, 'tiros_arco': 4.5, 'exp': 4, 'valor': 400, 'cont': 3},
    'Canada': {'ranking': 48, 'goles_prom': 1.6, 'posesion': 49.0, 'tiros_arco': 4.0, 'exp': 3, 'valor': 220, 'cont': 1},
    'Costa de Marfil': {'ranking': 49, 'goles_prom': 1.5, 'posesion': 48.0, 'tiros_arco': 3.9, 'exp': 4, 'valor': 250, 'cont': 4},
    'Arabia Saudita': {'ranking': 53, 'goles_prom': 1.3, 'posesion': 46.0, 'tiros_arco': 3.5, 'exp': 7, 'valor': 40, 'cont': 5},
    'Paraguay': {'ranking': 56, 'goles_prom': 1.2, 'posesion': 45.0, 'tiros_arco': 3.6, 'exp': 9, 'valor': 120, 'cont': 2},
    'Sudafrica': {'ranking': 58, 'goles_prom': 1.3, 'posesion': 47.0, 'tiros_arco': 3.7, 'exp': 4, 'valor': 60, 'cont': 4},
    'Qatar': {'ranking': 59, 'goles_prom': 1.4, 'posesion': 48.0, 'tiros_arco': 3.8, 'exp': 2, 'valor': 20, 'cont': 5},
    'RD Congo': {'ranking': 63, 'goles_prom': 1.1, 'posesion': 44.0, 'tiros_arco': 3.2, 'exp': 1, 'valor': 80, 'cont': 4},
    'Ghana': {'ranking': 65, 'goles_prom': 1.3, 'posesion': 46.0, 'tiros_arco': 3.6, 'exp': 5, 'valor': 180, 'cont': 4},
    'Bosnia y Herzegovina': {'ranking': 68, 'goles_prom': 1.2, 'posesion': 45.0, 'tiros_arco': 3.4, 'exp': 1, 'valor': 90, 'cont': 3},
    'Uzbekistan': {'ranking': 70, 'goles_prom': 1.4, 'posesion': 48.0, 'tiros_arco': 3.9, 'exp': 0, 'valor': 30, 'cont': 5},
    'Irak': {'ranking': 75, 'goles_prom': 1.2, 'posesion': 44.0, 'tiros_arco': 3.3, 'exp': 1, 'valor': 20, 'cont': 5},
    'Cabo Verde': {'ranking': 77, 'goles_prom': 1.1, 'posesion': 43.0, 'tiros_arco': 3.0, 'exp': 0, 'valor': 40, 'cont': 4},
    'Panama': {'ranking': 80, 'goles_prom': 1.1, 'posesion': 42.0, 'tiros_arco': 3.1, 'exp': 2, 'valor': 25, 'cont': 1},
    'Jordania': {'ranking': 85, 'goles_prom': 1.2, 'posesion': 43.0, 'tiros_arco': 3.2, 'exp': 0, 'valor': 15, 'cont': 5},
    'Tunez': {'ranking': 88, 'goles_prom': 1.1, 'posesion': 44.0, 'tiros_arco': 3.1, 'exp': 6, 'valor': 50, 'cont': 4},
    'Curazao': {'ranking': 90, 'goles_prom': 1.0, 'posesion': 41.0, 'tiros_arco': 2.9, 'exp': 0, 'valor': 20, 'cont': 1},
    'Haiti': {'ranking': 95, 'goles_prom': 1.0, 'posesion': 40.0, 'tiros_arco': 2.8, 'exp': 1, 'valor': 10, 'cont': 1},
    'Nueva Zelanda': {'ranking': 100, 'goles_prom': 1.1, 'posesion': 42.0, 'tiros_arco': 3.0, 'exp': 3, 'valor': 20, 'cont': 6}
}

@st.cache_data
def load_data():
    X = []
    y = []
    with open("dataset_mundial_real_2026.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) # skip header
        for row in reader:
            nums = [float(x) for x in row]
            X.append(nums[:-1])
            y.append(int(nums[-1]))
            
    partidos = []
    with open("partidos_fase_grupos_2026.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) # skip header
        for row in reader:
            partidos.append({"Grupo": row[0], "Equipo_1": row[1], "Equipo_2": row[2]})
            
    return X, y, partidos

@st.cache_resource
def train_model(X, y):
    # Usaremos Random Forest, el mejor modelo para lograr el máximo de precisión
    # y evitar sobreajuste agresivo. Lo ajustamos fuertemente (n_estimators=300).
    rf = Pipeline([
        ("scaler", StandardScaler()), 
        ("rf", RandomForestClassifier(n_estimators=300, max_depth=12, random_state=42))
    ])
    rf.fit(X, y)
    
    # Calcular accuracy en el mismo set de entrenamiento para mostrar
    accuracy = rf.score(X, y) * 100
    
    return rf, accuracy

X, y, df_partidos = load_data()
model, accuracy = train_model(X, y)

st.title("🌎 Simulador Interactivo Alta Precisión: Mundial Norteamérica 2026")
st.markdown("Altera las condiciones de los **48 equipos** en tiempo real y observa cómo el algoritmo recalcula la probabilidad de victoria utilizando un modelo predictivo avanzado **Random Forest**.")

# Obtener lista de grupos
grupos = sorted(list(set([p["Grupo"] for p in df_partidos])))

# Sidebar
st.sidebar.header("1. Selección de Partido")
grupo_seleccionado = st.sidebar.selectbox("Selecciona un Grupo (A-L)", grupos)

partidos_grupo = [p for p in df_partidos if p["Grupo"] == grupo_seleccionado]
opciones_partido = [f'{p["Equipo_1"]} vs {p["Equipo_2"]}' for p in partidos_grupo]
partido_seleccionado = st.sidebar.selectbox("Selecciona el Partido", opciones_partido)

eq1_str, eq2_str = partido_seleccionado.split(" vs ")

st.sidebar.divider()
st.sidebar.header("2. Condiciones del Partido")
st.sidebar.markdown("Modifica las variables en vivo para simular escenarios alternativos (What-If).")

# Variables Equipo 1
st.sidebar.subheader(f"🔵 Variables: {eq1_str}")
dias_descanso_1 = st.sidebar.slider(f"Días de Descanso ({eq1_str})", 1, 10, 5)
victorias_1 = st.sidebar.slider(f"Victorias últimos 5 partidos ({eq1_str})", 0, 5, 2)
invicto_1 = st.sidebar.slider(f"Racha Invicto (partidos) ({eq1_str})", 0, 15, 3)
lesionados_1 = st.sidebar.number_input(f"Lesionados Titulares ({eq1_str})", min_value=0, max_value=11, value=0)
tarjetas_rojas_1 = st.sidebar.number_input(f"Tarjetas Rojas ({eq1_str})", min_value=0, max_value=4, value=0)

st.sidebar.divider()

# Variables Equipo 2
st.sidebar.subheader(f"🔴 Variables: {eq2_str}")
dias_descanso_2 = st.sidebar.slider(f"Días de Descanso ({eq2_str})", 1, 10, 5)
victorias_2 = st.sidebar.slider(f"Victorias últimos 5 partidos ({eq2_str})", 0, 5, 2)
invicto_2 = st.sidebar.slider(f"Racha Invicto (partidos) ({eq2_str})", 0, 15, 3)
lesionados_2 = st.sidebar.number_input(f"Lesionados Titulares ({eq2_str})", min_value=0, max_value=11, value=0)
tarjetas_rojas_2 = st.sidebar.number_input(f"Tarjetas Rojas ({eq2_str})", min_value=0, max_value=4, value=0)

st.header(f"⚽ {eq1_str} vs {eq2_str}")

# Obtener stats base
s1 = equipos_2026[eq1_str].copy()
s2 = equipos_2026[eq2_str].copy()

# APLICAR PENALIZACIONES EN TIEMPO REAL
# Simulamos el impacto de las tarjetas rojas y lesionados disminuyendo la posesión y efectividad
penalizacion_posesion_1 = (tarjetas_rojas_1 * 8.0) + (lesionados_1 * 2.0)
penalizacion_tiros_1 = (tarjetas_rojas_1 * 1.5) + (lesionados_1 * 0.5)

penalizacion_posesion_2 = (tarjetas_rojas_2 * 8.0) + (lesionados_2 * 2.0)
penalizacion_tiros_2 = (tarjetas_rojas_2 * 1.5) + (lesionados_2 * 0.5)

# Aplicar (evitando valores negativos extremos)
s1_posesion_real = max(s1['posesion'] - penalizacion_posesion_1, 15.0)
s1_tiros_real = max(s1['tiros_arco'] - penalizacion_tiros_1, 0.0)

s2_posesion_real = max(s2['posesion'] - penalizacion_posesion_2, 15.0)
s2_tiros_real = max(s2['tiros_arco'] - penalizacion_tiros_2, 0.0)

# Construir el vector de características para la predicción
X_match = [[
    s1['ranking'],
    s2['ranking'],
    s1['ranking'] - s2['ranking'],
    s1['goles_prom'],
    s2['goles_prom'],
    s1['goles_prom'] - s2['goles_prom'],
    s1_posesion_real,
    s1_tiros_real,
    s2_tiros_real,
    s1_tiros_real - s2_tiros_real,
    invicto_1, # PARTIDOS_INVICTO
    victorias_1, # VICTORIAS_ULTIMOS_5
    s1['exp'],
    s1['valor'],
    lesionados_1, # LESIONADOS_TITULARES
    dias_descanso_1, # DIAS_DESCANSO
    1 if s1['cont'] == 1 else 0 # LOCALIA
]]

# Gráfico de barras comparativo nativo con Streamlit
st.markdown("### Comparativa de Estadísticas Base vs Reales (Penalizadas)")
c_1, c_2, c_3 = st.columns(3)

with c_1:
    st.write("**Goles Promedio Históricos**")
    st.caption(f"{eq1_str}: {s1['goles_prom']}")
    st.progress(min(s1['goles_prom']/5.0, 1.0))
    st.caption(f"{eq2_str}: {s2['goles_prom']}")
    st.progress(min(s2['goles_prom']/5.0, 1.0))

with c_2:
    st.write("**Tiros al Arco (Tras Bajas/Rojas)**")
    st.caption(f"{eq1_str}: {s1_tiros_real:.1f} (Antes: {s1['tiros_arco']})")
    st.progress(min(s1_tiros_real/10.0, 1.0))
    st.caption(f"{eq2_str}: {s2_tiros_real:.1f} (Antes: {s2['tiros_arco']})")
    st.progress(min(s2_tiros_real/10.0, 1.0))

with c_3:
    st.write("**Posesión Proyectada (%)**")
    st.caption(f"{eq1_str}: {s1_posesion_real:.1f}% (Antes: {s1['posesion']}%)")
    st.progress(min(s1_posesion_real/100.0, 1.0))
    st.caption(f"{eq2_str}: {s2_posesion_real:.1f}% (Antes: {s2['posesion']}%)")
    st.progress(min(s2_posesion_real/100.0, 1.0))

st.divider()

# Sección de predicción
st.header("🤖 Predicción del Modelo: Random Forest")
st.markdown(f"Probabilidades de que **{eq1_str}** gane el partido frente a **{eq2_str}** bajo las condiciones establecidas.")
st.caption(f"*Rendimiento (Accuracy) del modelo ajustado: {accuracy:.2f}%*")

# Predicciones
prob_ganar = model.predict_proba(X_match)[0][1] * 100
prob_perder_empatar = 100 - prob_ganar

c1, c2 = st.columns(2)
c1.metric(f"Victoria de {eq1_str}", f"{prob_ganar:.1f}%")
c2.metric(f"Empate o Victoria de {eq2_str}", f"{prob_perder_empatar:.1f}%")

if prob_ganar > 50:
    st.success(f"**Veredicto:** El modelo indica que {eq1_str} es el favorito para ganar este encuentro bajo las condiciones actuales.")
else:
    st.error(f"**Veredicto:** El modelo indica que es poco probable que {eq1_str} logre una victoria en estas condiciones.")
