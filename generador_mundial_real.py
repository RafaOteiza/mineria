import csv
import math
import random

def get_random_normal(mean, std):
    # Box-Muller transform for normal distribution
    u1 = random.random()
    u2 = random.random()
    z0 = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
    return mean + z0 * std

# Datos aproximados reales de las 32 selecciones del Mundial Qatar 2022 antes del torneo
equipos_2022 = {
    'Brasil': {'ranking': 1, 'goles_prom': 2.5, 'posesion': 58.0, 'tiros_arco': 6.5, 'exp': 22, 'valor': 1140, 'cont': 2},
    'Belgica': {'ranking': 2, 'goles_prom': 2.2, 'posesion': 56.0, 'tiros_arco': 5.8, 'exp': 14, 'valor': 563, 'cont': 2},
    'Argentina': {'ranking': 3, 'goles_prom': 2.3, 'posesion': 59.0, 'tiros_arco': 6.2, 'exp': 18, 'valor': 645, 'cont': 2},
    'Francia': {'ranking': 4, 'goles_prom': 2.4, 'posesion': 57.0, 'tiros_arco': 6.0, 'exp': 16, 'valor': 1080, 'cont': 2},
    'Inglaterra': {'ranking': 5, 'goles_prom': 2.6, 'posesion': 60.0, 'tiros_arco': 5.9, 'exp': 16, 'valor': 1260, 'cont': 2},
    'Italia': {'ranking': 6, 'goles_prom': 2.0, 'posesion': 55.0, 'tiros_arco': 5.5, 'exp': 18, 'valor': 600, 'cont': 2},
    'España': {'ranking': 7, 'goles_prom': 2.1, 'posesion': 68.0, 'tiros_arco': 5.7, 'exp': 16, 'valor': 902, 'cont': 2},
    'Paises Bajos': {'ranking': 8, 'goles_prom': 2.2, 'posesion': 57.0, 'tiros_arco': 5.3, 'exp': 11, 'valor': 587, 'cont': 2},
    'Portugal': {'ranking': 9, 'goles_prom': 2.1, 'posesion': 56.0, 'tiros_arco': 5.4, 'exp': 8, 'valor': 937, 'cont': 2},
    'Dinamarca': {'ranking': 10, 'goles_prom': 1.9, 'posesion': 54.0, 'tiros_arco': 4.9, 'exp': 6, 'valor': 353, 'cont': 2},
    'Alemania': {'ranking': 11, 'goles_prom': 2.3, 'posesion': 61.0, 'tiros_arco': 6.1, 'exp': 20, 'valor': 885, 'cont': 2},
    'Croacia': {'ranking': 12, 'goles_prom': 1.7, 'posesion': 53.0, 'tiros_arco': 4.5, 'exp': 6, 'valor': 377, 'cont': 2},
    'Mexico': {'ranking': 13, 'goles_prom': 1.5, 'posesion': 52.0, 'tiros_arco': 4.2, 'exp': 17, 'valor': 176, 'cont': 2},
    'Uruguay': {'ranking': 14, 'goles_prom': 1.6, 'posesion': 50.0, 'tiros_arco': 4.1, 'exp': 14, 'valor': 449, 'cont': 2},
    'Suiza': {'ranking': 15, 'goles_prom': 1.7, 'posesion': 51.0, 'tiros_arco': 4.0, 'exp': 12, 'valor': 281, 'cont': 2},
    'EEUU': {'ranking': 16, 'goles_prom': 1.8, 'posesion': 53.0, 'tiros_arco': 4.3, 'exp': 11, 'valor': 277, 'cont': 2},
    'Senegal': {'ranking': 18, 'goles_prom': 1.5, 'posesion': 48.0, 'tiros_arco': 3.8, 'exp': 3, 'valor': 228, 'cont': 2},
    'Gales': {'ranking': 19, 'goles_prom': 1.2, 'posesion': 45.0, 'tiros_arco': 3.5, 'exp': 2, 'valor': 136, 'cont': 2},
    'Iran': {'ranking': 20, 'goles_prom': 1.8, 'posesion': 42.0, 'tiros_arco': 3.9, 'exp': 6, 'valor': 59, 'cont': 1},
    'Serbia': {'ranking': 21, 'goles_prom': 1.9, 'posesion': 52.0, 'tiros_arco': 4.6, 'exp': 13, 'valor': 359, 'cont': 2},
    'Marruecos': {'ranking': 22, 'goles_prom': 1.6, 'posesion': 46.0, 'tiros_arco': 3.7, 'exp': 6, 'valor': 241, 'cont': 2},
    'Japon': {'ranking': 24, 'goles_prom': 1.7, 'posesion': 49.0, 'tiros_arco': 4.0, 'exp': 7, 'valor': 154, 'cont': 1},
    'Polonia': {'ranking': 26, 'goles_prom': 1.5, 'posesion': 47.0, 'tiros_arco': 3.8, 'exp': 9, 'valor': 255, 'cont': 2},
    'Corea del Sur': {'ranking': 28, 'goles_prom': 1.6, 'posesion': 48.0, 'tiros_arco': 3.9, 'exp': 11, 'valor': 164, 'cont': 1},
    'Tunez': {'ranking': 30, 'goles_prom': 1.2, 'posesion': 44.0, 'tiros_arco': 3.2, 'exp': 6, 'valor': 62, 'cont': 2},
    'Costa Rica': {'ranking': 31, 'goles_prom': 1.0, 'posesion': 40.0, 'tiros_arco': 2.8, 'exp': 6, 'valor': 18, 'cont': 2},
    'Australia': {'ranking': 38, 'goles_prom': 1.4, 'posesion': 46.0, 'tiros_arco': 3.5, 'exp': 6, 'valor': 38, 'cont': 1},
    'Canada': {'ranking': 41, 'goles_prom': 1.8, 'posesion': 49.0, 'tiros_arco': 4.1, 'exp': 2, 'valor': 187, 'cont': 2},
    'Camerun': {'ranking': 43, 'goles_prom': 1.3, 'posesion': 45.0, 'tiros_arco': 3.4, 'exp': 8, 'valor': 155, 'cont': 2},
    'Ecuador': {'ranking': 44, 'goles_prom': 1.5, 'posesion': 50.0, 'tiros_arco': 4.0, 'exp': 4, 'valor': 146, 'cont': 2},
    'Qatar': {'ranking': 50, 'goles_prom': 1.4, 'posesion': 48.0, 'tiros_arco': 3.6, 'exp': 1, 'valor': 14, 'cont': 1},
    'Arabia Saudita': {'ranking': 51, 'goles_prom': 1.2, 'posesion': 43.0, 'tiros_arco': 3.0, 'exp': 6, 'valor': 25, 'cont': 1},
    'Ghana': {'ranking': 61, 'goles_prom': 1.1, 'posesion': 44.0, 'tiros_arco': 3.1, 'exp': 4, 'valor': 216, 'cont': 2}
}

random.seed(42)

nombres_equipos = list(equipos_2022.keys())
n_partidos = 800

datos = []

for _ in range(n_partidos):
    # Elegir 2 equipos aleatorios
    eq1, eq2 = random.sample(nombres_equipos, 2)
    stats1 = equipos_2022[eq1]
    stats2 = equipos_2022[eq2]
    
    ranking_1 = stats1['ranking']
    ranking_2 = stats2['ranking']
    dif_ranking = ranking_1 - ranking_2
    
    goles_prom_1 = max(0.1, get_random_normal(stats1['goles_prom'], 0.3))
    goles_prom_2 = max(0.1, get_random_normal(stats2['goles_prom'], 0.3))
    dif_goles = goles_prom_1 - goles_prom_2
    
    posesion_1 = max(20.0, min(80.0, get_random_normal(stats1['posesion'], 4.0)))
    
    tiros_1 = max(1.0, get_random_normal(stats1['tiros_arco'], 1.0))
    tiros_2 = max(1.0, get_random_normal(stats2['tiros_arco'], 1.0))
    dif_tiros = tiros_1 - tiros_2
    
    invicto_1 = random.randint(0, 10)
    vic_ult_5_1 = random.randint(0, min(5, invicto_1 + 2))
    
    exp_1 = stats1['exp']
    valor_1 = stats1['valor']
    
    lesionados_1 = random.randint(0, 3)
    descanso_1 = random.randint(3, 8)
    
    localia_1 = 1 if stats1['cont'] == 1 else 0
    
    # Lógica de probabilidad de ganar para el Eq1
    fuerza_1 = (100 - ranking_1)*0.4 + goles_prom_1*15 + posesion_1*0.2 + tiros_1*2 + valor_1*0.01 - lesionados_1*3
    fuerza_2 = (100 - ranking_2)*0.4 + goles_prom_2*15 + (100 - posesion_1)*0.2 + tiros_2*2 + stats2['valor']*0.01
    
    prob_ganar_1 = 1.0 / (1.0 + math.exp(-(fuerza_1 - fuerza_2) / 10.0))
    gana_partido = 1 if random.random() < prob_ganar_1 else 0
    
    datos.append([
        ranking_1, ranking_2, round(dif_ranking, 1),
        round(goles_prom_1, 2), round(goles_prom_2, 2), round(dif_goles, 2),
        round(posesion_1, 1), round(tiros_1, 1), round(tiros_2, 1), round(dif_tiros, 1),
        invicto_1, vic_ult_5_1, exp_1, valor_1, lesionados_1, descanso_1, localia_1, gana_partido
    ])

columnas = [
    'RANKING_FIFA', 'RANKING_RIVAL', 'DIFERENCIA_RANKING', 
    'GOLES_PROMEDIO', 'GOLES_RIVAL_PROMEDIO', 'DIFERENCIA_GOLES', 
    'POSESION_PROMEDIO_PCT', 'TIROS_ARCO_PROMEDIO', 'TIROS_ARCO_RIVAL_PROMEDIO', 'DIFERENCIA_TIROS_ARCO', 
    'PARTIDOS_INVICTO', 'VICTORIAS_ULTIMOS_5', 'EXPERIENCIA_MUNDIALISTA', 'VALOR_PLANTEL_MILLONES', 
    'LESIONADOS_TITULARES', 'DIAS_DESCANSO', 'LOCALIA_CONTINENTE', 'GANA_PARTIDO'
]

with open('dataset_mundial_real_2022.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(columnas)
    writer.writerows(datos)

print("Dataset con datos reales aproximados de selecciones (Qatar 2022) generado exitosamente.")
