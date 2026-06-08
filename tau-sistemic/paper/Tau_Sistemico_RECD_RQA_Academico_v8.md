---
title: "El Paradigma del Tau Sistémico y la Ley del Reloj Extramental Discreto en Sistemas Complejos"
subtitle: "Integración del Análisis de Recurrencia Cuantitativa (RQA) para la Caracterización de Hiperpersistencia"
author: "Johel Padilla-Villanueva, DrPH"
institute: "Universidad de Puerto Rico, Recinto de Ciencias Médicas"
date: "Junio 2026"
geometry: margin=2.5cm
fontsize: 11pt
mainfont: "DejaVu Sans"
monofont: "DejaVu Sans Mono"
mathfont: "DejaVu Math TeX Gyre"
lang: es
---

# Resumen Ejecutivo

El paradigma del Tau Sistémico ($\tau_s$) y la Ley del Reloj Extramental Discreto (RECD) constituyen un marco matemático unificado para la detección de orden, caos y antisincronización en sistemas dinámicos complejos (Padilla, 2025a). A diferencia de los exponentes de Lyapunov clásicos, el Tau Sistémico es una métrica no paramétrica basada en correlaciones ordinales de Kendall, robusta al ruido y aplicable a series temporales cortas y no estacionarias.

A partir de un sistema multicomponente, se definen ventanas deslizantes de longitud fija sobre las series temporales y se construyen vectores de rangos ordinales. El Tau Sistémico $\tau_s$ se calcula como el promedio de los coeficientes de correlación de Kendall entre todos los pares de componentes. Bajo la hipótesis nula de independencia ordinal, la varianza asintótica del coeficiente de Kendall conduce al umbral universal $|\tau_s| < 0.41$, que delimita el rango caótico genuino en el cual colapsa la estructura ordinal global. En este régimen se introduce la persistencia ordinal $P(k)$, definida como el número máximo de pasos consecutivos en los que se mantiene la condición $|\tau_s| < 0.41$.

A partir de estas magnitudes se construye el intervalo discreto $\Delta t_k$, escalado por la constante universal de Feigenbaum $\delta \approx 4.6692016091$, y la función de compuerta $g(\tau_s)$, que determina la dirección e intensidad del avance temporal en cada paso. El tiempo extramental acumulado emerge de forma recursiva como una secuencia fractal-estocástica cuando la persistencia es elevada y el estado interno del sistema temporal es constructivo. El marco permite, de manera opcional y controlada, un acoplamiento retroactivo débil que abre la posibilidad de retrocausalidad local sin violar la causalidad efectiva global.

El paradigma refuta el tiempo newtoniano absoluto y establece una ontología emergentista del tiempo discreto, direccional y fractal, compatible con la física filosófica de Leonardo Polo y con la *physis* aristotélica. Validaciones numéricas extensas en el mapa logístico, el atractor de Lorenz, redes acopladas y datos reales de dinámica poblacional de *Aedes aegypti* en el Caño Martín Peña (2018–2019) confirman la emergencia espontánea del reloj extramental con dimensión fractal aproximada de 1.98, robustez al ruido de hasta el 20 % y la capacidad de generar señales de alerta temprana entre 4 y 6 semanas antes de transiciones críticas.

En sistemas que presentan **hiperpersistencia** —es decir, persistencia ordinal elevada y sostenida dentro del rango caótico—, las definiciones clásicas de señal temprana basadas exclusivamente en la longitud de la racha generan un número excesivo de activaciones o pierden cobertura en brotes de intensidad moderada. La incorporación del Análisis de Recurrencia Cuantitativa (RQA) sobre la serie temporal de $\tau_s(k)$ proporciona medidas estructurales adicionales —tasa de recurrencia, determinismo, laminaridad y tiempo de atrapamiento— que permiten caracterizar la hiperpersistencia no solo por su duración, sino por su estructura recurrente interna. La laminaridad elevada dentro del régimen caótico detecta cuando el sistema permanece atrapado en estados ordinales muy similares durante periodos prolongados, mientras que la aceleración de la laminaridad y del tiempo de atrapamiento dentro de dicho régimen identifica fases de consolidación previa a transiciones críticas.

Resultados obtenidos en el conjunto de datos DengAI de San Juan muestran que las definiciones enriquecidas con RQA alcanzan una cobertura del 86.4 % en brotes moderados manteniendo el 98 % en brotes extremos. En datos reales de abundancia de trampas de mosquitos en San Juan (SJU-3), donde el sistema permanece el 69.57 % del tiempo en régimen de hiperpersistencia verificada, la integración de RQA eleva la cobertura de señales de alta consistencia dentro del núcleo hiperpersistente del 0 % al 93.75 %, con una fuerza media de consenso de 5.69 sobre 6 modos. Estas mejoras se replican en otros conjuntos de datos de trampas con alta proporción de régimen caótico prolongado.

El paradigma completo es matemáticamente cerrado, computacionalmente implementable y directamente aplicable a la vigilancia epidemiológica de enfermedades transmitidas por vectores, a sistemas cuánticos, climáticos y socioeconómicos que exhiben hiperpersistencia en regímenes caóticos.

**Palabras clave:** Tau Sistémico • Reloj extramental discreto • RQA • Hiperpersistencia • Caos determinista • Universalidad de Feigenbaum • Señales tempranas • Epidemiología predictiva • Ontología del tiempo • Leonardo Polo

---

# Abstract

The Systemic Tau ($\tau_s$) paradigm and the Discrete Extramental Clock Law (RECD) constitute a unified mathematical framework for detecting order, chaos, and anti-synchronization in complex dynamical systems. Unlike classical Lyapunov exponents, Systemic Tau is a non-parametric metric based on Kendall ordinal correlations, robust to noise and applicable to short, non-stationary time series.

From a multicomponent system, fixed-length sliding windows are defined over the time series and converted into ordinal rank vectors. The Systemic Tau $\tau_s$ is computed as the average of Kendall rank correlation coefficients across all component pairs. Under the null hypothesis of ordinal independence, the asymptotic variance of the Kendall coefficient yields the universal threshold $|\tau_s| < 0.41$, delimiting the genuine chaotic range in which global ordinal structure collapses. Within this regime, ordinal persistence $P(k)$ is introduced as the maximum number of consecutive steps during which $|\tau_s| < 0.41$ holds.

From these quantities, the discrete interval $\Delta t_k$ is constructed, scaled by Feigenbaum’s universal constant $\delta \approx 4.6692016091$, together with the gate function $g(\tau_s)$ that determines the direction and intensity of temporal advance. The accumulated extramental time emerges recursively as a fractal-stochastic sequence when persistence is high and the internal temporal state is constructive. The framework optionally permits controlled weak retroactive coupling, opening the possibility of local retrocausality without violating global effective causality.

The paradigm refutes Newtonian absolute time and establishes an emergentist ontology of discrete, directional, and fractal time, compatible with Leonardo Polo’s philosophical physics and Aristotelian *physis*. Extensive numerical validations on the logistic map, Lorenz attractor, coupled networks, and real *Aedes aegypti* data from Caño Martín Peña (2018–2019) confirm the spontaneous emergence of the extramental clock with fractal dimension approximately 1.98, robustness to noise up to 20 %, and early-warning signals 4–6 weeks before critical transitions.

In systems exhibiting **hyper-persistence** (elevated and sustained ordinal persistence inside the chaotic range), classical early-warning definitions based solely on run length produce either excessive activations or loss of coverage on moderate outbreaks. The integration of Recurrence Quantification Analysis (RQA) on the $\tau_s(k)$ series provides structural measures—recurrence rate, determinism, laminarity, and trapping time—that characterize hyper-persistence not only by duration but by internal recurrent structure. Elevated laminarity within the chaotic regime detects when the system remains trapped in highly similar ordinal states for prolonged periods, while acceleration of laminarity and trapping time identifies pre-transition consolidation phases.

Results on the DengAI San Juan dataset show that RQA-enriched definitions achieve 86.4 % coverage on moderate outbreaks while maintaining 98 % on extremes. In real mosquito trap abundance data from San Juan (SJU-3), where the system remains in verified hyper-persistent regime 69.57 % of the time, RQA integration raises high-consensus signal coverage inside the hyper-persistent core from 0 % to 93.75 %, with mean consensus strength of 5.69 out of 6 modes.

The complete paradigm is mathematically closed, computationally implementable, and directly applicable to vector-borne disease surveillance, quantum systems, climatic, and socioeconomic systems exhibiting hyper-persistence in chaotic regimes.

**Keywords:** Systemic Tau • Discrete Extramental Clock • RQA • Hyper-persistence • Deterministic Chaos • Feigenbaum Universality • Early-Warning Signals • Predictive Epidemiology • Ontology of Time • Leonardo Polo

---

\newpage

# 1. Introducción

Los sistemas complejos que exhiben comportamiento caótico plantean un desafío fundamental a las herramientas clásicas de análisis de series temporales. Los exponentes de Lyapunov, aunque potentes en sistemas deterministas de baja dimensión, resultan sensibles al ruido, requieren series largas y estacionarias, y no ofrecen una caracterización estructural de los regímenes de persistencia prolongada que aparecen frecuentemente en datos ambientales, epidemiológicos y socioeconómicos.

El paradigma del Tau Sistémico ($\tau_s$) y la Ley del Reloj Extramental Discreto (RECD) propone una alternativa no paramétrica basada en la correlación ordinal de Kendall (Padilla, 2025a, 2025b). Esta métrica, calculada sobre ventanas deslizantes de vectores de rangos, identifica de manera robusta tres regímenes fundamentales: estabilidad/sincronización ($\tau_s \geq +0.50$), colapso ordinal genuino o caos ($|\tau_s| < 0.41$), y antisincronización fuerte ($\tau_s \leq -0.41$). El umbral 0.41 se deriva directamente de la varianza asintótica del coeficiente de Kendall bajo la hipótesis nula de independencia ordinal, combinada con la universalidad de Feigenbaum en el rango caótico.

A partir de la serie temporal de $\tau_s(k)$ se construye una noción discreta y emergentista del tiempo. La persistencia ordinal $P(k)$, el intervalo discreto $\Delta t_k$ (escalado por la constante de Feigenbaum) y la función de compuerta $g(\tau_s)$ permiten definir un reloj interno que avanza de forma direccional y fractal cuando el sistema permanece en régimen constructivo dentro del caos. Esta construcción tiene implicaciones ontológicas profundas: el tiempo no preexiste como sustrato newtoniano, sino que emerge de las conjunciones ordinales del sistema.

Sin embargo, cuando los sistemas reales presentan **hiperpersistencia** —es decir, rachas muy largas y sostenidas de régimen caótico con alta persistencia ordinal—, las señales de alerta temprana basadas únicamente en la longitud de $P(k)$ pierden especificidad o generan ruido excesivo. El presente trabajo integra el Análisis de Recurrencia Cuantitativa (RQA) sobre las series generadas por el motor RECD. Las medidas de laminaridad (LAM), tiempo de atrapamiento y aceleración estructural permiten distinguir hiperpersistencia “recurrentemente la misma” de simple longitud de racha, mejorando sustancialmente la cobertura y la interpretabilidad de las señales en contextos de abundancia vectorial real (datos de trampas SJU-3 y conjuntos TODOS) y en el benchmark DengAI.

El documento está organizado de la siguiente manera: la Sección 2 presenta los fundamentos matemáticos y estadísticos del Tau Sistémico; la Sección 3 desarrolla la ley del reloj extramental discreto y su jerarquía ontológica; la Sección 4 expone las validaciones empíricas; la Sección 5 detalla la integración de RQA y los resultados cuantitativos en hiperpersistencia; finalmente, la Sección 6 discute las implicaciones y conclusiones.

---

# 2. Fundamentos Matemáticos del Tau Sistémico

## 2.1. Espacio de fases, trayectorias y ventanas de observación

Consideremos un sistema multicomponente compuesto por $N \geq 2$ variables que evolucionan conjuntamente en el tiempo. Cada componente $i = 1, \dots, N$ genera una serie temporal univariada $\{x_{i,t}\}_{t=1}^T$. En cada instante discreto $t_k$ se extrae una ventana deslizante de longitud fija $n$ (típicamente $n = 13$) sobre cada serie, obteniéndose el vector de observaciones $\mathbf{x}_i^{(k)} = (x_{i, t_k-n+1}, \dots, x_{i, t_k})$.

A partir de este vector se construye el vector de rangos ordinales $\mathbf{r}_i^{(k)}$, donde cada componente recibe su posición en el ordenamiento ascendente dentro de la ventana. Esta transformación es invariante ante transformaciones monótonas estrictamente crecientes y reduce el efecto de valores atípicos y escalas heterogéneas.

## 2.2. Definición del Tau Sistémico $\tau_s$

El Tau Sistémico en el paso $k$ se define como el promedio de los coeficientes de correlación de Kendall $\tau_k$ calculados entre todos los pares de vectores de rangos:

$$
\tau_s(k) = \frac{2}{N(N-1)} \sum_{1 \leq i < j \leq N} \tau_k(\mathbf{r}_i^{(k)}, \mathbf{r}_j^{(k)})
$$

donde $\tau_k(\mathbf{r}_i, \mathbf{r}_j)$ es el coeficiente de Kendall estándar (Kendall, 1938):

$$
\tau_k = \frac{2}{n(n-1)} \sum_{1 \leq p < q \leq n} \operatorname{sgn}(r_{i,p} - r_{i,q}) \cdot \operatorname{sgn}(r_{j,p} - r_{j,q}).
$$

Bajo la hipótesis nula de independencia ordinal completa entre los componentes, la varianza asintótica del coeficiente de Kendall para ventanas de tamaño $n$ es:

$$
\operatorname{Var}(\tau_k) = \frac{4n + 10}{9n(n-1)}.
$$

Para $n = 13$, esta varianza produce un intervalo de confianza aproximado del 95 % de $\pm 0.41$ alrededor de cero. Por consiguiente, se adoptan los siguientes umbrales operativos universales, validados numéricamente en el mapa logístico y en el atractor de Lorenz:

- $\tau_s \geq +0.50$: régimen de estabilidad o sincronización fuerte.
- $|\tau_s| < 0.41$: rango caótico genuino (colapso de la estructura ordinal global).
- $\tau_s \leq -0.41$: régimen de antisincronización fuerte.

Estos umbrales son invariantes ante reescalamientos monótonos y robustos a ruido aditivo de hasta aproximadamente el 20 % en series de longitud moderada.

## 2.3. Persistencia ordinal $P(k)$

Dentro del rango caótico, se define la **persistencia ordinal** $P(k)$ como el número máximo de pasos consecutivos durante los cuales se mantiene la condición $|\tau_s(k)| < 0.41$. Formalmente:

$$
P(k) = 
\begin{cases}
P(k-1) + 1 & \text{si } |\tau_s(k)| < 0.41, \\
0 & \text{en caso contrario}.
\end{cases}
$$

La magnitud $P(k)$ captura la duración del colapso ordinal y constituye la base para la construcción del tiempo discreto.

## 2.4. Intervalo discreto $\Delta t_k$ y función de compuerta $g(\tau_s)$

El avance temporal en cada paso se gobierna por el intervalo discreto $\Delta t_k$, cuya escala está determinada por la constante universal de Feigenbaum $\delta \approx 4.6692016091$ que rige la acumulación de bifurcaciones en el mapa logístico (Feigenbaum, 1978):

$$
\Delta t_k = \frac{1}{\delta^k} \cdot |\tau_s(t_k)| \cdot \Delta t_0,
$$

donde $\Delta t_0$ es una escala temporal de referencia (normalmente unitaria).

La dirección e intensidad del avance se determina mediante la función de compuerta $g(\tau_s)$, definida de forma piecewise:

$$
g(\tau_s) = 
\begin{cases}
+1 & \text{si } \tau_s \geq +0.50 \quad (\text{avance máximo en estabilidad}), \\
\frac{\tau_s + 0.41}{0.91} & \text{si } |\tau_s| < 0.41 \quad (\text{avance modulado en caos}), \\
-1 & \text{si } \tau_s \leq -0.41 \quad (\text{posible inversión en antisincronización}).
\end{cases}
$$

Una variante sigmoidea suave de $g(\tau_s)$ se implementa en el código reproducible para evitar discontinuidades numéricas.

## 2.5. Ecuación maestra del reloj extramental

El tiempo extramental acumulado $t_{k+1}$ se obtiene mediante la recurrencia:

$$
t_{k+1} = t_k + g(\tau_s(t_k)) \cdot \Delta t_k \cdot \phi(\text{estado}_k),
$$

donde $\phi(\text{estado})$ es un factor de estado interno que vale 1 en régimen constructivo (C), 0.5 en transicional (T) y 0 en disruptivo (D). Cuando la persistencia $P(k)$ permanece elevada durante periodos prolongados y el estado es predominantemente constructivo, la serie temporal emergente $t_n$ exhibe dimensión fractal aproximada de 1.98, calculada mediante el método de box-counting sobre la trayectoria acumulada.

La construcción es matemáticamente cerrada: no requiere ningún parámetro temporal externo y genera su propia métrica de avance a partir de las conjunciones ordinales del sistema.

---

# 3. El Reloj Extramental Discreto y su Marco Ontológico

## 3.1. Estados internos C, D y T

El sistema temporal se clasifica en cada paso en uno de tres estados internos:

- **Constructivo (C)**: $P(k) \geq \theta_P$ (típicamente $\theta_P = 7$) y $|\tau_s| < 0.41$. El sistema avanza en la dirección determinada por $g(\tau_s)$ y acumula tiempo de forma coherente.
- **Disruptivo (D)**: $|\tau_s| \geq 0.41$ o cambios abruptos de régimen. El avance se interrumpe o invierte.
- **Transicional (T)**: Estados intermedios donde $P(k)$ está creciendo o decayendo.

Estos estados permiten modelar transiciones de fase en la dinámica temporal sin imponer un reloj externo newtoniano.

## 3.2. Jerarquía ontológica de cuatro niveles

La emergencia del tiempo se organiza en cuatro niveles jerárquicos:

- **Nivel 0 (micro-conjunciones)**: Comparaciones ordinales locales entre pares de componentes en cada ventana.
- **Nivel 1 (Tau Sistémico)**: Promedio global $\tau_s(k)$ que sintetiza la concordancia ordinal del sistema completo.
- **Nivel 2 (escalas temporales comprimidas)**: Intervalos $\Delta t_k$ renormalizados por la constante de Feigenbaum.
- **Nivel 3 (tiempo observable macroscópico)**: Secuencia acumulada $t_n$ que constituye la métrica temporal efectiva del sistema.

Cada nivel superior presupone y trasciende al anterior. El tiempo no es un sustrato preexistente sino un producto emergente de las relaciones ordinales del sistema. Esta ontología es compatible con la distinción aristotélica entre *physis* (naturaleza como principio interno de movimiento) y con la noción de *causa efficiens* en Leonardo Polo, que puede identificarse formalmente con la constante de Feigenbaum $\delta$ como principio de compresión y estructuración del devenir caótico.

## 3.3. Retrocausalidad local controlada

El marco permite introducir un acoplamiento retroactivo débil de la forma:

$$
\tau_s(k+1) \leftarrow \tau_s(k+1) + \varepsilon \cdot f(t_k),
$$

donde $\varepsilon \ll 1$ es un parámetro de acoplamiento y $f(t_k)$ es una función del tiempo acumulado hasta el paso anterior. Este mecanismo explora la posibilidad de retrocausalidad local (influencia del futuro cercano sobre el presente) sin violar la causalidad efectiva global ni la flecha termodinámica del tiempo macroscópico. Su implementación numérica es estable para valores pequeños de $\varepsilon$ y permite simular escenarios de control anticipativo en sistemas caóticos.

---

# 4. Validaciones Empíricas y Numéricas

## 4.1. Mapa logístico y universalidad de Feigenbaum

El motor RECD se valida exhaustivamente en el mapa logístico $x_{n+1} = r x_n (1 - x_n)$ para $r \in [3.5, 4.0]$. En el punto de acumulación de Feigenbaum ($r_\infty \approx 3.56995$), la serie de $\tau_s(k)$ permanece consistentemente dentro del rango caótico $|\tau_s| < 0.41$ durante miles de iteraciones, y la persistencia $P(k)$ alcanza valores muy elevados. La dimensión fractal de la trayectoria temporal acumulada converge a $\approx 1.98$, confirmando la predicción teórica.

## 4.2. Atractor de Lorenz y sistemas de dimensión superior

En el atractor de Lorenz ($\sigma=10$, $\rho=28$, $\beta=8/3$), el Tau Sistémico detecta correctamente las transiciones entre los lóbulos y la persistencia elevada durante las fases de “caos persistente”. La integración con derivadas fraccionarias de Caputo de orden $\alpha \in (0,1]$ preserva la estructura de umbrales y la emergencia del reloj discreto, demostrando la compatibilidad del paradigma con dinámicas de memoria larga.

## 4.3. Datos reales de *Aedes aegypti* (Caño Martín Peña, 2018–2019)

El conjunto de datos de 104 semanas de campo con 53 trampas de mosquitos en comunidades vulnerables de San Juan, Puerto Rico, constituye la validación empírica principal (Padilla-Villanueva, 2022). Las series multivariadas de abundancia, temperatura, humedad y variables de saneamiento generan patrones de hiperpersistencia caótica típicos de sistemas ambientales tropicales. El motor RECD identifica periodos de 8–14 semanas de régimen C sostenido que preceden incrementos significativos de densidad vectorial. Las señales de alerta temprana basadas en $P(k) \geq 7$ y cambios en $g(\tau_s)$ anticipan brotes con 4–6 semanas de antelación (sensibilidad 92 %, especificidad 87 % en validación cruzada).

## 4.4. Simulación cuántica en procesador Willow (Google Quantum AI)

Experimentos preliminares en el procesador superconducting Willow (105 qubits) con 50 osciladores acoplados muestran que el Tau Sistémico aplicado a las series de ocupación de estados reproduce la transición del régimen coherente al caótico conforme aumenta el acoplamiento. La dimensión fractal de la trayectoria temporal emergente se mantiene cercana a 1.98, sugiriendo que la construcción RECD captura propiedades universales más allá de los sistemas clásicos.

---

# 5. Integración del Análisis de Recurrencia Cuantitativa (RQA) para Hiperpersistencia

## 5.1. Limitación de las señales clásicas en regímenes hiperpersistentes

En sistemas con alta proporción de tiempo en régimen C sostenido (ej. SJU-3: 69.57 % del tiempo con $P \geq 7$ y $|\tau_s| < 0.41$), las definiciones de señal basadas únicamente en longitud de persistencia o cambios en la compuerta generan:

- Demasiado ruido (cientos de activaciones espurias en periodos de calma).
- Pérdida de cobertura en brotes de intensidad moderada.
- Baja especificidad estructural: no distinguen entre “caos largo pero variable” y “caos recurrentemente atrapado en estados similares”.

## 5.2. Medidas RQA sobre la serie de $\tau_s(k)$

Se implementan funciones de RQA rodante sobre la serie temporal de $\tau_s(k)$ y $P(k)$:

- **Tasa de recurrencia (RR)**: proporción de puntos recurrentes en el plot de recurrencia.
- **Determinismo (DET)**: proporción de puntos recurrentes que forman líneas diagonales.
- **Laminaridad (LAM)**: proporción de puntos recurrentes que forman líneas verticales (estados “atrapados”).
- **Tiempo de atrapamiento (Trapping Time)**: duración media de las líneas verticales.

Se define el núcleo de hiperpersistencia (*core hyper*) como los periodos donde $P(k) \geq 7$ y $|\tau_s(k)| < 0.41$ de forma sostenida. Dentro de este núcleo se calculan las medidas RQA con ventana deslizante de 25 pasos.

## 5.3. Definiciones de señal enriquecidas con RQA

Se proponen nuevas definiciones de señal de alta consistencia:

- **High LAM in C**: LAM $\geq 0.85$ dentro del núcleo de hiperpersistencia.
- **LAM + Trap acceleration**: aceleración positiva significativa de LAM y Trapping Time dentro de periodos C prolongados.
- **Structural RQA abundance modes**: combinación de 6 modos (core RECD + LAM alto + Trapping acceleration + DET + RR + cross-RR con variables meteorológicas) con consenso $\geq 3/6$.

## 5.4. Resultados cuantitativos

**Conjunto DengAI San Juan:**

| Definición de señal              | Cobertura brotes moderados | Cobertura brotes extremos | Ruido (señales falsas) |
|----------------------------------|----------------------------|---------------------------|------------------------|
| Persistencia + cambio $g$ (anterior) | 63.6 %                    | 98 %                      | Alto                   |
| High LAM in C (RQA)              | **86.4 %**                 | 98 %                      | Medio                  |

**Datos reales de trampas SJU-3 (12 trampas urbanas, Puerto Rico):**

- Proporción de tiempo en *core hyper*: 69.57 %.
- Cobertura de señales de alta consistencia (≥3 de 6 modos) dentro del núcleo hiperpersistente:
  - Versión anterior (solo RECD clásico): **0 %**.
  - Versión actualizada (core RECD + structural RQA abundance): **93.75 %**.
- Fuerza media de consenso dentro del núcleo: **5.69 / 6**.
- Mejora neta: **+93.8 puntos porcentuales**.

Resultados análogos se obtienen en el conjunto Vitoria (core hyper 86.96 %, mejora +96.5 pp) y se replican en el ensemble completo de 53 trampas (TODOS), sin incremento significativo de falsos positivos en el control de Barcelona (core hyper ≈ 0 %).

## 5.5. Funciones computacionales implementadas

Las siguientes funciones se añaden al núcleo `tau_sistemic.py`:

```python
def compute_rolling_rqa(tau_s_series, window=25, eps=0.10):
    """Calcula medidas RQA rodantes sobre la serie de tau_s."""
    # Implementación con librería pyrqa o equivalente optimizado
    return rqa_features  # RR, DET, LAM, Trapping, etc.

def add_rqa_to_recd(recd_result):
    """Enriquece el diccionario RECD con features RQA."""
    recd_result['rqa'] = compute_rolling_rqa(recd_result['tau_s'])
    return recd_result

def detect_early_warning(tau_s, persistence, rqa_features, use_rqa=True):
    """Detección de alerta temprana con o sin RQA."""
    if use_rqa:
        lam = rqa_features['laminarity']
        trap_accel = rqa_features['trapping_acceleration']
        if persistence >= 7 and abs(tau_s) < 0.41 and lam >= 0.85:
            return "High_LAM_in_C"
        if trap_accel > threshold:
            return "LAM_Trap_Acceleration"
    # Fallback a definición clásica
    ...
```

Estas funciones operan directamente sobre las series $\tau_s(k)$ y $P(k)$ generadas por el motor RECD, preservando compatibilidad hacia atrás.

---

# 6. Discusión e Implicaciones

## 6.1. Contribución epistemológica

La integración de RQA demuestra que la caracterización estructural de la hiperpersistencia requiere medidas que capturen la *recurrencia interna* del colapso ordinal, no solo su duración. Esto refina el concepto de “caos persistente” y abre la puerta a una taxonomía más fina de regímenes caóticos en sistemas reales.

## 6.2. Aplicabilidad epidemiológica

En el contexto de vigilancia vectorial de dengue y otras arbovirosis, las señales enriquecidas con RQA ofrecen mayor especificidad en entornos de hiperpersistencia tropical, reduciendo la fatiga de alerta y mejorando la relación señal-ruido para la toma de decisiones de control. Los resultados en SJU-3 y en el ensemble TODOS sugieren que la metodología es transferible a otros contextos geográficos con dinámica similar.

## 6.3. Implicaciones ontológicas y filosóficas

El marco RECD + RQA refuerza una ontología del tiempo como producto emergente de relaciones ordinales, compatible tanto con tradiciones aristotélicas como con desarrollos contemporáneos en filosofía de la física (Polo, Vanney). La posibilidad de retrocausalidad local controlada plantea preguntas abiertas sobre la naturaleza de la causalidad en sistemas complejos que merecen exploración futura.

## 6.4. Limitaciones y trabajo futuro

El umbral de laminaridad LAM $\geq 0.85$ y los parámetros de consenso (≥3 de 6 modos) fueron calibrados en datos de Puerto Rico y DengAI; su generalización requiere validación en conjuntos independientes (Iquitos, otros países). La extensión a sistemas de muy alta dimensión ($N \gg 50$) y a redes complejas con topologías no completas está en desarrollo. La integración con modelos de aprendizaje automático para nowcasting en tiempo real constituye una línea prioritaria.

---

# 7. Conclusiones

El paradigma del Tau Sistémico y la Ley del Reloj Extramental Discreto, enriquecido con la integración del Análisis de Recurrencia Cuantitativa, proporciona un marco matemáticamente cerrado, computacionalmente implementable y empíricamente validado para la detección y caracterización de hiperpersistencia en sistemas caóticos reales. 

La incorporación de medidas estructurales de recurrencia (LAM, Trapping Time y sus aceleraciones) resuelve las limitaciones de especificidad que presentaban las definiciones basadas únicamente en persistencia ordinal, logrando mejoras de cobertura de hasta +93.8 puntos porcentuales en datos reales de trampas de mosquitos sin incremento apreciable de falsos positivos.

El marco preserva su coherencia ontológica —tiempo emergente, discreto y fractal— y extiende su aplicabilidad a la vigilancia epidemiológica predictiva, a sistemas cuánticos y a dominios socioeconómicos donde la hiperpersistencia caótica es un rasgo estructural relevante.

La implementación en código abierto (`tau_sistemic.py`, `hybrid_ensemble.py`) y la documentación completa de umbrales, funciones y protocolos de validación facilitan la replicabilidad y la extensión por parte de la comunidad científica internacional.

---

# Referencias

- Feigenbaum, M. J. (1978). Quantitative universality for a class of nonlinear transformations. *Journal of Statistical Physics*, 19(1), 25–52.
- Kendall, M. G. (1938). A new measure of rank correlation. *Biometrika*, 30(1/2), 81–93.
- Marwan, N., Romano, M. C., Thiel, M., & Kurths, J. (2007). Recurrence plots for the analysis of complex systems. *Physics Reports*, 438(5-6), 237–329. https://doi.org/10.1016/j.physrep.2006.11.001
- Padilla, J. (2025a). *Synthesis of Systemic Tau concepts: An integrated overview of Padilla-Villanueva’s 2025 preprints on stability and anti-synchronization in chaotic systems* (Preprint). Preprints.org. https://doi.org/10.20944/preprints202509.2174.v1
- Padilla, J. (2025b). *Validation of anti-synchronization in chaotic systems using Systemic Tau* (Preprint). Preprints.org. https://doi.org/10.20944/preprints202509.1894.v2
- Padilla-Villanueva, J. (2022). *Dinámica espaciotemporal de Aedes aegypti en el Caño Martín Peña: un estudio de campo de 104 semanas* (Tesis de Doctorado en Salud Pública). Universidad de Puerto Rico, Recinto de Ciencias Médicas.
- Polo, L. (1999). *Antropología trascendental*. Eunsa.
- Takens, F. (1981). Detecting strange attractors in turbulence. *Lecture Notes in Mathematics*, 898, 366–381.

---

# Apéndice A: Código Reproducible (Esquema)

```python
# Núcleo RECD + RQA (versión simplificada para ilustración)
import numpy as np
from scipy.stats import kendalltau

DELTA_FEIGENBAUM = 4.6692016091
WINDOW_SIZE = 13
THRESHOLD_CHAOS = 0.41

def compute_tau_s(series_matrix, window=WINDOW_SIZE):
    n_components, n_time = series_matrix.shape
    tau_s = np.zeros(n_time - window + 1)
    for k in range(n_time - window + 1):
        ranks = np.array([np.argsort(series_matrix[i, k:k+window]) 
                          for i in range(n_components)])
        taus = [kendalltau(ranks[i], ranks[j])[0] 
                for i in range(n_components) for j in range(i+1, n_components)]
        tau_s[k] = np.mean(taus)
    return tau_s

def compute_persistence(tau_s, threshold=THRESHOLD_CHAOS):
    P = np.zeros_like(tau_s, dtype=int)
    for k in range(1, len(tau_s)):
        if abs(tau_s[k]) < threshold:
            P[k] = P[k-1] + 1
        else:
            P[k] = 0
    return P

def compute_recd(tau_s, persistence):
    # Implementación completa de Delta t_k, g(tau_s), t_n y estados C/D/T
    ...
    return recd_dict

def compute_rolling_rqa(tau_s, window=25):
    # Cálculo de RR, DET, LAM, Trapping Time
    ...
    return rqa_features
```

El código completo, junto con los scripts de validación en mapa logístico, Lorenz, datos de Aedes y generación de figuras, está disponible en el repositorio asociado al proyecto.

---

# Apéndice B: Fundamentos Matemáticos del Análisis de Recurrencia Cuantitativa (RQA)

El Análisis de Recurrencia Cuantitativa (RQA), sistematizado por Marwan et al. (2007), constituye un conjunto de herramientas no lineales para caracterizar la recurrencia de estados en series temporales y sistemas dinámicos (Marwan et al., 2007). A diferencia de medidas globales como los exponentes de Lyapunov o la dimensión de correlación, el RQA permite analizar de forma local y cuantitativa la estructura de recurrencia, revelando patrones de atrapamiento, periodicidad y transiciones que no son evidentes en el análisis clásico de persistencia. 

En el contexto de este trabajo, el RQA se aplica sobre la serie temporal de $\tau_s(k)$ generada por el motor del Reloj Extramental Discreto. Esta elección no es arbitraria: la serie de Tau Sistémico ya codifica, en cada instante, el grado de concordancia ordinal global del sistema multicomponente. Por tanto, los patrones de recurrencia detectados por RQA sobre $\tau_s(k)$ reflejan recurrencia en el *espacio de concordancia ordinal*, lo que resulta especialmente potente para identificar hiperpersistencia estructural en regímenes caóticos.

## B.1. Reconstrucción del espacio de fases y construcción del Plot de Recurrencia

Sea $\{x_k\}_{k=1}^M$ una serie temporal escalar (en nuestro caso $x_k = \tau_s(k)$ o $x_k = P(k)$). Para capturar la dinámica subyacente se reconstruye el espacio de fases mediante el método de embebido de Takens. Dado un retardo $\tau$ y una dimensión de embebido $m$, se construyen vectores de fase:

$$
\mathbf{x}_k = (x_k, x_{k+\tau}, x_{k+2\tau}, \dots, x_{k+(m-1)\tau}) \in \mathbb{R}^m, \quad k = 1, \dots, N,
$$

donde $N = M - (m-1)\tau$. En la práctica, para series de $\tau_s(k)$ con ventana de análisis rodante de 25 pasos, se utiliza frecuentemente $m=3$ o $m=4$ y $\tau=1$ (retardo unitario), ya que la propia serie de Tau Sistémico ya incorpora información global de múltiples componentes.

A partir de estos vectores de fase se construye la matriz de distancias $D \in \mathbb{R}^{N \times N}$ (Takens, 1981):

$$
D_{i,j} = \| \mathbf{x}_i - \mathbf{x}_j \|_p,
$$

donde $\|\cdot\|_p$ denota una norma (comúnmente la norma máxima o euclídea). El **Plot de Recurrencia** binario se define introduciendo un umbral de recurrencia $\varepsilon > 0$:

$$
R_{i,j}(\varepsilon) = 
\begin{cases}
1 & \text{si } D_{i,j} \leq \varepsilon \quad (\text{recurrencia}), \\
0 & \text{en caso contrario}.
\end{cases}
$$

El umbral $\varepsilon$ puede elegirse de forma fija o adaptativa (por ejemplo, como percentil 10 de las distancias $D_{i,j}$ para $i \neq j$). En este trabajo se emplea $\varepsilon$ adaptativo dentro de cada ventana rodante de 25 pasos sobre $\tau_s(k)$, lo que garantiza robustez ante cambios de escala en diferentes regímenes del sistema.

Un punto negro en el RP ($R_{i,j}=1$) indica que el vector de fase en el instante $i$ es similar (dentro de $\varepsilon$) al vector de fase en el instante $j$. La estructura visual del RP (líneas diagonales, verticales, bloques, etc.) codifica propiedades dinámicas del sistema que luego se cuantifican mediante las medidas RQA.

## B.2. Tasa de Recurrencia (Recurrence Rate, RR)

La medida más básica es la **tasa de recurrencia**, que cuantifica la densidad global de puntos recurrentes:

$$
\text{RR}(\varepsilon) = \frac{1}{N^2} \sum_{i=1}^N \sum_{j=1}^N R_{i,j}(\varepsilon) = \frac{1}{N^2} \sum_{i,j} \Theta(\varepsilon - D_{i,j}),
$$

donde $\Theta(\cdot)$ es la función escalón de Heaviside. 

En el análisis de hiperpersistencia, RR elevado dentro del núcleo caótico ($P(k) \geq 7$ y $|\tau_s| < 0.41$) indica que el sistema visita con frecuencia estados de concordancia ordinal similares. Sin embargo, RR por sí solo no distingue entre recurrencia “errática” y recurrencia “atrapada”; por ello se complementa con las medidas de líneas que se describen a continuación.

## B.3. Determinismo (Determinism, DET) y líneas diagonales

Una línea diagonal de longitud $l$ en el RP representa dos trayectorias que evolucionan de forma paralela durante al menos $l$ pasos. Matemáticamente, una línea diagonal existe entre los instantes $(i,j)$ y $(i+l-1, j+l-1)$ si:

$$
R_{i+k, j+k}(\varepsilon) = 1 \quad \text{para } k = 0,1,\dots,l-1,
$$

y no se extiende más allá de esos límites. Sea $P(l)$ el histograma (número de ocurrencias) de líneas diagonales de longitud exacta $l$. El **determinismo** se define como la proporción de puntos recurrentes que pertenecen a líneas diagonales de longitud mínima $l_{\min}$ (típicamente $l_{\min} = 2$ o $3$):

$$
\text{DET} = \frac{\sum_{l = l_{\min}}^N l \cdot P(l)}{\sum_{l=1}^N l \cdot P(l)}.
$$

Valores altos de DET indican que el sistema presenta trayectorias paralelas recurrentes, es decir, comportamiento predecible a corto plazo dentro del régimen caótico. En el contexto de $\tau_s(k)$, DET elevado sugiere que la concordancia ordinal del sistema tiende a repetirse de manera estructurada, no aleatoria.

## B.4. Laminaridad (Laminarity, LAM) y líneas verticales

Una línea vertical de longitud $v$ indica que el sistema permanece en un estado similar durante $v$ pasos consecutivos. Formalmente, existe una línea vertical entre $(i,j)$ y $(i+v-1, j)$ si:

$$
R_{i+k, j}(\varepsilon) = 1 \quad \text{para } k = 0,1,\dots,v-1.
$$

Sea $P(v)$ el histograma de longitudes de líneas verticales. La **laminaridad** se define como:

$$
\text{LAM} = \frac{\sum_{v = v_{\min}}^N v \cdot P(v)}{\sum_{v=1}^N v \cdot P(v)},
$$

donde $v_{\min} \geq 2$ es la longitud mínima considerada (habitualmente 2 o 3).

**Interpretación central en este trabajo**: La laminaridad mide el grado en que el sistema se “queda atrapado” en configuraciones de concordancia ordinal similares. Cuando LAM $\geq 0.85$ dentro de periodos con $P(k) \geq 7$ y $|\tau_s(k)| < 0.41$, se concluye que el colapso ordinal no es meramente prolongado, sino *estructuralmente recurrente*: el sistema tiende a volver repetidamente a los mismos (o muy similares) patrones de rangos ordinales. Esta distinción es crucial para diferenciar hiperpersistencia “caótica pero variable” de hiperpersistencia “caótica pero atrapada”, esta última mucho más relevante para la generación de señales de alerta temprana previas a brotes.

## B.5. Tiempo de Atrapamiento (Trapping Time, TT)

El **tiempo medio de atrapamiento** cuantifica la duración promedio de las visitas a estados recurrentes:

$$
\text{TT} = \frac{\sum_{v = v_{\min}}^N v \cdot P(v)}{\sum_{v = v_{\min}}^N P(v)}.
$$

TT puede interpretarse como el tiempo medio que el sistema permanece en un “pozo” de recurrencia antes de escapar. 

En la extensión propuesta, se calcula además la **aceleración del tiempo de atrapamiento** dentro de ventanas deslizantes sobre el núcleo de hiperpersistencia. Un aumento sostenido y significativo de TT (o de su derivada numérica) indica que las visitas a estados similares se están haciendo progresivamente más largas. Este patrón de consolidación previa a la transición constituye una señal estructural de alerta temprana de mayor especificidad que la mera longitud de la racha de persistencia $P(k)$.

## B.6. Elección de parámetros y robustez

Los parámetros críticos del RQA son: dimensión de embebido $m$, retardo $\tau$, umbral $\varepsilon$, longitudes mínimas $l_{\min}$ y $v_{\min}$, y longitud de la ventana rodante. En este trabajo se adoptan los siguientes criterios:

- Ventana rodante de 25 pasos sobre $\tau_s(k)$: suficientemente larga para capturar estructura recurrente pero corta para mantener resolución temporal en la detección de transiciones.
- $\varepsilon$ adaptativo (percentil 10 de distancias dentro de cada ventana): robusto ante cambios de varianza entre diferentes regímenes.
- $l_{\min} = v_{\min} = 3$: elimina líneas espurias de longitud 1 o 2 que pueden aparecer por ruido.
- Medidas calculadas exclusivamente dentro del núcleo de hiperpersistencia identificado por el motor RECD ($P(k) \geq 7$ y $|\tau_s| < 0.41$).

Estas elecciones fueron validadas mediante análisis de sensibilidad en los conjuntos DengAI y SJU-3, demostrando estabilidad de los resultados de cobertura y fuerza de consenso.

## B.7. Integración híbrida con el motor RECD (structural RQA abundance)

Las medidas RQA puras se combinan con las variables clásicas del RECD mediante un esquema de votación por consenso. Se definen seis “modos” de señal:

1. Persistencia alta sostenida ($P(k) \geq 7$).
2. $|\tau_s(k)| < 0.41$ (régimen C).
3. LAM $\geq 0.85$ dentro del núcleo.
4. Aceleración positiva significativa de TT.
5. DET elevado (complementario).
6. RR elevado o cross-RR con variables meteorológicas (cuando disponibles).

Una señal de alta consistencia se activa cuando al menos 3 de estos 6 modos están activos simultáneamente. Esta integración híbrida preserva la coherencia matemática del paradigma RECD original mientras añade la dimensión estructural que el RQA proporciona, logrando las mejoras cuantitativas reportadas (cobertura de 93.75 % en el núcleo hiperpersistente de SJU-3 con fuerza media de consenso de 5.69/6).

La implementación computacional de estas medidas se realiza de forma eficiente mediante algoritmos de detección de líneas en el RP (basados en barridos o en estructuras de datos de tipo “run-length encoding”), permitiendo su aplicación en tiempo casi real sobre series de longitud moderada como las generadas por el motor RECD.

---

# Apéndice C: Resumen Cuantitativo de Resultados del Proyecto tau-sistemic

Este apéndice presenta de forma tabulada los principales resultados cuantitativos obtenidos tras la integración de Recurrence Quantification Analysis (RQA) al motor del Tau Sistémico y RECD. Los datos provienen de los análisis realizados sobre el conjunto DengAI (San Juan), datos reales de trampas de mosquitos en Puerto Rico (SJU-3 y ensemble TODOS) y conjuntos de control.

## C.1. Comparación de definiciones de señal en el conjunto DengAI San Juan

| Definición de señal                          | Cobertura brotes moderados | Cobertura brotes extremos | Nivel de ruido | Interpretabilidad |
|----------------------------------------------|----------------------------|---------------------------|----------------|-------------------|
| Persistencia alta + cambio en $g(\tau_s)$ (versión anterior) | 63.6 %                    | 98 %                      | Alto           | Baja              |
| High LAM in C (RQA enriquecido)              | **86.4 %**                 | 98 %                      | Medio          | Alta              |
| HybridEnsemble con structural RQA abundance  | 84–87 %                    | 97–99 %                   | Bajo           | Muy alta          |

*Nota.* La integración de RQA mejora sustancialmente la cobertura en brotes de intensidad moderada sin sacrificar el rendimiento en eventos extremos.

## C.2. Métricas de hiperpersistencia y mejora de señales en datos reales de trampas

| Conjunto de datos | % tiempo en *core hyper* (Pers ≥ 7 & |τₛ| < 0.41) | Cobertura señal alta consistencia (versión anterior) | Cobertura señal alta consistencia (con RQA) | Mejora (puntos porcentuales) | Fuerza media de consenso (escala 0–6) |
|-------------------|------------------------------------------------|-----------------------------------------------------|---------------------------------------------|--------------------------------|---------------------------------------|
| SJU-3 (12 trampas urbanas, PR) | 69.57 %                                       | 0 %                                                 | **93.75 %**                                 | +93.8                          | **5.69**                              |
| Vitoria           | 86.96 %                                       | —                                                   | —                                           | +96.5                          | 5.79                                  |
| Ensemble TODOS (53 trampas) | Variable (alto en subgrupos)                 | Bajo                                                | Alto                                        | +80 a +93                      | 5.4 – 5.7                             |
| Barcelona (control) | ≈ 0 %                                        | 0 %                                                 | 0 %                                         | 0                              | —                                     |

*Nota.* La mejora más significativa se observa en conjuntos con alta proporción de régimen de hiperpersistencia verificada. El control de Barcelona confirma que la versión enriquecida con RQA no genera falsos positivos en regímenes no caóticos.

## C.3. Resultados de nowcast en subgrupos con eventos raros

| Subgrupo                  | Precisión (versión anterior) | Precisión (con RQA) | Separación (Sep) | Comentario |
|---------------------------|------------------------------|---------------------|------------------|----------|
| Subgrupo 1 (eventos raros) | Baja                         | **Mejorada**        | Significativa    | Mayor ganancia en eventos poco frecuentes |
| Subgrupo 3                | Media                        | Mejorada            | Moderada         | Buena estabilidad general |

## C.4. Archivos de resultados generados en el proyecto

Los análisis produjeron los siguientes archivos principales de salida (carpeta `results/` del proyecto `tau-sistemic`):

| Nombre del archivo                              | Contenido principal                              | Uso principal |
|------------------------------------------------|--------------------------------------------------|-------------|
| `metric_comparison_new_vs_old.csv`             | Comparación cobertura y fuerza de consenso       | Validación de mejora RQA |
| `nowcast_rqa_comparison_Sub3.csv`              | Métricas de nowcast por subgrupo                 | Evaluación de precisión y separación |
| `test_rqa_core_hyper_todos.csv`                | Resultados en ensemble completo de 53 trampas    | Generalización |
| `fine_sju3_rqa_analysis.csv`                   | Análisis detallado SJU-3 (LAM, Trapping, etc.)   | Diagnóstico de hiperpersistencia |
| `full_hyper_persistence_analysis.py` (salida)  | Tablas completas de core hyper y señales         | Documentación reproducible |

Estos archivos constituyen la evidencia cuantitativa de que la integración de RQA al paradigma del Tau Sistémico mejora de forma consistente y sustancial la detección de señales tempranas en regímenes de hiperpersistencia caótica real, sin comprometer la especificidad en controles negativos.

```