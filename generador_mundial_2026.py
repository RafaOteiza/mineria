import csv
import random
import math

# --- 1. DICCIONARIO DE 48 EQUIPOS (MUNDIAL 2026) ---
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

# --- 2. GENERADOR DEL DATASET DE ENTRENAMIENTO ---
n_partidos_entrenamiento = 1500
nombres_equipos = list(equipos_2026.keys())

datos = []

for _ in range(n_partidos_entrenamiento):
    eq1, eq2 = random.sample(nombres_equipos, 2)
    s1 = equipos_2026[eq1]
    s2 = equipos_2026[eq2]
    
    # Calcular probabilidad matemática base (similar al script anterior)
    score_s1 = (s2['ranking'] * 0.4) + (s1['valor'] * 0.05) + (s1['goles_prom'] * 20) + (s1['posesion'] * 0.5) + (s1['tiros_arco'] * 5)
    score_s2 = (s1['ranking'] * 0.4) + (s2['valor'] * 0.05) + (s2['goles_prom'] * 20) + (s2['posesion'] * 0.5) + (s2['tiros_arco'] * 5)
    
    prob_1 = score_s1 / (score_s1 + score_s2)
    gana_partido = 1 if random.random() < prob_1 else 0
    
    fila = [
        s1['ranking'], s2['ranking'], s1['ranking'] - s2['ranking'],
        s1['goles_prom'], s2['goles_prom'], s1['goles_prom'] - s2['goles_prom'],
        s1['posesion'], s1['tiros_arco'], s2['tiros_arco'], s1['tiros_arco'] - s2['tiros_arco'],
        random.randint(0, 10), # PARTIDOS_INVICTO
        random.randint(0, 5),  # VICTORIAS_ULTIMOS_5
        s1['exp'], s1['valor'],
        random.randint(0, 2),  # LESIONADOS_TITULARES
        random.randint(3, 7),  # DIAS_DESCANSO
        1 if s1['cont'] == 1 else 0, # LOCALIA (Continente 1 = Norteamérica)
        gana_partido
    ]
    datos.append(fila)

encabezados = [
    'RANKING_FIFA', 'RANKING_RIVAL', 'DIFERENCIA_RANKING',
    'GOLES_PROMEDIO', 'GOLES_RIVAL_PROMEDIO', 'DIFERENCIA_GOLES',
    'POSESION_PROMEDIO_PCT', 'TIROS_ARCO_PROMEDIO', 'TIROS_ARCO_RIVAL_PROMEDIO', 'DIFERENCIA_TIROS_ARCO',
    'PARTIDOS_INVICTO', 'VICTORIAS_ULTIMOS_5', 'EXPERIENCIA_MUNDIALISTA', 'VALOR_PLANTEL_MILLONES',
    'LESIONADOS_TITULARES', 'DIAS_DESCANSO', 'LOCALIA_CONTINENTE', 'GANA_PARTIDO'
]

with open('dataset_mundial_real_2026.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(encabezados)
    writer.writerows(datos)

print("Dataset de entrenamiento 'dataset_mundial_real_2026.csv' generado con 1500 partidos.")

# --- 3. GENERADOR DEL FIXTURE DE FASE DE GRUPOS 2026 (12 GRUPOS) ---
grupos = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']

# Distribuir los 48 equipos en 12 grupos de 4 (aleatorio para simular el sorteo)
equipos_mezclados = list(equipos_2026.keys())
random.shuffle(equipos_mezclados)

fixture = []
idx = 0
for g in grupos:
    grupo_equipos = equipos_mezclados[idx:idx+4]
    idx += 4
    
    # 6 partidos por grupo en formato todos contra todos
    # e1 vs e2, e3 vs e4, e1 vs e3, e2 vs e4, e1 vs e4, e2 vs e3
    enfrentamientos = [
        (grupo_equipos[0], grupo_equipos[1]),
        (grupo_equipos[2], grupo_equipos[3]),
        (grupo_equipos[0], grupo_equipos[2]),
        (grupo_equipos[1], grupo_equipos[3]),
        (grupo_equipos[0], grupo_equipos[3]),
        (grupo_equipos[1], grupo_equipos[2])
    ]
    
    for eq1, eq2 in enfrentamientos:
        fixture.append([g, eq1, eq2])

with open('partidos_fase_grupos_2026.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Grupo', 'Equipo_1', 'Equipo_2'])
    writer.writerows(fixture)

print("Fixture de fase de grupos 'partidos_fase_grupos_2026.csv' generado con 72 partidos en 12 grupos.")
