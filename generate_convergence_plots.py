#!/usr/bin/env python3
"""
Script para generar gráficos de convergencia manualmente
Trabajo Final - Algoritmos Evolutivos I
"""

import sys
import os
import numpy as np
import matplotlib.pyplot as plt

# Añadir el directorio src al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.utils.tsp_utils import generate_known_tsp_instances
from src.algorithms.genetic_algorithm import genetic_algorithm_tsp
from src.algorithms.particle_swarm import particle_swarm_tsp
from src.algorithms.ant_colony import ant_colony_tsp
from src.algorithms.tabu_search import tabu_search_tsp

def generate_convergence_plots():
    """Genera gráficos de convergencia para todas las instancias"""
    
    print("🎨 GENERANDO GRÁFICOS DE CONVERGENCIA")
    print("=" * 50)
    
    # Cargar instancias
    instances = generate_known_tsp_instances()
    
    # Configuraciones para generar datos de convergencia
    configs = {
        'GA': {'generations': 50, 'population_size': 30},
        'PSO': {'max_iterations': 50, 'n_particles': 20},
        'ACO': {'n_iterations': 50, 'n_ants': 15},
        'Tabu': {'max_iterations': 50}
    }
    
    algoritmos = {
        'GA': genetic_algorithm_tsp,
        'PSO': particle_swarm_tsp,
        'ACO': ant_colony_tsp,
        'Tabu Search': tabu_search_tsp
    }
    
    # Crear directorio de resultados si no existe
    os.makedirs('results/plots', exist_ok=True)
    
    for instance_name, tsp_instance in instances.items():
        print(f"\n📊 Generando gráfico para {instance_name}...")
        
        plt.figure(figsize=(12, 8))
        
        for algo_name, algoritmo in algoritmos.items():
            print(f"  Ejecutando {algo_name}...")
            
            # Ejecutar algoritmo
            best_tour, convergence_data = algoritmo(tsp_instance, **configs[algo_name])
            
            # Plotear datos de convergencia
            if convergence_data:
                plt.plot(convergence_data, label=algo_name, linewidth=2, marker='o', markersize=3)
        
        plt.title(f"Comparación de Convergencia - {instance_name}", fontsize=14, fontweight='bold')
        plt.xlabel("Iteración", fontsize=12)
        plt.ylabel("Mejor Distancia Encontrada", fontsize=12)
        plt.legend(fontsize=10)
        plt.grid(True, alpha=0.3)
        
        # Guardar gráfico
        plot_path = f"results/plots/convergence_{instance_name}.png"
        plt.savefig(plot_path, dpi=300, bbox_inches='tight')
        print(f"  ✅ Guardado en: {plot_path}")
        
        plt.show()
    
    print(f"\n🎉 GRÁFICOS GENERADOS EXITOSAMENTE")
    print(f"📁 Ubicación: results/plots/")

if __name__ == "__main__":
    generate_convergence_plots()
