"""
Experimento Comparativo de Metaheurísticas para TSP
Trabajo Final - Algoritmos Evolutivos I

Este script ejecuta experimentos comparativos entre:
- Algoritmo Genético (GA)
- Optimización por Enjambre de Partículas (PSO)
- Optimización por Colonia de Hormigas (ACO)
- Búsqueda Tabú (Tabu Search)
"""

import sys
import os
import time
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, List

# Añadir el directorio padre al path para importar módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.tsp_utils import (
    TSPInstance, generate_known_tsp_instances, 
    ExperimentResults, benchmark_algorithm
)
from src.algorithms.genetic_algorithm import genetic_algorithm_tsp
from src.algorithms.particle_swarm import particle_swarm_tsp
from src.algorithms.ant_colony import ant_colony_tsp
from src.algorithms.tabu_search import tabu_search_tsp

class MetaheuristicComparison:
    """Clase para ejecutar experimentos comparativos"""
    
    def __init__(self):
        self.results = ExperimentResults()
        self.algorithms = {
            'GA': genetic_algorithm_tsp,
            'PSO': particle_swarm_tsp,
            'ACO': ant_colony_tsp,
            'Tabu Search': tabu_search_tsp
        }
        
        # Configuraciones específicas para cada algoritmo
        self.algorithm_configs = {
            'GA': {
                'population_size': 50,
                'mutation_rate': 0.1,
                'crossover_rate': 0.8,
                'generations': 100,
                'tournament_size': 3,
                'elitism': True
            },
            'PSO': {
                'n_particles': 30,
                'max_iterations': 100,
                'w': 0.9,
                'c1': 2.0,
                'c2': 2.0
            },
            'ACO': {
                'n_ants': 20,
                'n_iterations': 100,
                'alpha': 1.0,
                'beta': 2.0,
                'rho': 0.5,
                'Q': 100.0
            },
            'Tabu Search': {
                'max_iterations': 100,
                'tabu_tenure': 10,
                'aspiration_criteria': True,
                'max_no_improvement': 20
            }
        }
    
    def run_single_experiment(self, algorithm_name: str, tsp_instance: TSPInstance, 
                            n_runs: int = 10) -> List[Dict]:
        """Ejecuta un experimento para un algoritmo específico"""
        print(f"\n{'='*50}")
        print(f"Ejecutando {algorithm_name} en {tsp_instance.name}")
        print(f"{'='*50}")
        
        algorithm_func = self.algorithms[algorithm_name]
        config = self.algorithm_configs[algorithm_name]
        
        results = []
        
        for run in range(n_runs):
            print(f"\n{algorithm_name} - Run {run + 1}/{n_runs}")
            
            start_time = time.time()
            best_tour, convergence_data = algorithm_func(tsp_instance, **config)
            execution_time = time.time() - start_time
            
            best_distance = tsp_instance.calculate_tour_distance(best_tour)
            
            # Almacenar resultado
            result = {
                'run': run,
                'best_tour': best_tour,
                'best_distance': best_distance,
                'execution_time': execution_time,
                'convergence_data': convergence_data
            }
            
            results.append(result)
            
            # Añadir al sistema de resultados (usar nombre de instancia en minúsculas)
            instance_key = tsp_instance.name.lower()
            self.results.add_result(
                algorithm_name, instance_key, run,
                best_distance, execution_time, convergence_data
            )
            
            print(f"  Mejor distancia: {best_distance:.2f}")
            print(f"  Tiempo de ejecución: {execution_time:.2f}s")
        
        return results
    
    def run_comparison_experiment(self, n_runs: int = 10):
        """Ejecuta el experimento comparativo completo"""
        print("INICIANDO EXPERIMENTO COMPARATIVO DE METAHEURÍSTICAS")
        print("=" * 60)
        
        # Cargar instancias de prueba
        instances = generate_known_tsp_instances()
        
        # Ejecutar experimentos para cada instancia
        for instance_name, tsp_instance in instances.items():
            print(f"\n{'#'*60}")
            print(f"PROCESANDO INSTANCIA: {instance_name}")
            print(f"Ciudades: {tsp_instance.n_cities}")
            print(f"{'#'*60}")
            
            # Ejecutar cada algoritmo
            for algorithm_name in self.algorithms.keys():
                self.run_single_experiment(algorithm_name, tsp_instance, n_runs)
        
        print(f"\n{'='*60}")
        print("EXPERIMENTO COMPLETADO")
        print(f"{'='*60}")
    
    def generate_results_summary(self) -> str:
        """Genera un resumen de todos los resultados"""
        return self.results.generate_summary_table()
    
    def plot_convergence_comparison(self, instance_name: str, save_path: str = None):
        """Plotea comparación de convergencia para una instancia"""
        self.results.plot_convergence_comparison(instance_name, save_path)
    
    def generate_statistical_analysis(self) -> pd.DataFrame:
        """Genera análisis estadístico de los resultados"""
        data = []
        
        for algorithm in self.results.results:
            for instance in self.results.results[algorithm]:
                stats = self.results.get_statistics(algorithm, instance)
                if stats:
                    data.append({
                        'Algorithm': algorithm,
                        'Instance': instance,
                        'Mean_Distance': stats['mean_distance'],
                        'Std_Distance': stats['std_distance'],
                        'Min_Distance': stats['min_distance'],
                        'Max_Distance': stats['max_distance'],
                        'Mean_Time': stats['mean_time'],
                        'Std_Time': stats['std_time'],
                        'N_Runs': stats['n_runs']
                    })
        
        return pd.DataFrame(data)
    
    def save_results(self, output_dir: str = "results"):
        """Guarda todos los resultados en archivos"""
        import os
        
        # Crear directorio de resultados si no existe
        os.makedirs(output_dir, exist_ok=True)
        os.makedirs(f"{output_dir}/tables", exist_ok=True)
        os.makedirs(f"{output_dir}/plots", exist_ok=True)
        
        # Guardar resumen de resultados
        summary = self.generate_results_summary()
        with open(f"{output_dir}/tables/results_summary.txt", "w") as f:
            f.write(summary)
        
        # Guardar análisis estadístico
        stats_df = self.generate_statistical_analysis()
        stats_df.to_csv(f"{output_dir}/tables/statistical_analysis.csv", index=False)
        
        # Guardar gráficos de convergencia
        instances = ["small_5", "medium_10", "large_15"]
        for instance in instances:
            plot_path = f"{output_dir}/plots/convergence_{instance}.png"
            self.plot_convergence_comparison(instance, plot_path)
        
        print(f"\nResultados guardados en: {output_dir}/")
        print(f"  - Tablas: {output_dir}/tables/")
        print(f"  - Gráficos: {output_dir}/plots/")

def main():
    """Función principal para ejecutar el experimento"""
    print("TRABAJO FINAL - ALGORITMOS EVOLUTIVOS I")
    print("Comparación Sistemática de Metaheurísticas para TSP")
    print("=" * 60)
    
    # Crear comparador
    comparison = MetaheuristicComparison()
    
    # Ejecutar experimento (10 runs por algoritmo por instancia)
    comparison.run_comparison_experiment(n_runs=10)
    
    # Generar y mostrar resumen
    print("\n" + "="*60)
    print("RESUMEN DE RESULTADOS")
    print("="*60)
    summary = comparison.generate_results_summary()
    print(summary)
    
    # Guardar resultados
    comparison.save_results()
    
    # Generar gráficos de convergencia
    print("\n" + "="*60)
    print("GENERANDO GRÁFICOS DE CONVERGENCIA")
    print("="*60)
    
    # Cargar instancias para generar gráficos
    instances = generate_known_tsp_instances()
    for instance_name in instances.keys():
        print(f"Generando gráfico para {instance_name}...")
        plot_path = f"results/plots/convergence_{instance_name}.png"
        comparison.plot_convergence_comparison(instance_name, plot_path)
        print(f"  Guardado en: {plot_path}")
    
    # Mostrar análisis estadístico
    print("\n" + "="*60)
    print("ANÁLISIS ESTADÍSTICO")
    print("="*60)
    stats_df = comparison.generate_statistical_analysis()
    print(stats_df.to_string(index=False))
    
    print("\n" + "="*60)
    print("EXPERIMENTO FINALIZADO EXITOSAMENTE")
    print("="*60)

if __name__ == "__main__":
    main()
