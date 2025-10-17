"""
Optimización por Colonia de Hormigas (ACO) para el Problema del Viajante (TSP)
Trabajo Final - Algoritmos Evolutivos I
"""

import random
import numpy as np
from typing import List, Tuple, Set
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.tsp_utils import TSPInstance

class Ant:
    """Hormiga para el algoritmo ACO"""
    
    def __init__(self, n_cities: int):
        self.n_cities = n_cities
        self.tour = []
        self.visited = set()
        self.tour_length = 0.0
    
    def reset(self):
        """Reinicia la hormiga para una nueva construcción de tour"""
        self.tour = []
        self.visited = set()
        self.tour_length = 0.0
    
    def visit_city(self, city: int):
        """Marca una ciudad como visitada"""
        self.tour.append(city)
        self.visited.add(city)
    
    def can_visit(self, city: int) -> bool:
        """Verifica si la hormiga puede visitar una ciudad"""
        return city not in self.visited
    
    def get_unvisited_cities(self) -> List[int]:
        """Retorna las ciudades no visitadas"""
        return [city for city in range(self.n_cities) if city not in self.visited]
    
    def complete_tour(self, start_city: int = 0):
        """Completa el tour regresando a la ciudad inicial"""
        if self.tour and self.tour[0] != start_city:
            self.tour.append(start_city)

class ACO_TSP:
    """Algoritmo de Colonia de Hormigas para TSP"""
    
    def __init__(self, n_ants: int = 20, n_iterations: int = 100,
                 alpha: float = 1.0, beta: float = 2.0, 
                 rho: float = 0.5, Q: float = 100.0):
        self.n_ants = n_ants
        self.n_iterations = n_iterations
        self.alpha = alpha  # Influencia de las feromonas
        self.beta = beta    # Influencia de la información heurística
        self.rho = rho      # Tasa de evaporación
        self.Q = Q          # Constante de depósito de feromonas
        
        # Mejor solución encontrada
        self.best_tour = None
        self.best_length = float('inf')
    
    def initialize_pheromones(self, n_cities: int) -> np.ndarray:
        """Inicializa la matriz de feromonas"""
        # Inicializar con un valor pequeño
        initial_pheromone = 1.0 / n_cities
        pheromones = np.full((n_cities, n_cities), initial_pheromone)
        
        # No hay feromonas en la diagonal (misma ciudad)
        np.fill_diagonal(pheromones, 0.0)
        
        return pheromones
    
    def calculate_heuristic(self, tsp_instance: TSPInstance) -> np.ndarray:
        """Calcula la información heurística (inversa de la distancia)"""
        n = tsp_instance.n_cities
        heuristic = np.zeros((n, n))
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    distance = tsp_instance.distance_matrix[i][j]
                    heuristic[i][j] = 1.0 / distance if distance > 0 else 0.0
        
        return heuristic
    
    def calculate_probability(self, current_city: int, unvisited_cities: List[int],
                            pheromones: np.ndarray, heuristic: np.ndarray) -> List[float]:
        """Calcula las probabilidades de transición"""
        probabilities = []
        total = 0.0
        
        for city in unvisited_cities:
            pheromone = pheromones[current_city][city]
            heuristic_value = heuristic[current_city][city]
            
            # Fórmula de probabilidad: τ^α * η^β
            probability = (pheromone ** self.alpha) * (heuristic_value ** self.beta)
            probabilities.append(probability)
            total += probability
        
        # Normalizar probabilidades
        if total > 0:
            probabilities = [p / total for p in probabilities]
        else:
            # Si todas las probabilidades son 0, usar distribución uniforme
            probabilities = [1.0 / len(unvisited_cities)] * len(unvisited_cities)
        
        return probabilities
    
    def select_next_city(self, current_city: int, unvisited_cities: List[int],
                        pheromones: np.ndarray, heuristic: np.ndarray) -> int:
        """Selecciona la siguiente ciudad usando ruleta"""
        probabilities = self.calculate_probability(current_city, unvisited_cities, 
                                                 pheromones, heuristic)
        
        # Selección por ruleta
        r = random.random()
        cumulative_prob = 0.0
        
        for i, prob in enumerate(probabilities):
            cumulative_prob += prob
            if r <= cumulative_prob:
                return unvisited_cities[i]
        
        # Fallback: retornar la última ciudad
        return unvisited_cities[-1]
    
    def construct_solution(self, ant: Ant, start_city: int, 
                          pheromones: np.ndarray, heuristic: np.ndarray,
                          tsp_instance: TSPInstance):
        """Construye una solución para una hormiga"""
        ant.reset()
        current_city = start_city
        ant.visit_city(current_city)
        
        # Construir tour
        while len(ant.visited) < self.n_ants:
            unvisited = ant.get_unvisited_cities()
            if not unvisited:
                break
            
            next_city = self.select_next_city(current_city, unvisited, 
                                            pheromones, heuristic)
            ant.visit_city(next_city)
            current_city = next_city
        
        # Completar tour
        ant.complete_tour(start_city)
        
        # Calcular longitud del tour
        ant.tour_length = tsp_instance.calculate_tour_distance(ant.tour)
    
    def update_pheromones(self, ants: List[Ant], pheromones: np.ndarray):
        """Actualiza las feromonas"""
        n_cities = pheromones.shape[0]
        
        # Evaporación
        pheromones *= (1.0 - self.rho)
        
        # Refuerzo
        for ant in ants:
            if ant.tour_length > 0:
                # Calcular cantidad de feromona a depositar
                delta_pheromone = self.Q / ant.tour_length
                
                # Depositar feromonas en los arcos del tour
                for i in range(len(ant.tour) - 1):
                    current_city = ant.tour[i]
                    next_city = ant.tour[i + 1]
                    pheromones[current_city][next_city] += delta_pheromone
    
    def optimize(self, tsp_instance: TSPInstance) -> Tuple[List[int], List[float]]:
        """Ejecuta la optimización ACO"""
        n_cities = tsp_instance.n_cities
        
        # Inicializar feromonas y heurística
        pheromones = self.initialize_pheromones(n_cities)
        heuristic = self.calculate_heuristic(tsp_instance)
        
        # Crear hormigas
        ants = [Ant(n_cities) for _ in range(self.n_ants)]
        
        # Almacenar datos de convergencia
        convergence_data = []
        
        # Iteraciones principales
        for iteration in range(self.n_iterations):
            # Construir soluciones para todas las hormigas
            for ant in ants:
                start_city = random.randint(0, n_cities - 1)
                self.construct_solution(ant, start_city, pheromones, 
                                      heuristic, tsp_instance)
            
            # Actualizar mejor solución global
            for ant in ants:
                if ant.tour_length < self.best_length:
                    self.best_length = ant.tour_length
                    self.best_tour = ant.tour.copy()
            
            # Actualizar feromonas
            self.update_pheromones(ants, pheromones)
            
            # Guardar datos de convergencia
            convergence_data.append(self.best_length)
            
            # Mostrar progreso cada 10 iteraciones
            if iteration % 10 == 0:
                print(f"Iteración {iteration}: Mejor distancia = {self.best_length:.2f}")
        
        return self.best_tour, convergence_data

def ant_colony_tsp(tsp_instance: TSPInstance, **kwargs) -> Tuple[List[int], List[float]]:
    """
    Función wrapper para ACO
    
    Args:
        tsp_instance: Instancia del TSP
        **kwargs: Parámetros del ACO
    
    Returns:
        Tuple con el mejor tour y datos de convergencia
    """
    # Parámetros por defecto
    default_params = {
        'n_ants': 20,
        'n_iterations': 100,
        'alpha': 1.0,
        'beta': 2.0,
        'rho': 0.5,
        'Q': 100.0
    }
    
    # Actualizar parámetros con los proporcionados
    default_params.update(kwargs)
    
    # Crear y ejecutar ACO
    aco = ACO_TSP(**default_params)
    return aco.optimize(tsp_instance)

# Función para experimentos
def run_aco_experiment(tsp_instance: TSPInstance, n_runs: int = 10) -> List[dict]:
    """
    Ejecuta múltiples runs del ACO para análisis estadístico
    
    Args:
        tsp_instance: Instancia del TSP
        n_runs: Número de ejecuciones independientes
    
    Returns:
        Lista de resultados de cada run
    """
    results = []
    
    for run in range(n_runs):
        print(f"ACO - Run {run + 1}/{n_runs}")
        
        # Configuración específica para experimentos
        config = {
            'n_ants': 20,
            'n_iterations': 100,
            'alpha': 1.0,
            'beta': 2.0,
            'rho': 0.5,
            'Q': 100.0
        }
        
        best_tour, convergence_data = ant_colony_tsp(tsp_instance, **config)
        
        results.append({
            'run': run,
            'best_tour': best_tour,
            'best_distance': tsp_instance.calculate_tour_distance(best_tour),
            'convergence_data': convergence_data
        })
    
    return results

if __name__ == "__main__":
    # Ejemplo de uso
    from utils.tsp_utils import generate_known_tsp_instances
    
    # Cargar instancia de prueba
    instances = generate_known_tsp_instances()
    tsp_instance = instances["small_5"]
    
    print(f"Resolviendo TSP: {tsp_instance.name}")
    print(f"Número de ciudades: {tsp_instance.n_cities}")
    
    # Ejecutar ACO
    best_tour, convergence_data = ant_colony_tsp(tsp_instance)
    
    print(f"\nMejor tour encontrado: {best_tour}")
    print(f"Distancia del mejor tour: {tsp_instance.calculate_tour_distance(best_tour):.2f}")
    
    # Visualizar resultado
    tsp_instance.plot_tour(best_tour, "ACO - Mejor Tour")
