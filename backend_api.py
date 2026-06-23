from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import csv
import numpy as np
import pandas as pd
import time
import random
import urllib.request
import json
from datetime import datetime, timedelta

NATIONAL_TEAMS = {
    "Argentina": "Argentina", "Austria": "Austria", "France": "Francia", "Iraq": "Irak",
    "Norway": "Noruega", "Senegal": "Senegal", "Algeria": "Argelia", "Jordan": "Jordania",
    "England": "Inglaterra", "Morocco": "Marruecos", "Tunisia": "Tunez", "Colombia": "Colombia",
    "Scotland": "Escocia", "Egypt": "Egipto", "South Africa": "Sudafrica", "Ecuador": "Ecuador",
    "Netherlands": "Paises Bajos", "Croatia": "Croacia", "Uzbekistan": "Uzbekistan",
    "New Zealand": "Nueva Zelanda", "Haiti": "Haiti", "Panama": "Panama", "Brazil": "Brasil",
    "Czechia": "Chequia", "Ivory Coast": "Costa de Marfil", "Saudi Arabia": "Arabia Saudita",
    "South Korea": "Corea del Sur", "Qatar": "Qatar", "Paraguay": "Paraguay", "DR Congo": "RD Congo",
    "Germany": "Alemania", "Cape Verde": "Cabo Verde", "Canada": "Canada", "Ghana": "Ghana",
    "Switzerland": "Suiza", "Sweden": "Suecia", "Spain": "España", "Iran": "Iran",
    "Japan": "Japon", "Belgium": "Belgica", "Australia": "Australia", "Mexico": "Mexico",
    "Portugal": "Portugal", "Bosnia & Herzegovina": "Bosnia y Herzegovina", "Uruguay": "Uruguay",
    "Curacao": "Curazao", "USA": "EEUU", "Turkey": "Turquia", "United States": "EEUU",
    "Chile": "Chile", "Peru": "Peru", "Bolivia": "Bolivia", "Venezuela": "Venezuela", "Italy": "Italia"
}

def format_date_to_local(date_str):
    try:
        dt = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        # UTC-4 (approximate for Chile)
        dt_local = dt - timedelta(hours=4)
        return dt_local.strftime("%H:%M")
    except Exception:
        return "00:00"


from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier

# --- DATOS BASE MUNDIAL 2026 ---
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

app = FastAPI(title="Mundial 2026 API")

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = None
accuracy = 0.0
partidos_fixture = []

# Funciones de Soporte Real-Time (ESPN API)
def get_live_upcoming_matches():
    try:
        from datetime import datetime
        today_str = datetime.now().strftime("%Y%m%d")
        url = f'https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world/scoreboard?dates={today_str}-20260719'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req)
        data = json.loads(res.read())
        upcoming = []
        for event in data.get('events', []):
            if event['status']['type']['state'] == 'pre':
                comps = event['competitions'][0]['competitors']
                eq1_espn = comps[0]['team']['displayName']
                eq2_espn = comps[1]['team']['displayName']
                eq1 = NATIONAL_TEAMS.get(eq1_espn, eq1_espn)
                eq2 = NATIONAL_TEAMS.get(eq2_espn, eq2_espn)
                upcoming.append((eq1, eq2))
        return upcoming if upcoming else []
    except Exception as e:
        print("Error fetching scoreboard:", e)
        return []

def get_team_motivations():
    # Devuelve un dict con el factor de motivación. 
    motivations = {}
    try:
        req = urllib.request.Request('https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world/standings', headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req)
        data = json.loads(res.read())
        for group in data.get('children', []):
            standings = group['standings']['entries']
            for entry in standings:
                team_espn = entry['team']['displayName']
                team = NATIONAL_TEAMS.get(team_espn, team_espn)
                stats = {s['name']: s['value'] for s in entry['stats']}
                points = stats.get('points', 0)
                games_played = stats.get('gamesPlayed', 0)
                
                # Si jugó 2 partidos y tiene 6 puntos, ya clasificó y jugará con suplentes
                if games_played == 2 and points == 6:
                    motivations[team] = 0.7 # 30% menos de fuerza
                # Si jugó 2 partidos y tiene 0 puntos, ya está eliminado
                elif games_played == 2 and points == 0:
                    motivations[team] = 0.8 # Juegan por el honor, pero desmotivados
                else:
                    motivations[team] = 1.0 # Motivación normal
        return motivations
    except Exception as e:
        print("Error fetching standings for motivation:", e)
        return {}

def get_team_stats(team_name):
    # Try exact match in equipos_2026 dict
    if team_name in equipos_2026:
        s = equipos_2026[team_name].copy()
        s['Equipo'] = team_name
        return s
        
    # Try lowercase/contains
    for eq_key, stats in equipos_2026.items():
        if eq_key.lower() in team_name.lower() or team_name.lower() in eq_key.lower():
            s = stats.copy()
            s['Equipo'] = eq_key
            return s
            
    return None

def initialize_model():
    global model, accuracy, partidos_fixture
    X = []
    y = []
    with open("dataset_mundial_real_2026.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) 
        for row in reader:
            nums = [float(x) for x in row]
            X.append(nums[:-1])
            y.append(int(nums[-1]))
    
    with open("partidos_fase_grupos_2026.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            partidos_fixture.append(row)
            
    rf = Pipeline([
        ("scaler", StandardScaler()), 
        ("rf", RandomForestClassifier(n_estimators=300, max_depth=12, random_state=42))
    ])
    rf.fit(X, y)
    model = rf
    accuracy = rf.score(X, y) * 100

initialize_model()

class PredictRequest(BaseModel):
    equipo_1: str
    equipo_2: str
    dias_descanso_1: int
    dias_descanso_2: int
    victorias_1: int
    victorias_2: int
    invicto_1: int
    invicto_2: int
    lesionados_1: int
    lesionados_2: int
    tarjetas_rojas_1: int
    tarjetas_rojas_2: int

@app.get("/api/init")
def get_init_data():
    return {
        "accuracy": accuracy,
        "equipos": equipos_2026,
        "partidos": partidos_fixture
    }

@app.post("/api/predict")
def predict_match(req: PredictRequest):
    if req.equipo_1 not in equipos_2026 or req.equipo_2 not in equipos_2026:
        raise HTTPException(status_code=400, detail="Equipo no encontrado")
        
    s1 = equipos_2026[req.equipo_1].copy()
    s2 = equipos_2026[req.equipo_2].copy()
    
    penalizacion_posesion_1 = (req.tarjetas_rojas_1 * 8.0) + (req.lesionados_1 * 2.0)
    penalizacion_tiros_1 = (req.tarjetas_rojas_1 * 1.5) + (req.lesionados_1 * 0.5)
    
    penalizacion_posesion_2 = (req.tarjetas_rojas_2 * 8.0) + (req.lesionados_2 * 2.0)
    penalizacion_tiros_2 = (req.tarjetas_rojas_2 * 1.5) + (req.lesionados_2 * 0.5)
    
    s1_posesion_real = max(s1['posesion'] - penalizacion_posesion_1, 15.0)
    s1_tiros_real = max(s1['tiros_arco'] - penalizacion_tiros_1, 0.0)
    
    s2_posesion_real = max(s2['posesion'] - penalizacion_posesion_2, 15.0)
    s2_tiros_real = max(s2['tiros_arco'] - penalizacion_tiros_2, 0.0)
    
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
        req.invicto_1,
        req.victorias_1,
        s1['exp'],
        s1['valor'],
        req.lesionados_1,
        req.dias_descanso_1,
        1 if s1['cont'] == 1 else 0
    ]]
    
    # 1. Probabilidades Clásicas del Modelo
    prob_win_1_raw = model.predict_proba(X_match)[0][1]
    
    # 2. Matemáticas de Casas de Apuestas (Derivando Empate y Visitante)
    # Asumimos que partidos parejos (prob cerca de 0.5) tienen alta chance de empate (~30%).
    # Si hay desequilibrio, la chance de empate baja.
    prob_draw_raw = max(0.05, 0.30 - abs(prob_win_1_raw - 0.5) * 0.4)
    prob_win_2_raw = max(0.01, 1.0 - prob_win_1_raw - prob_draw_raw)
    
    # Normalizar para que sumen 1.0 exactamente
    total_prob = prob_win_1_raw + prob_draw_raw + prob_win_2_raw
    p_1 = prob_win_1_raw / total_prob
    p_x = prob_draw_raw / total_prob
    p_2 = prob_win_2_raw / total_prob
    
    # Aplicar Margen (Vig) de la casa de apuestas (ej. 6%)
    bookmaker_margin = 0.06
    
    # Cuotas Decimales (1 / (Probabilidad + Margen_proporcional))
    cuota_1 = 1 / (p_1 + bookmaker_margin * p_1)
    cuota_x = 1 / (p_x + bookmaker_margin * p_x)
    cuota_2 = 1 / (p_2 + bookmaker_margin * p_2)
    
    # Apuestas Goles: Más/Menos 2.5
    suma_goles_promedio = s1['goles_prom'] + s2['goles_prom']
    # Penalizar la expectativa de goles si hay rojas (partido más cerrado o destructivo)
    suma_goles_promedio -= (req.tarjetas_rojas_1 * 0.3) + (req.tarjetas_rojas_2 * 0.3)
    
    prob_over_25 = min(0.9, max(0.1, (suma_goles_promedio - 1.5) / 3.0))
    prob_under_25 = 1.0 - prob_over_25
    
    cuota_over = 1 / (prob_over_25 + bookmaker_margin * prob_over_25)
    cuota_under = 1 / (prob_under_25 + bookmaker_margin * prob_under_25)
    
    return {
        "equipo_1": req.equipo_1,
        "equipo_2": req.equipo_2,
        "stats_penalizadas_1": {
            "posesion": round(s1_posesion_real, 1),
            "tiros_arco": round(s1_tiros_real, 1),
            "goles_esperados": round(max(0.1, s1['goles_prom'] - (req.tarjetas_rojas_1 * 0.3) - (req.lesionados_1 * 0.1)), 1)
        },
        "stats_penalizadas_2": {
            "posesion": round(s2_posesion_real, 1),
            "tiros_arco": round(s2_tiros_real, 1),
            "goles_esperados": round(max(0.1, s2['goles_prom'] - (req.tarjetas_rojas_2 * 0.3) - (req.lesionados_2 * 0.1)), 1)
        },
        "probabilidad_victoria_1": round(p_1 * 100, 1),
        "probabilidad_empate": round(p_x * 100, 1),
        "probabilidad_victoria_2": round(p_2 * 100, 1),
        "cuotas_mercado": {
            "1": round(cuota_1, 2),
            "X": round(cuota_x, 2),
            "2": round(cuota_2, 2),
            "mas_2_5": round(cuota_over, 2),
            "menos_2_5": round(cuota_under, 2)
        }
    }

# --- ESTADO EN VIVO DESDE ESPN API ---
def get_live_matches_from_espn():
    live_matches = []
    try:
        req = urllib.request.Request('https://site.api.espn.com/apis/site/v2/sports/soccer/all/scoreboard', headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req)
        data = json.loads(res.read())
        events = data.get('events', [])
        
        for idx, ev in enumerate(events):
            status_type = ev.get('status', {}).get('type', {}).get('name', '')
            clock = ev.get('status', {}).get('displayClock', "0").replace("'", "")
            date_str = ev.get('date', '')
            
            status = "SCHEDULED"
            if status_type in ["STATUS_FIRST_HALF", "STATUS_SECOND_HALF", "STATUS_IN_PROGRESS", "STATUS_EXTRA_TIME", "STATUS_PENALTIES"]:
                status = "LIVE"
            elif status_type in ["STATUS_FULL_TIME", "STATUS_FINAL"]:
                status = "FINISHED"
            elif status_type == "STATUS_HALFTIME":
                status = "HALFTIME"
            elif status_type == "STATUS_POSTPONED":
                continue
                
            competitions = ev.get('competitions', [])
            if not competitions:
                continue
                
            competitors = competitions[0].get('competitors', [])
            home = next((c for c in competitors if c['homeAway'] == 'home'), None)
            away = next((c for c in competitors if c['homeAway'] == 'away'), None)
            
            if home and away:
                home_name_en = home['team']['name']
                away_name_en = away['team']['name']
                
                # Check if AT LEAST ONE is a national team to filter out purely club matches
                if home_name_en in NATIONAL_TEAMS or away_name_en in NATIONAL_TEAMS:
                    home_name_es = NATIONAL_TEAMS.get(home_name_en, home_name_en)
                    away_name_es = NATIONAL_TEAMS.get(away_name_en, away_name_en)
                    
                    if status == "SCHEDULED":
                        minute = format_date_to_local(date_str)
                    else:
                        minute = clock
                        
                    live_matches.append({
                        "id": idx + 1,
                        "eq1": home_name_es,
                        "eq2": away_name_es,
                        "score1": int(home.get('score', '0')),
                        "score2": int(away.get('score', '0')),
                        "minute": minute,
                        "status": status,
                        "events": []
                    })
    except Exception as e:
        print("Error fetching ESPN API:", e)
        
    return live_matches

@app.get("/api/live-matches")
def get_live_matches():
    matches = get_live_matches_from_espn()
    if not matches:
        matches = [{"id": 0, "eq1": "Sin Partidos", "eq2": "Hoy", "score1": 0, "score2": 0, "minute": 0, "status": "FINISHED", "events": []}]
    return {"live_matches": matches}

@app.get("/api/espn/standings")
def get_espn_standings():
    try:
        url = 'https://site.api.espn.com/apis/v2/sports/soccer/fifa.world/standings'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req)
        data = json.loads(res.read().decode('utf-8'))
        
        # Format for frontend
        groups = []
        for child in data.get('children', []):
            group_name = child.get('name').replace("Group ", "Grupo ")
            standings = []
            for entry in child.get('standings', {}).get('entries', []):
                team_en = entry.get('team', {}).get('name', '')
                team_es = NATIONAL_TEAMS.get(team_en, team_en)
                if 'rkiye' in team_en: team_es = "Turquia"
                if 'Cura' in team_en: team_es = "Curazao"
                
                logo = ""
                if entry.get('team', {}).get('logos'):
                    logo = entry['team']['logos'][0]['href']
                    
                stats = entry.get('stats', [])
                # Points, GP, W, D, L, GF, GA, GD
                pts = next((s['value'] for s in stats if s['name'] == 'points'), 0)
                gp = next((s['value'] for s in stats if s['name'] == 'gamesPlayed'), 0)
                w = next((s['value'] for s in stats if s['name'] == 'wins'), 0)
                d = next((s['value'] for s in stats if s['name'] == 'ties'), 0)
                l = next((s['value'] for s in stats if s['name'] == 'losses'), 0)
                gd = next((s['value'] for s in stats if s['name'] == 'pointDifferential'), 0)
                
                standings.append({
                    "team": team_es,
                    "logo": logo,
                    "pts": int(pts),
                    "gp": int(gp),
                    "w": int(w),
                    "d": int(d),
                    "l": int(l),
                    "gd": int(gd)
                })
            groups.append({
                "name": group_name,
                "standings": standings
            })
        return {"groups": groups}
    except Exception as e:
        print("Error fetching standings:", e)
        return {"groups": []}

@app.get("/api/espn/statistics")
def get_espn_statistics():
    try:
        url = 'https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world/statistics'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        res = urllib.request.urlopen(req)
        data = json.loads(res.read().decode('utf-8'))
        
        goals = []
        assists = []
        
        if 'stats' in data:
            for cat in data['stats']:
                if cat.get('name') == 'goalsLeaders' and 'leaders' in cat:
                    for leader in cat['leaders']:
                        goals.append({
                            "name": leader.get('athlete', {}).get('shortName', ''),
                            "team": NATIONAL_TEAMS.get(leader.get('team', {}).get('name', ''), leader.get('team', {}).get('name', '')),
                            "value": int(leader.get('value', 0))
                        })
                elif cat.get('name') == 'assistsLeaders' and 'leaders' in cat:
                    for leader in cat['leaders']:
                        assists.append({
                            "name": leader.get('athlete', {}).get('shortName', ''),
                            "team": NATIONAL_TEAMS.get(leader.get('team', {}).get('name', ''), leader.get('team', {}).get('name', '')),
                            "value": int(leader.get('value', 0))
                        })
        
        return {"goals": goals, "assists": assists, "cards": [], "passes": []}
    except Exception as e:
        print("Error fetching statistics:", e)
        return {"goals": [], "assists": [], "cards": [], "passes": []}

class ParlayRequest(BaseModel):
    monto_inicial: float
    monto_objetivo: float
    ruleta_rusa: bool = False

@app.post("/api/parlay")
def generate_parlay(req: ParlayRequest):
    if req.monto_inicial <= 0 or req.monto_objetivo <= req.monto_inicial:
        raise HTTPException(status_code=400, detail="Montos inválidos")
        
    target_odds = req.monto_objetivo / req.monto_inicial
    best_bets = []
    
    upcoming_matches = get_live_upcoming_matches()
    motivations = get_team_motivations()
    
    # Always evaluate a good number of matches. ESPN gives us all future matches now.
    matches_to_eval = upcoming_matches.copy()
    
    # Evaluar todos los partidos
    for eq1_name, eq2_name in matches_to_eval:
        s1 = get_team_stats(eq1_name)
        s2 = get_team_stats(eq2_name)
        if s1 is None or s2 is None: continue
        
        # Aplicar factor de motivación
        mot_1 = motivations.get(s1['Equipo'], 1.0)
        mot_2 = motivations.get(s2['Equipo'], 1.0)
        
        # Simular partido con valores base
        s1_posesion_real = max(s1['posesion'] * mot_1, 15.0)
        s1_tiros_real = max(s1['tiros_arco'] * mot_1, 0.0)
        s2_posesion_real = max(s2['posesion'] * mot_2, 15.0)
        s2_tiros_real = max(s2['tiros_arco'] * mot_2, 0.0)
        
        X_match = [[
            s1['ranking'], s2['ranking'], s1['ranking'] - s2['ranking'],
            s1['goles_prom'] * mot_1, s2['goles_prom'] * mot_2, (s1['goles_prom'] * mot_1) - (s2['goles_prom'] * mot_2),
            s1_posesion_real, s1_tiros_real, s2_tiros_real, s1_tiros_real - s2_tiros_real,
            3, 2, s1['exp'], s1['valor'], 0, 5, 1 if s1['cont'] == 1 else 0
        ]]
        
        prob_win_1_raw = model.predict_proba(X_match)[0][1]
        prob_draw_raw = max(0.05, 0.30 - abs(prob_win_1_raw - 0.5) * 0.4)
        prob_win_2_raw = max(0.01, 1.0 - prob_win_1_raw - prob_draw_raw)
        
        total_prob = prob_win_1_raw + prob_draw_raw + prob_win_2_raw
        p_1 = prob_win_1_raw / total_prob
        p_x = prob_draw_raw / total_prob
        p_2 = prob_win_2_raw / total_prob
        
        bookmaker_margin = 0.06
        cuota_1 = 1 / (p_1 + bookmaker_margin * p_1)
        cuota_x = 1 / (p_x + bookmaker_margin * p_x)
        cuota_2 = 1 / (p_2 + bookmaker_margin * p_2)
        
        suma_goles_promedio = s1['goles_prom'] + s2['goles_prom']
        prob_over_25 = min(0.9, max(0.1, (suma_goles_promedio - 1.5) / 3.0))
        prob_under_25 = 1.0 - prob_over_25
        
        cuota_over = 1 / (prob_over_25 + bookmaker_margin * prob_over_25)
        cuota_under = 1 / (prob_under_25 + bookmaker_margin * prob_under_25)
        
        # Encontrar la mejor apuesta para este partido
        best_single_markets = [
            (f"Gana {s1['Equipo']}", p_1, cuota_1),
            ("Empate", p_x, cuota_x),
            (f"Gana {s2['Equipo']}", p_2, cuota_2),
            ("Más de 2.5 Goles", prob_over_25, cuota_over),
            ("Menos de 2.5 Goles", prob_under_25, cuota_under)
        ]
        best_single_markets.sort(key=lambda x: x[1], reverse=True)
        best_market = best_single_markets[0]
        
        # Lógica de Combinación: Si un equipo es favorito y los goles también tienen tendencia clara
        # Podemos crear una apuesta combinada (Match Winner + Totals) para mejorar la cuota
        combined_bet = None
        
        threshold = 0.55 # Ambos eventos deben tener al menos 55% de probabilidad
        
        if p_1 >= threshold:
            if prob_over_25 >= threshold:
                prob_combo = p_1 * prob_over_25
                cuota_combo = 1 / (prob_combo + bookmaker_margin * prob_combo)
                combined_bet = (f"Gana {s1['Equipo']} y Más de 2.5 Goles", prob_combo, cuota_combo)
            elif prob_under_25 >= threshold:
                prob_combo = p_1 * prob_under_25
                cuota_combo = 1 / (prob_combo + bookmaker_margin * prob_combo)
                combined_bet = (f"Gana {s1['Equipo']} y Menos de 2.5 Goles", prob_combo, cuota_combo)
        elif p_2 >= threshold:
            if prob_over_25 >= threshold:
                prob_combo = p_2 * prob_over_25
                cuota_combo = 1 / (prob_combo + bookmaker_margin * prob_combo)
                combined_bet = (f"Gana {s2['Equipo']} y Más de 2.5 Goles", prob_combo, cuota_combo)
            elif prob_under_25 >= threshold:
                prob_combo = p_2 * prob_under_25
                cuota_combo = 1 / (prob_combo + bookmaker_margin * prob_combo)
                combined_bet = (f"Gana {s2['Equipo']} y Menos de 2.5 Goles", prob_combo, cuota_combo)
                
        # Si existe una buena combinada y la cuota objetivo es alta, preferimos la combinada
        # para reducir el número de partidos en la papeleta
        if combined_bet and req.monto_objetivo / req.monto_inicial > 5.0:
            best_market = combined_bet
            
        best_bets.append({
            "match": f"{s1['Equipo']} vs {s2['Equipo']}",
            "bet": best_market[0],
            "prob": best_market[1] * 100,
            "odds": best_market[2]
        })
        
    # Ordenar todas las apuestas
    if req.ruleta_rusa:
        # En ruleta rusa, priorizamos las cuotas altas (probabilidades bajas)
        best_bets.sort(key=lambda x: x['odds'], reverse=True)
    else:
        # Normal: las más seguras primero
        best_bets.sort(key=lambda x: x['prob'], reverse=True)
    
    current_odds = 1.0
    selected_bets = []
    
    for b in best_bets:
        if current_odds >= target_odds:
            break
        selected_bets.append({
            "partido": b['match'],
            "pronostico": b['bet'],
            "probabilidad": round(b['prob'], 1),
            "cuota": round(b['odds'], 2)
        })
        current_odds *= b['odds']
        
    return {
        "apuestas": selected_bets,
        "cuota_total": round(current_odds, 2),
        "ganancia_estimada": round(req.monto_inicial * current_odds, 0)
    }

import math

def simulate_match_poisson(lambda_1, lambda_2):
    max_goals = 5
    p1 = 0; px = 0; p2 = 0
    for i in range(max_goals + 1):
        for j in range(max_goals + 1):
            prob = (math.exp(-lambda_1) * (lambda_1**i) / math.factorial(i)) * (math.exp(-lambda_2) * (lambda_2**j) / math.factorial(j))
            if i > j: p1 += prob
            elif i == j: px += prob
            else: p2 += prob
    total = p1 + px + p2
    return p1/total, px/total, p2/total

@app.get("/api/bet-of-the-day")
def bet_of_the_day():
    # Simulate upcoming matches and pick the absolute safest bet
    best_bet = None
    highest_prob = 0
    
    upcoming_matches = get_live_upcoming_matches()
    motivations = get_team_motivations()
    
    matches_to_eval = upcoming_matches.copy()
    
    for eq1_name, eq2_name in matches_to_eval:
        s1 = get_team_stats(eq1_name)
        s2 = get_team_stats(eq2_name)
        if s1 is None or s2 is None: continue
        
        mot_1 = motivations.get(s1['Equipo'], 1.0)
        mot_2 = motivations.get(s2['Equipo'], 1.0)
        
        lambda_1 = s1['goles_prom'] * mot_1
        lambda_2 = s2['goles_prom'] * mot_2
        
        p_1, p_x, p_2 = simulate_match_poisson(lambda_1, lambda_2)
        
        bookmaker_margin = 0.06
        cuota_1 = 1 / (p_1 + bookmaker_margin * p_1)
        cuota_x = 1 / (p_x + bookmaker_margin * p_x)
        cuota_2 = 1 / (p_2 + bookmaker_margin * p_2)
        
        opciones = [
            {'tipo': f"Victoria {s1['Equipo']}", 'prob': p_1, 'cuota': cuota_1},
            {'tipo': f"Victoria {s2['Equipo']}", 'prob': p_2, 'cuota': cuota_2},
            {'tipo': "Empate", 'prob': p_x, 'cuota': cuota_x}
        ]
        
        for opc in opciones:
            if opc['prob'] > highest_prob:
                highest_prob = opc['prob']
                best_bet = {
                    "equipo1": s1['Equipo'],
                    "equipo2": s2['Equipo'],
                    "match": f"{s1['Equipo']} vs {s2['Equipo']}",
                    "bet": opc['tipo'],
                    "odds": opc['cuota'],
                    "prob": opc['prob'] * 100
                }
                
    if best_bet:
        return {"status": "success", **best_bet}
    return {"status": "error"}

if __name__ == "__main__":
    import uvicorn
    initialize_model()
    uvicorn.run(app, host="0.0.0.0", port=8001)
