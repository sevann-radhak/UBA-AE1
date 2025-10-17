#!/usr/bin/env python3
"""
Demo Rápido - Trabajo Final Algoritmos Evolutivos I
Ejecuta una demostración rápida de los 4 algoritmos en una instancia pequeña
"""

import sys
import os
import time

# Añadir el directorio src al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.utils.tsp_utils import generate_known_tsp_instances
from src.algorithms.genetic_algorithm import genetic_algorithm_tsp
from src.algorithms.particle_swarm import particle_swarm_tsp
from src.algorithms.ant_colony import ant_colony_tsp
from src.algorithms.tabu_search import tabu_search_tsp

def demo_rapido():
    """Ejecuta una demostración rápida de todos los algoritmos"""
    
    print("🚀 DEMO RÁPIDO - TRABAJO FINAL AE1")
    print("=" * 50)
    print("Comparación de 4 Metaheurísticas para TSP")
    print("=" * 50)
    
    # Cargar instancia pequeña para demo rápido
    instances = generate_known_tsp_instances()
    tsp_instance = instances["small_5"]
    
    print(f"\n📊 Instancia: {tsp_instance.name}")
    print(f"🏙️  Ciudades: {tsp_instance.n_cities}")
    print(f"📍 Coordenadas: {tsp_instance.cities}")
    
    # Configuraciones para demo rápido (menos iteraciones)
    configs = {
        'GA': {'generations': 20, 'population_size': 20},
        'PSO': {'max_iterations': 20, 'n_particles': 15},
        'ACO': {'n_iterations': 20, 'n_ants': 10},
        'Tabu': {'max_iterations': 20}
    }
    
    algoritmos = {
        '🧬 Algoritmo Genético': genetic_algorithm_tsp,
        '🐝 PSO': particle_swarm_tsp,
        '🐜 ACO': ant_colony_tsp,
        '🚫 Tabu Search': tabu_search_tsp
    }
    
    # Mapeo de nombres para configuraciones
    nombre_to_config = {
        '🧬 Algoritmo Genético': 'GA',
        '🐝 PSO': 'PSO',
        '🐜 ACO': 'ACO',
        '🚫 Tabu Search': 'Tabu'
    }
    
    resultados = {}
    
    print(f"\n{'='*50}")
    print("EJECUTANDO ALGORITMOS...")
    print(f"{'='*50}")
    
    for nombre, algoritmo in algoritmos.items():
        print(f"\n{nombre}...")
        
        inicio = time.time()
        config_key = nombre_to_config[nombre]
        mejor_tour, convergencia = algoritmo(tsp_instance, **configs[config_key])
        tiempo = time.time() - inicio
        
        distancia = tsp_instance.calculate_tour_distance(mejor_tour)
        
        resultados[nombre] = {
            'tour': mejor_tour,
            'distancia': distancia,
            'tiempo': tiempo,
            'convergencia': convergencia
        }
        
        print(f"  ✅ Mejor tour: {mejor_tour}")
        print(f"  📏 Distancia: {distancia:.2f}")
        print(f"  ⏱️  Tiempo: {tiempo:.2f}s")
    
    # Mostrar comparación
    print(f"\n{'='*50}")
    print("📊 COMPARACIÓN DE RESULTADOS")
    print(f"{'='*50}")
    
    print(f"{'Algoritmo':<20} {'Distancia':<12} {'Tiempo':<10} {'Ranking':<8}")
    print("-" * 50)
    
    # Ordenar por distancia
    ranking = sorted(resultados.items(), key=lambda x: x[1]['distancia'])
    
    for i, (nombre, datos) in enumerate(ranking, 1):
        print(f"{nombre:<20} {datos['distancia']:<12.2f} {datos['tiempo']:<10.2f} #{i}")
    
    # Análisis
    print(f"\n{'='*50}")
    print("🔍 ANÁLISIS")
    print(f"{'='*50}")
    
    mejor_algoritmo = ranking[0][0]
    mas_rapido = min(resultados.items(), key=lambda x: x[1]['tiempo'])[0]
    
    print(f"🏆 Mejor calidad: {mejor_algoritmo}")
    print(f"⚡ Más rápido: {mas_rapido}")
    
    # Mostrar tour del mejor algoritmo
    print(f"\n🎯 Mejor tour encontrado ({mejor_algoritmo}):")
    mejor_tour = ranking[0][1]['tour']
    print(f"   Ruta: {' → '.join(map(str, mejor_tour))} → {mejor_tour[0]}")
    
    print(f"\n{'='*50}")
    print("✅ DEMO COMPLETADO")
    print(f"{'='*50}")
    
    return resultados

if __name__ == "__main__":
    demo_rapido()
