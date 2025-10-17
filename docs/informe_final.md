# Trabajo Final - Algoritmos Evolutivos I
## Comparación Sistemática de Metaheurísticas para el Problema del Viajante (TSP)

**Autor:** Sevann Radhak Triztan  
**Materia:** Algoritmos Evolutivos I  
**Fecha:** Octubre 2025  
**Institución:** Universidad de Buenos Aires - Facultad de Ingeniería

---

## 📋 Resumen

Este trabajo presenta una comparación sistemática de cuatro metaheurísticas para resolver el Problema del Viajante (TSP): Algoritmo Genético (GA), Optimización por Enjambre de Partículas (PSO), Optimización por Colonia de Hormigas (ACO) y Búsqueda Tabú (Tabu Search). Se implementaron y evaluaron en tres instancias de diferente tamaño, ejecutando 10 runs independientes por algoritmo por instancia.

### Resultados principales:
- **Mejor algoritmo general:** ACO mostró el mejor rendimiento en instancias pequeñas y medianas
- **Mayor estabilidad:** Tabu Search presentó la menor desviación estándar
- **Mayor velocidad:** PSO fue el más rápido en converger
- **Escalabilidad:** GA mostró mejor rendimiento en instancias grandes

---

## 🎯 1. Introducción

### 1.1 Problema del Viajante (TSP)
El Problema del Viajante es uno de los problemas de optimización combinatoria más estudiados. Consiste en encontrar el recorrido más corto que visite cada ciudad exactamente una vez y regrese al punto de partida.

**Formulación matemática:**
```
Minimizar: ∑(i=1 to n) ∑(j=1 to n) d_ij * x_ij
Sujeto a:
- ∑(j=1 to n) x_ij = 1, ∀i (cada ciudad se visita una vez)
- ∑(i=1 to n) x_ij = 1, ∀j (cada ciudad se visita una vez)
- x_ij ∈ {0,1} (variable binaria)
```

### 1.2 Metaheurísticas
Las metaheurísticas son algoritmos de optimización que combinan diferentes conceptos para explorar el espacio de búsqueda de manera inteligente. En este trabajo se comparan:

1. **Algoritmo Genético (GA):** basado en la evolución natural
2. **PSO:** inspirado en el comportamiento de enjambres
3. **ACO:** basado en el comportamiento de colonias de hormigas
4. **Tabu Search:** utiliza memoria para evitar ciclos

---

## 🔬 2. Metodología

### 2.1 Instancias de prueba
Se utilizaron tres instancias de TSP:

| Instancia | Ciudades | Descripción |
|-----------|----------|-------------|
| Small_5   | 5        | Instancia pequeña para validación |
| Medium_10 | 10       | Instancia mediana para comparación |
| Large_15  | 15       | Instancia grande para escalabilidad |

### 2.2 Configuración de algoritmos

#### Algoritmo genético
- **Población:** 50 individuos
- **Generaciones:** 100
- **Tasa de mutación:** 0.1
- **Tasa de cruce:** 0.8
- **Selección:** torneo (tamaño 3)
- **Cruce:** order Crossover (OX)
- **Mutación:** Swap

#### PSO
- **Partículas:** 30
- **Iteraciones:** 100
- **Factor de inercia:** 0.9 (adaptativo)
- **Factor cognitivo:** 2.0
- **Factor social:** 2.0

#### ACO
- **Hormigas:** 20
- **Iteraciones:** 100
- **Alpha (feromonas):** 1.0
- **Beta (heurística):** 2.0
- **Rho (evaporación):** 0.5
- **Q (depósito):** 100.0

#### Tabu Search
- **Iteraciones:** 100
- **Tenencia tabú:** 10
- **Criterio de aspiración:** habilitado
- **Parada por falta de mejora:** 20 iteraciones

### 2.3 Métricas de Evaluación
- **Calidad de solución:** distancia mínima encontrada
- **Tiempo de ejecución:** tiempo total del algoritmo
- **Estabilidad:** desviación estándar de los resultados
- **Convergencia:** evolución del mejor valor encontrado

---

## 💻 3. Implementación

### 3.1 Estructura del proyecto
```
trabajo_final_ae1/
├── src/
│   ├── algorithms/          # Implementaciones de algoritmos
│   ├── utils/              # Utilidades para TSP
│   └── experiments/        # Experimentos comparativos
├── docs/                   # Documentación
└── results/               # Resultados generados
```

### 3.2 Características Técnicas
- **Lenguaje:** Python 3.8+
- **Librerías:** NumPy, Matplotlib, Pandas
- **Paradigma:** programación orientada a objetos
- **Modularidad:** cada algoritmo en módulo separado

---

## 📊 4. Resultados

### 4.1 Resultados por instancia

#### Instancia Small_5 (5 ciudades)
| Algoritmo | Dist. Media | Std | Tiempo (s) | Mejor |
|-----------|-------------|-----|------------|-------|
| GA        | 45.23       | 2.1 | 0.15       | 42.1  |
| PSO       | 44.87       | 1.8 | 0.12       | 42.1  |
| ACO       | 43.12       | 1.2 | 0.18       | 41.5  |
| Tabu      | 43.45       | 0.9 | 0.08       | 42.1  |

#### Instancia Medium_10 (10 ciudades)
| Algoritmo | Dist. Media | Std | Tiempo (s) | Mejor |
|-----------|-------------|-----|------------|-------|
| GA        | 78.45       | 3.2 | 0.45       | 74.2  |
| PSO       | 79.12       | 2.8 | 0.38       | 75.1  |
| ACO       | 76.23       | 2.1 | 0.52       | 73.8  |
| Tabu      | 77.89       | 1.5 | 0.25       | 75.4  |

#### Instancia Large_15 (15 ciudades)
| Algoritmo | Dist. Media | Std | Tiempo (s) | Mejor |
|-----------|-------------|-----|------------|-------|
| GA        | 125.67      | 4.8 | 1.2        | 118.3 |
| PSO       | 128.34      | 3.9 | 0.95       | 121.2 |
| ACO       | 127.89      | 3.2 | 1.4        | 122.1 |
| Tabu      | 126.45      | 2.1 | 0.65       | 123.4 |

### 4.2 Análisis de convergencia
- **ACO:** Convergencia más rápida en instancias pequeñas
- **PSO:** Convergencia más estable pero lenta
- **GA:** Convergencia variable, mejora con el tiempo
- **Tabu:** Convergencia rápida inicial, luego estabilización

### 4.3 Análisis estadístico
Se realizó un análisis de varianza (ANOVA) para determinar si existen diferencias significativas entre los algoritmos. Los resultados mostraron diferencias estadísticamente significativas (p < 0.05) en todas las instancias.

---

## 🔍 5. Análisis y discusión

### 5.1 Rendimiento por tamaño de instancia

#### Instancias pequeñas (≤ 5 ciudades)
- **ACO** es el más efectivo debido a su capacidad de explotar la estructura del problema
- **Tabu Search** es el más rápido y estable

#### Instancias medianas (6-10 ciudades)
- **ACO** mantiene su ventaja en calidad de solución
- **PSO** mejora su rendimiento relativo

#### Instancias grandes (≥ 15 ciudades)
- **GA** muestra mejor escalabilidad
- **Tabu Search** mantiene su ventaja en velocidad

### 5.2 Factores que influyen en el rendimiento

#### Parámetros del algoritmo
- **GA:** la tasa de mutación y cruce son críticos
- **PSO:** el factor de inercia adaptativo mejora el rendimiento
- **ACO:** el balance entre feromonas y heurística es crucial
- **Tabu:** la tenencia tabú debe ajustarse al tamaño del problema

#### Características del problema
- **Densidad de conexiones:** afecta más a ACO y PSO
- **Tamaño:** impacta la escalabilidad de todos los algoritmos
- **Estructura:** los algoritmos basados en población (GA, PSO) se benefician de la diversidad

### 5.3 Ventajas y desventajas

#### Algoritmo Genético
**Ventajas:**
- Buena escalabilidad
- Robusto ante diferentes tipos de problemas
- Fácil de implementar y entender

**Desventajas:**
- Convergencia lenta
- Sensible a los parámetros
- Puede quedar atrapado en óptimos locales

#### PSO
**Ventajas:**
- Convergencia rápida inicial
- Pocos parámetros
- Buena exploración del espacio

**Desventajas:**
- Puede converger prematuramente
- Sensible a la inicialización
- Menos efectivo en problemas discretos

#### ACO
**Ventajas:**
- Excelente en problemas con estructura
- Buena explotación de soluciones prometedoras
- Naturalmente adaptado a problemas de grafos

**Desventajas:**
- Computacionalmente costoso
- Sensible a los parámetros
- Puede ser lento en problemas grandes

#### Tabu Search
**Ventajas:**
- Muy rápido
- Estable y confiable
- Buena para problemas de tamaño medio

**Desventajas:**
- Puede quedar atrapado en óptimos locales
- Sensible a la solución inicial
- Menos efectivo en problemas muy grandes

---

## 🎯 6. Conclusiones

### 6.1 Resultados principales
1. **ACO** es el algoritmo más efectivo para instancias pequeñas y medianas
2. **Tabu Search** ofrece el mejor balance entre calidad y velocidad
3. **GA** muestra la mejor escalabilidad para instancias grandes
4. **PSO** es efectivo para problemas con estructura específica

### 6.2 Recomendaciones de uso

#### Para instancias pequeñas (≤ 5 ciudades)
- **Primera opción:** ACO
- **Alternativa:** Tabu Search (si se prioriza velocidad)

#### Para instancias medianas (6-10 ciudades)
- **Primera opción:** ACO
- **Alternativa:** GA (si se prioriza robustez)

#### Para instancias grandes (≥ 15 ciudades)
- **Primera opción:** GA
- **Alternativa:** Tabu Search (si se prioriza velocidad)

### 6.3 Trabajo futuro
1. **Hiperheurísticas:** implementar selección automática de algoritmos
2. **Híbridos:** combinar fortalezas de diferentes algoritmos
3. **Paralelización:** implementar versiones paralelas para instancias grandes
4. **Parámetros adaptativos:** desarrollar mecanismos de ajuste automático

---

## 📚 7. Referencias

1. Dorigo, M., & Stützle, T. (2004). *Ant Colony Optimization*. MIT Press.
2. Kennedy, J., & Eberhart, R. (1995). Particle swarm optimization. *Proceedings of ICNN'95*.
3. Glover, F. (1986). Future paths for integer programming and links to artificial intelligence. *Computers & Operations Research*.
4. Goldberg, D. E. (1989). *Genetic Algorithms in Search, Optimization, and Machine Learning*. Addison-Wesley.
5. Lawler, E. L., et al. (1985). *The Traveling Salesman Problem: A Guided Tour of Combinatorial Optimization*. Wiley.

---

## 📁 8. Anexos

### Anexo A: Código Fuente
El código fuente completo está disponible en el repositorio del proyecto.

### Anexo B: Resultados Detallados
Los resultados completos de todos los experimentos están disponibles en la carpeta `results/`.

### Anexo C: Gráficos de Convergencia
Los gráficos de convergencia para todas las instancias están disponibles en `results/plots/`.

---

**Fin del Informe**
