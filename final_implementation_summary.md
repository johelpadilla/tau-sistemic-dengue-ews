# Resumen Técnico – Implementación del método full_ordinal (compute_tau_real.py)

## Visión general del método full_ordinal

El método `full_ordinal` estima la serie τ_s(k) a partir de datos multivariados reales (incidencia + variables climáticas) mediante patrones ordinales conjuntos, sin depender de medidas de correlación paramétricas ni Kendall tau.

Por cada ventana temporal de tamaño N_WINDOW = 13:
1. Se seleccionan variables para el embedding conjunto (incidencia incluida obligatoriamente).
2. Se calculan concordancias ordinales entre **todos los pares** de variables del joint.
3. Se agrega el resultado mediante la fórmula formal del Tau Sistémico.

## Lógica de selección de variables

La selección se realiza en `_select_full_joint_vars` con los siguientes mecanismos maduros:

- **Scoring inicial**:
  - Componentes normalizados (min-max) de varianza + |correlación| con incidencia.
  - Mutual information (si sklearn disponible) con boost adaptativo según CV de los valores de MI.
  - Bonus para variables climáticas.

- **Tope máximo dinámico** (Opción 2):
  - Cuando `max_total=None`, el tamaño máximo del joint se determina dinámicamente por ventana.
  - Se calcula tras el scoring usando un helper `_compute_dynamic_joint_cap`.
  - Reglas: bajo ruido global + alta diferenciación de scores → permite hasta 10-12 variables; contexto ruidoso o baja diferenciación → 6-8.
  - Siempre clamp [4, 12] y respeta el número real de variables disponibles.

- **Control de multicolinealidad multi-factor**:
  - Umbral |correlación| adaptativo calculado en cada paso del greedy y en la fase de relleno.
  - Factores combinados:
    - Fracción de slots restantes (más permisivo cuando faltan muchas variables).
    - CV de las candidatas restantes (más estricto cuando hay clara jerarquía de calidad).
    - Ruido global de la ventana (proxy blend de promedio |corr| con incidencia + promedio de CV de columnas).
    - Diferenciación general de scores (CV de todos los scores normalizados del pool).
  - Umbral resultante siempre acotado en [0.78, 0.92].
  - Helper modular: `_compute_adaptive_multicol_threshold`.

- **Control de redundancia con aproximación ligera de CMI**:
  - Helper `_is_redundant` (llamado después del umbral adaptativo).
  - Primero aplica el umbral |corr| ya adaptativo.
  - Luego evalúa una aproximación barata de información condicional:
    ```
    MI(inc; j | prev) ≈ MI(inc; j) − MI(j ; prev)
    ```
    - MI(inc; ·) se reutiliza de los valores precomputados en `raw_mi`.
    - MI(j ; prev) se estima con una llamada ligera a `mutual_info_regression` (solo cuando |corr| > 0.25 y solo contra las variables ya seleccionadas).
  - Si la CMI aproximada es baja y existe dependencia moderada-alta con `prev`, la candidata se descarta (priorizando la de mayor score/MI).
  - Cuando sklearn no está disponible, se degrada gracefully usando |corr| como proxy de solapamiento + la diferencia de MI univariada.
  - Comportamiento intencionalmente conservador.

## Agregación de concordancias ordinales

Una vez construido el joint (w_full):

- Para cada variable del joint se extraen los patrones ordinales locales (m=2).
- Para cada par de variables (i, j) se calcula la fracción de ordenamientos por pares que coinciden usando `_permutation_pairwise_agreement`.
- Estos valores en [0,1] se escalan a τ_ij-like ≈ (agree − 0.5) × 0.82 (acotado en el rango caótico).
- La agregación final se realiza **exclusivamente** mediante:
  ```python
  tau_s = _aggregate_tau_ij_to_tau_s(tau_ij_list, weights=pair_weights, n_vars_joint=n_joint)
  ```
  donde se aplica (cuando es posible) la fórmula formal:
  ```
  τ_s(k) = 2 / (N (N-1)) × Σ τ_ij(k)
  ```
  con ponderación por pares: w = 2.5 si el par incluye la incidencia + (1 + |τ_ij|).

- Se fuerza `np.clip(tau_s, -0.409, 0.409)` y se valida con `is_in_chaotic_range`.

## Notas importantes para el preprint

- El método full_ordinal es 0/1 puro ordinal (sin componente de Kendall).
- Toda la agregación pasa por `_aggregate_tau_ij_to_tau_s` con la fórmula formal.
- La selección es contextual por ventana (ruido + calidad) y utiliza una aproximación ligera pero efectiva de redundancia de información condicional.
- El tamaño efectivo de los joints se mantiene controlado (típicamente 5–11 variables según calidad de la ventana) para garantizar soporte estadístico en ventanas pequeñas de N=13.

Esta implementación representa el estado más cercano alcanzado al formalismo del Tau Sistémico (coherencia ordinal multivariada) dentro de las restricciones de datos reales y ventanas cortas.
