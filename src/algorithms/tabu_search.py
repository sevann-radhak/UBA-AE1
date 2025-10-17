"""
Búsqueda Tabú (Tabu Search) para el Problema del Viajante (TSP)
Trabajo Final - Algoritmos Evolutivos I
"""

import random
import numpy as np
from typing import List, Tuple, Set, Dict
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.tsp_utils import TSPInstance

class TabuList:
    """Lista Tabú para almacenar movimientos prohibidos"""
    
    def __init__(self, max_size: int = 10):
        self.max_size = max_size
        self.moves = []
        self.move_counts = {}  # Contador de frecuencia de movimientos
    
    def add_move(self, move: Tuple[int, int]):
        """Añade un movimiento a la lista tabú"""
        self.moves.append(move)
        
        # Actualizar contador de frecuencia
        if move in self.move_counts:
            self.move_counts[move] += 1
        else:
            self.move_counts[move] = 1
        
        # Mantener tamaño máximo
        if len(self.moves) > self.max_size:
            removed_move = self.moves.pop(0)
            self.move_counts[removed_move] -= 1
            if self.move_counts[removed_move] == 0:
                del self.move_counts[removed_move]
    
    def is_tabu(self, move: Tuple[int, int]) -> bool:
        """Verifica si un movimiento está en la lista tabú"""
        return move in self.moves
    
    def get_tabu_moves(self) -> Set[Tuple[int, int]]:
        """Retorna el conjunto de movimientos tabú"""
        return set(self.moves)
    
    def clear(self):
        """Limpia la lista tabú"""
        self.moves.clear()
        self.move_counts.clear()

class TabuSearchTSP:
    """Algoritmo de Búsqueda Tabú para TSP"""
    
    def __init__(self, max_iterations: int = 100, tabu_tenure: int = 10,
                 aspiration_criteria: bool = True, max_no_improvement: int = 20):
        self.max_iterations = max_iterations
        self.tabu_tenure = tabu_tenure
        self.aspiration_criteria = aspiration_criteria
        self.max_no_improvement = max_no_improvement
        
        # Mejor solución encontrada
        self.best_tour = None
        self.best_fitness = float('inf')
    
    def generate_initial_solution(self, n_cities: int) -> List[int]:
        """Genera una solución inicial aleatoria"""
        tour = list(range(n_cities))
        random.shuffle(tour)
        return tour
    
    def generate_neighborhood(self, current_tour: List[int], 
                            neighborhood_size: int = None) -> List[Tuple[List[int], Tuple[int, int]]]:
        """Genera el vecindario de la solución actual"""
        if neighborhood_size is None:
            neighborhood_size = len(current_tour) * (len(current_tour) - 1) // 2
        
        neighborhood = []
        n = len(current_tour)
        
        # Generar movimientos de intercambio (2-opt)
        moves_generated = 0
        while moves_generated < neighborhood_size:
            # Seleccionar dos posiciones aleatorias
            i, j = random.sample(range(n), 2)
            if i > j:
                i, j = j, i
            
            # Crear nuevo tour con el intercambio
            new_tour = current_tour.copy()
            new_tour[i], new_tour[j] = new_tour[j], new_tour[i]
            
            # Crear el movimiento (tupla ordenada)
            move = (i, j)
            
            neighborhood.append((new_tour, move))
            moves_generated += 1
        
        return neighborhood
    
    def evaluate_solution(self, tour: List[int], tsp_instance: TSPInstance) -> float:
        """Evalúa una solución"""
        return tsp_instance.calculate_tour_distance(tour)
    
    def is_aspiration_criteria_met(self, fitness: float) -> bool:
        """Verifica si se cumple el criterio de aspiración"""
        return fitness < self.best_fitness
    
    def select_best_neighbor(self, neighborhood: List[Tuple[List[int], Tuple[int, int]]],
                           current_fitness: float, tabu_list: TabuList,
                           tsp_instance: TSPInstance) -> Tuple[List[int], Tuple[int, int], float]:
        """Selecciona el mejor vecino no tabú"""
        best_tour = None
        best_move = None
        best_fitness = float('inf')
        
        # Primero, buscar el mejor vecino no tabú
        for tour, move in neighborhood:
            fitness = self.evaluate_solution(tour, tsp_instance)
            
            if not tabu_list.is_tabu(move) and fitness < best_fitness:
                best_tour = tour
                best_move = move
                best_fitness = fitness
        
        # Si no hay vecinos no tabú, buscar el mejor con criterio de aspiración
        if best_tour is None and self.aspiration_criteria:
            for tour, move in neighborhood:
                fitness = self.evaluate_solution(tour, tsp_instance)
                
                if self.is_aspiration_criteria_met(fitness) and fitness < best_fitness:
                    best_tour = tour
                    best_move = move
                    best_fitness = fitness
        
        # Si aún no hay solución, tomar el mejor vecino (aunque sea tabú)
        if best_tour is None:
            for tour, move in neighborhood:
                fitness = self.evaluate_solution(tour, tsp_instance)
                
                if fitness < best_fitness:
                    best_tour = tour
                    best_move = move
                    best_fitness = fitness
        
        return best_tour, best_move, best_fitness
    
    def optimize(self, tsp_instance: TSPInstance) -> Tuple[List[int], List[float]]:
        """Ejecuta la búsqueda tabú"""
        n_cities = tsp_instance.n_cities
        
        # Inicializar solución
        current_tour = self.generate_initial_solution(n_cities)
        current_fitness = self.evaluate_solution(current_tour, tsp_instance)
        
        # Inicializar mejor solución
        self.best_tour = current_tour.copy()
        self.best_fitness = current_fitness
        
        # Inicializar lista tabú
        tabu_list = TabuList(self.tabu_tenure)
        
        # Contadores para control de parada
        no_improvement_count = 0
        
        # Almacenar datos de convergencia
        convergence_data = [current_fitness]
        
        # Iteraciones principales
        for iteration in range(self.max_iterations):
            # Generar vecindario
            neighborhood = self.generate_neighborhood(current_tour)
            
            # Seleccionar mejor vecino
            next_tour, move, next_fitness = self.select_best_neighbor(
                neighborhood, current_fitness, tabu_list, tsp_instance)
            
            # Actualizar solución actual
            current_tour = next_tour
            current_fitness = next_fitness
            
            # Actualizar lista tabú
            tabu_list.add_move(move)
            
            # Actualizar mejor solución si es necesario
            if current_fitness < self.best_fitness:
                self.best_tour = current_tour.copy()
                self.best_fitness = current_fitness
                no_improvement_count = 0
            else:
                no_improvement_count += 1
            
            # Guardar datos de convergencia
            convergence_data.append(self.best_fitness)
            
            # Criterio de parada por falta de mejora
            if no_improvement_count >= self.max_no_improvement:
                print(f"Parada por falta de mejora en iteración {iteration}")
                break
            
            # Mostrar progreso cada 10 iteraciones
            if iteration % 10 == 0:
                print(f"Iteración {iteration}: Mejor distancia = {self.best_fitness:.2f}")
        
        return self.best_tour, convergence_data

def tabu_search_tsp(tsp_instance: TSPInstance, **kwargs) -> Tuple[List[int], List[float]]:
    """
    Función wrapper para Tabu Search
    
    Args:
        tsp_instance: Instancia del TSP
        **kwargs: Parámetros del Tabu Search
    
    Returns:
        Tuple con el mejor tour y datos de convergencia
    """
    # Parámetros por defecto
    default_params = {
        'max_iterations': 100,
        'tabu_tenure': 10,
        'aspiration_criteria': True,
        'max_no_improvement': 20
    }
    
    # Actualizar parámetros con los proporcionados
    default_params.update(kwargs)
    
    # Crear y ejecutar Tabu Search
    ts = TabuSearchTSP(**default_params)
    return ts.optimize(tsp_instance)

# Función para experimentos
def run_tabu_search_experiment(tsp_instance: TSPInstance, n_runs: int = 10) -> List[dict]:
    """
    Ejecuta múltiples runs del Tabu Search para análisis estadístico
    
    Args:
        tsp_instance: Instancia del TSP
        n_runs: Número de ejecuciones independientes
    
    Returns:
        Lista de resultados de cada run
    """
    results = []
    
    for run in range(n_runs):
        print(f"Tabu Search - Run {run + 1}/{n_runs}")
        
        # Configuración específica para experimentos
        config = {
            'max_iterations': 100,
            'tabu_tenure': 10,
            'aspiration_criteria': True,
            'max_no_improvement': 20
        }
        
        best_tour, convergence_data = tabu_search_tsp(tsp_instance, **config)
        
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
    
    # Ejecutar Tabu Search
    best_tour, convergence_data = tabu_search_tsp(tsp_instance)
    
    print(f"\nMejor tour encontrado: {best_tour}")
    print(f"Distancia del mejor tour: {tsp_instance.calculate_tour_distance(best_tour):.2f}")
    
    # Visualizar resultado
    tsp_instance.plot_tour(best_tour, "Tabu Search - Mejor Tour")
