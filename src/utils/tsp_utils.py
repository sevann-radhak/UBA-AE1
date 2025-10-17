"""
Utilidades para el Problema del Viajante (TSP)
Trabajo Final - Algoritmos Evolutivos I
"""

import numpy as np
import random
import matplotlib.pyplot as plt
from typing import List, Tuple, Dict
import time

class TSPInstance:
    """Clase para manejar instancias del TSP"""
    
    def __init__(self, cities: List[Tuple[float, float]], name: str = "TSP"):
        self.cities = cities
        self.name = name
        self.n_cities = len(cities)
        self.distance_matrix = self._calculate_distance_matrix()
    
    def _calculate_distance_matrix(self) -> np.ndarray:
        """Calcula la matriz de distancias entre todas las ciudades"""
        n = self.n_cities
        matrix = np.zeros((n, n))
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    x1, y1 = self.cities[i]
                    x2, y2 = self.cities[j]
                    matrix[i][j] = np.sqrt((x1 - x2)**2 + (y1 - y2)**2)
        
        return matrix
    
    def calculate_tour_distance(self, tour: List[int]) -> float:
        """Calcula la distancia total de un tour"""
        if len(tour) != self.n_cities:
            raise ValueError("El tour debe visitar todas las ciudades")
        
        total_distance = 0
        for i in range(len(tour)):
            current_city = tour[i]
            next_city = tour[(i + 1) % len(tour)]
            total_distance += self.distance_matrix[current_city][next_city]
        
        return total_distance
    
    def is_valid_tour(self, tour: List[int]) -> bool:
        """Verifica si un tour es válido (visita todas las ciudades exactamente una vez)"""
        if len(tour) != self.n_cities:
            return False
        
        return set(tour) == set(range(self.n_cities))
    
    def plot_tour(self, tour: List[int], title: str = "TSP Tour", save_path: str = None):
        """Visualiza un tour del TSP"""
        if not self.is_valid_tour(tour):
            raise ValueError("El tour no es válido")
        
        plt.figure(figsize=(10, 8))
        
        # Plotear ciudades
        x_coords = [self.cities[i][0] for i in range(self.n_cities)]
        y_coords = [self.cities[i][1] for i in range(self.n_cities)]
        
        plt.scatter(x_coords, y_coords, c='red', s=100, zorder=5)
        
        # Etiquetar ciudades
        for i, (x, y) in enumerate(self.cities):
            plt.annotate(str(i), (x, y), xytext=(5, 5), textcoords='offset points')
        
        # Plotear tour
        tour_x = [self.cities[tour[i]][0] for i in range(len(tour))]
        tour_y = [self.cities[tour[i]][1] for i in range(len(tour))]
        
        # Cerrar el tour
        tour_x.append(tour_x[0])
        tour_y.append(tour_y[0])
        
        plt.plot(tour_x, tour_y, 'b-', linewidth=2, alpha=0.7)
        
        # Configuración del gráfico
        plt.title(f"{title}\nDistancia: {self.calculate_tour_distance(tour):.2f}")
        plt.xlabel("Coordenada X")
        plt.ylabel("Coordenada Y")
        plt.grid(True, alpha=0.3)
        plt.axis('equal')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()

def generate_random_tsp_instance(n_cities: int, seed: int = None) -> TSPInstance:
    """Genera una instancia aleatoria del TSP"""
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)
    
    cities = []
    for _ in range(n_cities):
        x = random.uniform(0, 100)
        y = random.uniform(0, 100)
        cities.append((x, y))
    
    return TSPInstance(cities, f"Random_TSP_{n_cities}")

def generate_known_tsp_instances() -> Dict[str, TSPInstance]:
    """Genera instancias conocidas del TSP para testing"""
    instances = {}
    
    # Instancia pequeña (5 ciudades)
    small_cities = [(0, 0), (10, 0), (10, 10), (0, 10), (5, 5)]
    instances["small_5"] = TSPInstance(small_cities, "Small_5")
    
    # Instancia mediana (10 ciudades)
    medium_cities = [
        (20, 20), (40, 20), (40, 40), (20, 40), (30, 30),
        (10, 10), (50, 10), (50, 50), (10, 50), (30, 10)
    ]
    instances["medium_10"] = TSPInstance(medium_cities, "Medium_10")
    
    # Instancia grande (15 ciudades)
    large_cities = [
        (0, 0), (20, 0), (40, 0), (60, 0), (80, 0),
        (0, 20), (20, 20), (40, 20), (60, 20), (80, 20),
        (0, 40), (20, 40), (40, 40), (60, 40), (80, 40)
    ]
    instances["large_15"] = TSPInstance(large_cities, "Large_15")
    
    return instances

class ExperimentResults:
    """Clase para almacenar y analizar resultados de experimentos"""
    
    def __init__(self):
        self.results = {}
    
    def add_result(self, algorithm: str, instance: str, run: int, 
                   best_distance: float, execution_time: float, 
                   convergence_data: List[float]):
        """Añade un resultado de experimento"""
        if algorithm not in self.results:
            self.results[algorithm] = {}
        if instance not in self.results[algorithm]:
            self.results[algorithm][instance] = []
        
        self.results[algorithm][instance].append({
            'run': run,
            'best_distance': best_distance,
            'execution_time': execution_time,
            'convergence_data': convergence_data
        })
    
    def get_statistics(self, algorithm: str, instance: str) -> Dict:
        """Obtiene estadísticas para un algoritmo e instancia específicos"""
        if algorithm not in self.results or instance not in self.results[algorithm]:
            return {}
        
        runs = self.results[algorithm][instance]
        distances = [run['best_distance'] for run in runs]
        times = [run['execution_time'] for run in runs]
        
        return {
            'mean_distance': np.mean(distances),
            'std_distance': np.std(distances),
            'min_distance': np.min(distances),
            'max_distance': np.max(distances),
            'mean_time': np.mean(times),
            'std_time': np.std(times),
            'n_runs': len(runs)
        }
    
    def plot_convergence_comparison(self, instance: str, save_path: str = None):
        """Plotea comparación de convergencia para todos los algoritmos"""
        plt.figure(figsize=(12, 8))
        
        has_data = False
        
        for algorithm in self.results:
            if instance in self.results[algorithm]:
                runs = self.results[algorithm][instance]
                
                if not runs:
                    continue
                    
                # Calcular convergencia promedio
                max_iterations = max(len(run['convergence_data']) for run in runs if run['convergence_data'])
                if max_iterations == 0:
                    continue
                    
                avg_convergence = np.zeros(max_iterations)
                
                for run in runs:
                    convergence = run['convergence_data']
                    if convergence:
                        # Pad con el último valor si es necesario
                        padded = convergence + [convergence[-1]] * (max_iterations - len(convergence))
                        avg_convergence += np.array(padded)
                
                avg_convergence /= len(runs)
                
                plt.plot(avg_convergence, label=algorithm, linewidth=2)
                has_data = True
        
        if not has_data:
            plt.text(0.5, 0.5, f'No hay datos de convergencia para {instance}', 
                    ha='center', va='center', transform=plt.gca().transAxes, fontsize=14)
        
        plt.title(f"Comparación de Convergencia - {instance}")
        plt.xlabel("Iteración")
        plt.ylabel("Mejor Distancia Encontrada")
        if has_data:
            plt.legend()
        plt.grid(True, alpha=0.3)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def generate_summary_table(self) -> str:
        """Genera una tabla resumen de todos los resultados"""
        table = "RESUMEN DE RESULTADOS\n"
        table += "=" * 80 + "\n\n"
        
        for instance in ["small_5", "medium_10", "large_15"]:
            table += f"INSTANCIA: {instance}\n"
            table += "-" * 40 + "\n"
            table += f"{'Algoritmo':<15} {'Dist. Media':<12} {'Std':<8} {'Tiempo':<10} {'Runs':<6}\n"
            table += "-" * 40 + "\n"
            
            for algorithm in self.results:
                if instance in self.results[algorithm]:
                    stats = self.get_statistics(algorithm, instance)
                    table += f"{algorithm:<15} {stats['mean_distance']:<12.2f} "
                    table += f"{stats['std_distance']:<8.2f} {stats['mean_time']:<10.2f} "
                    table += f"{stats['n_runs']:<6}\n"
            
            table += "\n"
        
        return table

def benchmark_algorithm(algorithm_func, tsp_instance: TSPInstance, 
                       n_runs: int = 10, **kwargs) -> List[Dict]:
    """Ejecuta múltiples runs de un algoritmo y retorna resultados"""
    results = []
    
    for run in range(n_runs):
        print(f"Ejecutando run {run + 1}/{n_runs}...")
        
        start_time = time.time()
        best_tour, convergence_data = algorithm_func(tsp_instance, **kwargs)
        execution_time = time.time() - start_time
        
        best_distance = tsp_instance.calculate_tour_distance(best_tour)
        
        results.append({
            'run': run,
            'best_tour': best_tour,
            'best_distance': best_distance,
            'execution_time': execution_time,
            'convergence_data': convergence_data
        })
    
    return results
