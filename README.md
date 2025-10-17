# Trabajo Final - Algoritmos Evolutivos I
## Comparación Sistemática de Metaheurísticas para el Problema del Viajante (TSP)

### 📋 Descripción
Este trabajo implementa y compara cuatro metaheurísticas para resolver el Problema del Viajante (TSP):
- Algoritmo Genético (GA)
- Optimización por Enjambre de Partículas (PSO)
- Optimización por Colonia de Hormigas (ACO)
- Búsqueda Tabú (Tabu Search)

### 🎯 Objetivos
- Comparar la efectividad de diferentes metaheurísticas en TSP
- Analizar convergencia, calidad de solución y tiempo de ejecución
- Proporcionar recomendaciones para la selección de algoritmos

### 📊 Estructura del Proyecto
```
trabajo_final_ae1/
├── README.md
├── src/
│   ├── algorithms/
│   │   ├── genetic_algorithm.py
│   │   ├── particle_swarm.py
│   │   ├── ant_colony.py
│   │   └── tabu_search.py
│   ├── utils/
│   │   ├── tsp_utils.py
│   │   └── visualization.py
│   └── experiments/
│       └── comparison_experiment.py
├── data/
│   └── tsp_instances/
├── results/
│   ├── tables/
│   ├── plots/
│   └── analysis/
└── docs/
    └── informe_final.md
```

### 🚀 Ejecución
```bash
cd trabajo_final_ae1
python src/experiments/comparison_experiment.py
```

### 📈 Resultados Esperados
- Tablas comparativas de rendimiento
- Gráficos de convergencia
- Análisis estadístico
- Recomendaciones de uso
