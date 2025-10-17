"""
Algoritmo Genético para el Problema del Viajante (TSP)
Trabajo Final - Algoritmos Evolutivos I
"""

import random
import numpy as np
from typing import List, Tuple
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.tsp_utils import TSPInstance

class GeneticAlgorithmTSP:
    """Algoritmo Genético para resolver TSP"""
    
    def __init__(self, population_size: int = 50, mutation_rate: float = 0.1, 
                 crossover_rate: float = 0.8, generations: int = 100,
                 tournament_size: int = 3, elitism: bool = True):
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.generations = generations
        self.tournament_size = tournament_size
        self.elitism = elitism
    
    def create_individual(self, n_cities: int) -> List[int]:
        """Crea un individuo aleatorio (tour válido)"""
        individual = list(range(n_cities))
        random.shuffle(individual)
        return individual
    
    def create_population(self, n_cities: int) -> List[List[int]]:
        """Crea una población inicial"""
        return [self.create_individual(n_cities) for _ in range(self.population_size)]
    
    def evaluate_individual(self, individual: List[int], tsp_instance: TSPInstance) -> float:
        """Evalúa un individuo (calcula la distancia del tour)"""
        return tsp_instance.calculate_tour_distance(individual)
    
    def tournament_selection(self, population: List[List[int]], 
                           fitness_values: List[float]) -> List[int]:
        """Selección por torneo"""
        tournament = random.sample(list(zip(population, fitness_values)), self.tournament_size)
        tournament.sort(key=lambda x: x[1])  # Ordenar por fitness (menor distancia es mejor)
        return tournament[0][0]  # Retornar el mejor del torneo
    
    def order_crossover(self, parent1: List[int], parent2: List[int]) -> Tuple[List[int], List[int]]:
        """Cruce por orden (Order Crossover - OX)"""
        n = len(parent1)
        
        # Seleccionar dos puntos de corte aleatorios
        start = random.randint(0, n - 2)
        end = random.randint(start + 1, n - 1)
        
        # Crear hijos
        child1 = [-1] * n
        child2 = [-1] * n
        
        # Copiar el segmento del padre 1 al hijo 1
        child1[start:end+1] = parent1[start:end+1]
        
        # Copiar el segmento del padre 2 al hijo 2
        child2[start:end+1] = parent2[start:end+1]
        
        # Completar hijo 1 con elementos del padre 2
        pointer = 0
        for i in range(n):
            if child1[i] == -1:
                while parent2[pointer] in child1:
                    pointer += 1
                child1[i] = parent2[pointer]
                pointer += 1
        
        # Completar hijo 2 con elementos del padre 1
        pointer = 0
        for i in range(n):
            if child2[i] == -1:
                while parent1[pointer] in child2:
                    pointer += 1
                child2[i] = parent1[pointer]
                pointer += 1
        
        return child1, child2
    
    def swap_mutation(self, individual: List[int]) -> List[int]:
        """Mutación por intercambio (swap)"""
        mutated = individual.copy()
        
        if random.random() < self.mutation_rate:
            # Seleccionar dos posiciones aleatorias
            pos1, pos2 = random.sample(range(len(mutated)), 2)
            # Intercambiar
            mutated[pos1], mutated[pos2] = mutated[pos2], mutated[pos1]
        
        return mutated
    
    def evolve(self, tsp_instance: TSPInstance) -> Tuple[List[int], List[float]]:
        """Ejecuta el algoritmo genético"""
        n_cities = tsp_instance.n_cities
        
        # Crear población inicial
        population = self.create_population(n_cities)
        
        # Almacenar datos de convergencia
        convergence_data = []
        
        for generation in range(self.generations):
            # Evaluar población
            fitness_values = [self.evaluate_individual(ind, tsp_instance) for ind in population]
            
            # Guardar mejor fitness de la generación
            best_fitness = min(fitness_values)
            convergence_data.append(best_fitness)
            
            # Crear nueva población
            new_population = []
            
            # Elitismo: mantener el mejor individuo
            if self.elitism:
                best_idx = fitness_values.index(best_fitness)
                new_population.append(population[best_idx])
            
            # Generar el resto de la población
            while len(new_population) < self.population_size:
                # Selección de padres
                parent1 = self.tournament_selection(population, fitness_values)
                parent2 = self.tournament_selection(population, fitness_values)
                
                # Cruce
                if random.random() < self.crossover_rate:
                    child1, child2 = self.order_crossover(parent1, parent2)
                else:
                    child1, child2 = parent1.copy(), parent2.copy()
                
                # Mutación
                child1 = self.swap_mutation(child1)
                child2 = self.swap_mutation(child2)
                
                # Añadir hijos a la nueva población
                new_population.extend([child1, child2])
            
            # Ajustar tamaño de población si es necesario
            if len(new_population) > self.population_size:
                new_population = new_population[:self.population_size]
            
            population = new_population
            
            # Mostrar progreso cada 10 generaciones
            if generation % 10 == 0:
                print(f"Generación {generation}: Mejor distancia = {best_fitness:.2f}")
        
        # Encontrar el mejor individuo final
        final_fitness = [self.evaluate_individual(ind, tsp_instance) for ind in population]
        best_idx = final_fitness.index(min(final_fitness))
        best_individual = population[best_idx]
        
        return best_individual, convergence_data

def genetic_algorithm_tsp(tsp_instance: TSPInstance, **kwargs) -> Tuple[List[int], List[float]]:
    """
    Función wrapper para el algoritmo genético
    
    Args:
        tsp_instance: Instancia del TSP
        **kwargs: Parámetros del algoritmo genético
    
    Returns:
        Tuple con el mejor tour y datos de convergencia
    """
    # Parámetros por defecto
    default_params = {
        'population_size': 50,
        'mutation_rate': 0.1,
        'crossover_rate': 0.8,
        'generations': 100,
        'tournament_size': 3,
        'elitism': True
    }
    
    # Actualizar parámetros con los proporcionados
    default_params.update(kwargs)
    
    # Crear y ejecutar algoritmo
    ga = GeneticAlgorithmTSP(**default_params)
    return ga.evolve(tsp_instance)

# Función para experimentos
def run_genetic_algorithm_experiment(tsp_instance: TSPInstance, 
                                   n_runs: int = 10) -> List[dict]:
    """
    Ejecuta múltiples runs del algoritmo genético para análisis estadístico
    
    Args:
        tsp_instance: Instancia del TSP
        n_runs: Número de ejecuciones independientes
    
    Returns:
        Lista de resultados de cada run
    """
    results = []
    
    for run in range(n_runs):
        print(f"GA - Run {run + 1}/{n_runs}")
        
        # Configuración específica para experimentos
        config = {
            'population_size': 50,
            'mutation_rate': 0.1,
            'crossover_rate': 0.8,
            'generations': 100,
            'tournament_size': 3,
            'elitism': True
        }
        
        best_tour, convergence_data = genetic_algorithm_tsp(tsp_instance, **config)
        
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
    
    # Ejecutar algoritmo genético
    best_tour, convergence_data = genetic_algorithm_tsp(tsp_instance)
    
    print(f"\nMejor tour encontrado: {best_tour}")
    print(f"Distancia del mejor tour: {tsp_instance.calculate_tour_distance(best_tour):.2f}")
    
    # Visualizar resultado
    tsp_instance.plot_tour(best_tour, "Algoritmo Genético - Mejor Tour")
