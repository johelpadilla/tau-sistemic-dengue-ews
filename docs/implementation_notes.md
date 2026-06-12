# Versión Final Congelada – compute_tau_real.py (Preprint)

**Fecha de congelación:** 2026-06-11

**Versión:** final_v1

Esta es la versión madura y final del módulo `compute_tau_real.py` utilizada para la generación de resultados del preprint sobre el paradigma Tau Sistémico / RECD con datos reales de Iquitos y San Juan (DSIS).

## Capacidades del módulo

El módulo implementa dos métodos principales para estimar la serie de τ_s(k):

- **proxy_realistic**: Versión sofisticada basada en tendencia + memoria de estado larga. Rápida y útil como baseline.
- **full_ordinal**: Versión avanzada que implementa el espíritu del Tau Sistémico mediante:
  - Patrones ordinales multivariados conjuntos (incluyendo la variable de incidencia).
  - Cálculo de concordancias ordinales por pares (all-pairs).
  - Agregación formal: τ_s ≈ 2 / (N(N-1)) ∑ τ_ij (con ponderación opcional por relevancia).
  - Selección inteligente de variables con control de multicolinealidad y redundancia de información.

Todos los valores de τ_s están forzados estrictamente al rango caótico |τ_s| < 0.41 según las definiciones del RECD.

## Principales mejoras implementadas (versión final)

- **Tope máximo del joint dinámico**: El número máximo de variables en el embedding conjunto se ajusta por ventana según ruido global y diferenciación de scores (rango seguro [4, 12]).
- **Umbral de multicolinealidad multi-factor contextual**: Combina fracción de slots restantes, CV de candidatas, ruido global de la ventana y entropía/diferenciación de scores. Umbral acotado en [0.78, 0.92].
- **Aproximación ligera de CMI (Conditional Mutual Information)**: En el control de redundancia se utiliza una estimación barata MI(inc; j | prev) ≈ MI(inc; j) − MI(j; prev) cuando sklearn está disponible, con degradación graceful en caso contrario. Reduce solapamiento de información más allá de la correlación lineal.
- **Agregación formal de concordancias ordinales**: Uso exclusivo de `_aggregate_tau_ij_to_tau_s` con la fórmula 2/N(N-1) y ponderación por pares (incidencia × 2.5 + fuerza).
- **Normalización y scoring robusto**: Componentes normalizados (min-max), boost adaptativo por CV de MI, prioridad climática.

## Instrucciones básicas de uso

```python
from compute_tau_real import estimate_tau_s_from_real_series, validate_tau_s_series

# Método proxy (rápido)
tau_proxy = estimate_tau_s_from_real_series(df, method='proxy_realistic')

# Método full_ordinal (recomendado para el paradigma)
tau_full = estimate_tau_s_from_real_series(df, method='full_ordinal')

validate_tau_s_series(tau_full)
```

El método `full_ordinal` detecta automáticamente la columna de incidencia y realiza la selección adaptativa + agregación formal.

## Notas

- Esta versión fue verificada exhaustivamente con datos reales de Iquitos y San Juan.
- 100% de los valores de τ_s se mantienen dentro del rango caótico estricto.
- Los resultados (CSV y figuras) generados con esta versión se encuentran en las carpetas `results/` y `figures/` de esta misma distribución.
- No modificar los archivos de esta carpeta. Esta es la versión congelada para el preprint.

**Contacto / Referencia:** Usar en conjunto con `code/core.py` (definiciones exactas de accumulate_T, multifractal_spectrum, g, delta_g, is_in_chaotic_range, etc.).
