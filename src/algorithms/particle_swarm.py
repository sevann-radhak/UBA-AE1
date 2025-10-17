"""
Optimización por Enjambre de Partículas (PSO) para el Problema del Viajante (TSP)
Trabajo Final - Algoritmos Evolutivos I

Nota: PSO tradicional está diseñado para espacios continuos, por lo que se adapta
para TSP usando representación de permutaciones y operadores específicos.
"""

import random
import numpy as np
from typing import List, Tuple
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.tsp_utils import TSPInstance

class Particle:
    """Partícula para PSO adaptado a TSP"""
    
    def __init__(self, n_cities: int):
        self.n_cities = n_cities
        self.position = self._create_random_permutation()
        self.velocity = self._create_random_velocity()
        self.best_position = self.position.copy()
        self.best_fitness = float('inf')
        self.fitness = float('inf')
    
    def _create_random_permutation(self) -> List[int]:
        """Crea una permutación aleatoria (posición inicial)"""
        permutation = list(range(self.n_cities))
        random.shuffle(permutation)
        return permutation
    
    def _create_random_velocity(self) -> List[Tuple[int, int]]:
        """Crea una velocidad inicial aleatoria (lista de swaps)"""
        velocity = []
        n_swaps = random.randint(1, self.n_cities // 2)
        
        for _ in range(n_swaps):
            i, j = random.sample(range(self.n_cities), 2)
            velocity.append((i, j))
        
        return velocity
    
    def apply_velocity(self) -> List[int]:
        """Aplica la velocidad a la posición actual"""
        new_position = self.position.copy()
        
        for i, j in self.velocity:
            if 0 <= i < self.n_cities and 0 <= j < self.n_cities:
                new_position[i], new_position[j] = new_position[j], new_position[i]
        
        return new_position
    
    def update_velocity(self, global_best_position: List[int], 
                       w: float = 0.9, c1: float = 2.0, c2: float = 2.0):
        """Actualiza la velocidad de la partícula"""
        new_velocity = []
        
        # Componente cognitivo (hacia mejor posición personal)
        cognitive_swaps = self._get_swaps_to_target(self.position, self.best_position)
        for swap in cognitive_swaps:
            if random.random() < c1:
                new_velocity.append(swap)
        
        # Componente social (hacia mejor posición global)
        social_swaps = self._get_swaps_to_target(self.position, global_best_position)
        for swap in social_swaps:
            if random.random() < c2:
                new_velocity.append(swap)
        
        # Componente de inercia
        for swap in self.velocity:
            if random.random() < w:
                new_velocity.append(swap)
        
        # Limitar tamaño de velocidad
        max_velocity = self.n_cities // 2
        if len(new_velocity) > max_velocity:
            new_velocity = random.sample(new_velocity, max_velocity)
        
        self.velocity = new_velocity
    
    def _get_swaps_to_target(self, current: List[int], target: List[int]) -> List[Tuple[int, int]]:
        """Calcula los swaps necesarios para ir de current a target"""
        swaps = []
        current_copy = current.copy()
        
        for i in range(len(current_copy)):
            if current_copy[i] != target[i]:
                # Encontrar la posición del elemento correcto
                for j in range(i + 1, len(current_copy)):
                    if current_copy[j] == target[i]:
                        swaps.append((i, j))
                        current_copy[i], current_copy[j] = current_copy[j], current_copy[i]
                        break
        
        return swaps
    
    def update_position(self):
        """Actualiza la posición de la partícula"""
        self.position = self.apply_velocity()
    
    def update_best(self, fitness: float):
        """Actualiza la mejor posición personal si es necesario"""
        if fitness < self.best_fitness:
            self.best_fitness = fitness
            self.best_position = self.position.copy()

class PSOTSP:
    """PSO adaptado para resolver TSP"""
    
    def __init__(self, n_particles: int = 30, max_iterations: int = 100,
                 w: float = 0.9, c1: float = 2.0, c2: float = 2.0):
        self.n_particles = n_particles
        self.max_iterations = max_iterations
        self.w = w  # Factor de inercia
        self.c1 = c1  # Factor cognitivo
        self.c2 = c2  # Factor social
        
        # Parámetros adaptativos
        self.w_min = 0.4
        self.w_max = 0.9
    
    def create_swarm(self, n_cities: int) -> List[Particle]:
        """Crea un enjambre de partículas"""
        return [Particle(n_cities) for _ in range(self.n_particles)]
    
    def evaluate_particle(self, particle: Particle, tsp_instance: TSPInstance) -> float:
        """Evalúa una partícula"""
        return tsp_instance.calculate_tour_distance(particle.position)
    
    def find_global_best(self, swarm: List[Particle]) -> Tuple[List[int], float]:
        """Encuentra la mejor posición global"""
        best_particle = min(swarm, key=lambda p: p.best_fitness)
        return best_particle.best_position.copy(), best_particle.best_fitness
    
    def update_inertia_weight(self, iteration: int):
        """Actualiza el factor de inercia de forma adaptativa"""
        self.w = self.w_max - (self.w_max - self.w_min) * (iteration / self.max_iterations)
    
    def optimize(self, tsp_instance: TSPInstance) -> Tuple[List[int], List[float]]:
        """Ejecuta la optimización PSO"""
        n_cities = tsp_instance.n_cities
        
        # Crear enjambre
        swarm = self.create_swarm(n_cities)
        
        # Evaluar partículas iniciales
        for particle in swarm:
            particle.fitness = self.evaluate_particle(particle, tsp_instance)
            particle.update_best(particle.fitness)
        
        # Encontrar mejor global inicial
        global_best_position, global_best_fitness = self.find_global_best(swarm)
        
        # Almacenar datos de convergencia
        convergence_data = [global_best_fitness]
        
        # Iteraciones principales
        for iteration in range(self.max_iterations):
            # Actualizar factor de inercia
            self.update_inertia_weight(iteration)
            
            # Actualizar cada partícula
            for particle in swarm:
                # Actualizar velocidad
                particle.update_velocity(global_best_position, self.w, self.c1, self.c2)
                
                # Actualizar posición
                particle.update_position()
                
                # Evaluar nueva posición
                particle.fitness = self.evaluate_particle(particle, tsp_instance)
                
                # Actualizar mejor personal
                particle.update_best(particle.fitness)
            
            # Actualizar mejor global
            current_global_best_position, current_global_best_fitness = self.find_global_best(swarm)
            
            if current_global_best_fitness < global_best_fitness:
                global_best_position = current_global_best_position.copy()
                global_best_fitness = current_global_best_fitness
            
            # Guardar datos de convergencia
            convergence_data.append(global_best_fitness)
            
            # Mostrar progreso cada 10 iteraciones
            if iteration % 10 == 0:
                print(f"Iteración {iteration}: Mejor distancia = {global_best_fitness:.2f}")
        
        return global_best_position, convergence_data

def particle_swarm_tsp(tsp_instance: TSPInstance, **kwargs) -> Tuple[List[int], List[float]]:
    """
    Función wrapper para PSO
    
    Args:
        tsp_instance: Instancia del TSP
        **kwargs: Parámetros del PSO
    
    Returns:
        Tuple con el mejor tour y datos de convergencia
    """
    # Parámetros por defecto
    default_params = {
        'n_particles': 30,
        'max_iterations': 100,
        'w': 0.9,
        'c1': 2.0,
        'c2': 2.0
    }
    
    # Actualizar parámetros con los proporcionados
    default_params.update(kwargs)
    
    # Crear y ejecutar PSO
    pso = PSOTSP(**default_params)
    return pso.optimize(tsp_instance)

# Función para experimentos
def run_pso_experiment(tsp_instance: TSPInstance, n_runs: int = 10) -> List[dict]:
    """
    Ejecuta múltiples runs del PSO para análisis estadístico
    
    Args:
        tsp_instance: Instancia del TSP
        n_runs: Número de ejecuciones independientes
    
    Returns:
        Lista de resultados de cada run
    """
    results = []
    
    for run in range(n_runs):
        print(f"PSO - Run {run + 1}/{n_runs}")
        
        # Configuración específica para experimentos
        config = {
            'n_particles': 30,
            'max_iterations': 100,
            'w': 0.9,
            'c1': 2.0,
            'c2': 2.0
        }
        
        best_tour, convergence_data = particle_swarm_tsp(tsp_instance, **config)
        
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
    
    # Ejecutar PSO
    best_tour, convergence_data = particle_swarm_tsp(tsp_instance)
    
    print(f"\nMejor tour encontrado: {best_tour}")
    print(f"Distancia del mejor tour: {tsp_instance.calculate_tour_distance(best_tour):.2f}")
    
    # Visualizar resultado
    tsp_instance.plot_tour(best_tour, "PSO - Mejor Tour")
