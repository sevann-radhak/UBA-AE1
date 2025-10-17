#!/usr/bin/env python3
"""
Script principal para ejecutar el experimento comparativo
Trabajo Final - Algoritmos Evolutivos I
"""

import sys
import os

# Añadir el directorio src al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.experiments.comparison_experiment import main

if __name__ == "__main__":
    main()
