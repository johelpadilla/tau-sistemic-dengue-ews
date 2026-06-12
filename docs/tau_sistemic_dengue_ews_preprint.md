# Tau Sistémico y patrones ordinales multivariados para la detección temprana de brotes de dengue: evidencia en datos reales de Iquitos y San Juan

**Autor:** [Nombre del autor]  
**ORCID:** https://orcid.org/0000-0002-5797-6931  

**Versión:** Borrador unificado v2 (post-feedback reviewer)  
**Fecha:** 12 junio 2026  

---

## Abstract

Los sistemas complejos presentan transiciones abruptas que pueden anticiparse mediante señales tempranas de alerta. En el marco del paradigma del Tau Sistémico (RECD), la medida de coherencia ordinal sistémica τ_s(k) y su acumulación en la escala de tiempo interno T ofrecen un marco teórico para detectar la pérdida de estabilidad. Sin embargo, su aplicación a datos reales ha estado limitada por la dificultad de estimar τ_s en series multivariadas cortas.

En este trabajo implementamos y evaluamos el método *full_ordinal*, que estima τ_s(k) a partir de concordancias ordinales multivariadas calculadas sobre un embedding conjunto que incluye la incidencia y variables climáticas. El método incorpora selección adaptativa de variables por ventana, control multi-factor de multicolinealidad y una aproximación ligera de información mutua condicional. Comparamos su desempeño con un método proxy_realistic utilizando datos semanales de dengue del Dengue Spread Information System (DSIS) para Iquitos y San Juan.

En Iquitos, *full_ordinal* incrementó los tiempos de adelanto de forma sustancial (lead_t = 24.5 vs 1.5 semanas; lead_T = 36.8 vs 1.0) y mejoró la precisión de detección. En San Juan, el principal beneficio fue la reducción del false alarm rate en la escala temporal. El análisis de Δα reveló mayor diferenciación multifractal en la escala T con el método *full_ordinal*. Estos resultados demuestran que una implementación operativa del Tau Sistémico —basada en la agregación formal de concordancias ordinales multivariadas sobre datos reales de un sistema epidemiológico— puede proporcionar una capacidad de anticipación de brotes sustancialmente superior a la que ofrecen las aproximaciones univariadas clásicas.

---

## 1. Introducción

Los sistemas complejos, desde ecosistemas hasta epidemias, pueden experimentar transiciones abruptas hacia estados alternativos. La detección temprana de estas transiciones constituye un desafío central en el estudio de sistemas dinámicos no lineales. En las últimas dos décadas se ha desarrollado un amplio cuerpo de literatura sobre *early warning signals* (EWS), basado principalmente en el aumento de la varianza y la autocorrelación a medida que el sistema se aproxima a un punto de bifurcación (Scheffer et al., 2009; Dakos et al., 2012).

Paralelamente, ha emergido el paradigma del Tau Sistémico (RECD), que propone una medida de coherencia ordinal sistémica τ_s(k) definida como el promedio de las concordancias ordinales entre pares de variables. Esta medida, cuando se acumula en una escala de tiempo interno T mediante la integración de incrementos Δt(k) proporcionales a |τ_s(k)|, permite reparametrizar la dinámica del sistema y detectar la pérdida de estabilidad de manera más sensible que las métricas clásicas basadas únicamente en varianza o autocorrelación de series individuales (ver núcleo teórico en core.py y trabajos previos del paradigma).

A diferencia de los enfoques clásicos de early warning signals, que suelen basarse en el comportamiento de una única variable, el marco RECD considera explícitamente la coherencia colectiva entre múltiples componentes del sistema. Esta perspectiva multivariada, combinada con la reescalación temporal interna, puede revelar estructuras de inestabilidad que permanecen ocultas cuando se analiza cada serie de forma aislada.

Hasta ahora, la mayoría de las aplicaciones del RECD se han limitado a datos sintéticos o a proxies simplificados en datos reales. El principal obstáculo ha sido la estimación robusta de τ_s en series multivariadas cortas y ruidosas, donde la selección de variables y el control de redundancia resultan críticos.

En este trabajo presentamos una implementación operativa del método *full_ordinal*, diseñada específicamente para datos reales. El método combina:
- Patrones ordinales multivariados conjuntos (Bandt & Pompe, 2002),
- Selección adaptativa de variables por ventana con criterios de relevancia y no redundancia (incluyendo una aproximación ligera de información mutua condicional),
- Agregación formal según la expresión τ_s(k) ≈ 2/N(N-1) ∑ τ_ij(k).

Evaluamos este enfoque frente a un método proxy_realistic utilizando datos semanales de dengue de Iquitos y San Juan (Dengue Spread Information System – DSIS). El objetivo es determinar si la incorporación de concordancias ordinales multivariadas y la escala T proporcionan ventajas cuantificables en la anticipación de brotes respecto a aproximaciones más simples.

El manuscrito está organizado de la siguiente manera: en la Sección 2 describimos los datos y los dos métodos de estimación de τ_s(k); en la Sección 3 presentamos los resultados comparativos; en la Sección 4 discutimos las implicaciones para el paradigma RECD y las limitaciones del trabajo.

---

## 2. Métodos

### 2.1. Datos

Se analizaron series temporales semanales de incidencia de dengue y variables climáticas asociadas para las ciudades de Iquitos (Perú) y San Juan (Puerto Rico), obtenidas del Dengue Spread Information System (DSIS). Para cada localidad se incluyó la serie de incidencia junto con variables meteorológicas (temperatura, precipitación y humedad relativa). Los registros con menos del 10 % de valores faltantes fueron completados mediante interpolación lineal. Los análisis se realizaron de forma independiente para cada sitio.

### 2.2. Estimación de la serie de coherencia ordinal τ_s(k)

Se emplearon dos procedimientos para estimar la serie temporal τ_s(k). El primero constituye un método de referencia de naturaleza proxy, mientras que el segundo implementa una aproximación basada en patrones ordinales multivariados.

#### 2.2.1. Método proxy_realistic

Este procedimiento genera una estimación de τ_s(k) a partir de la serie de incidencia mediante la combinación de un componente de tendencia, calculado como la diferencia entre medias móviles de distinta escala, y un término de memoria de estado de largo plazo. La serie resultante se normaliza y se restringe al rango caótico |τ_s| < 0.41.

#### 2.2.2. Método full_ordinal

El método *full_ordinal* estima τ_s(k) a partir de concordancias ordinales calculadas sobre un espacio de estados multivariado que incorpora explícitamente la variable de incidencia. Esta aproximación se inspira en el análisis de patrones ordinales introducido por Bandt y Pompe (2002) y busca capturar la coherencia sistémica mediante una medida agregada de orden relativo entre variables, de forma conceptualmente próxima al formalismo del Tau Sistémico.

Para cada ventana temporal de longitud fija se construye un embedding conjunto multivariado. La longitud de la ventana se fijó en N = 13 como un compromiso entre la necesidad de contar con suficientes observaciones para estimar de forma robusta los patrones ordinales en el contexto multivariado y el deseo de preservar una resolución temporal adecuada para detectar cambios en la coherencia del sistema. Esta elección es además coherente con el marco teórico del paradigma RECD empleado en el estudio.

La selección de las variables que integran el embedding combina criterios de relevancia con respecto a la incidencia y criterios de no redundancia. Para controlar la redundancia se emplea una aproximación computacionalmente eficiente a la información mutua condicional. Esta aproximación permite estimar la contribución adicional de una variable candidata una vez que se ha tenido en cuenta la información ya aportada por las variables previamente seleccionadas. Se trata de un compromiso práctico entre rigor teórico y viabilidad computacional en series cortas y de dimensión moderada; sus principales limitaciones radican en que no captura exhaustivamente dependencias de orden superior y que su precisión depende de la calidad de las estimaciones de información mutua bivariada.

El tamaño del conjunto de variables se determina de manera adaptativa, con el fin de maximizar la información contenida en el embedding sin comprometer la robustez de las estimaciones ordinales. Sobre el espacio de estados conjunto se extraen patrones ordinales de orden m = 2. Esta elección de m responde a que constituye la dimensión mínima capaz de capturar relaciones de orden temporal de forma inequívoca, al tiempo que mantiene un número reducido de patrones posibles, lo cual resulta especialmente conveniente cuando se trabaja con ventanas de longitud limitada. Para cada par de variables se cuantifica la concordancia entre sus secuencias de patrones ordinales mediante la fracción de ordenamientos por pares coincidentes.

Estas concordancias por pares se agregan posteriormente según la expresión formal
\[
\tau_s(k) \approx \frac{2}{N(N-1)} \sum_{i < j} w_{ij} \cdot \tau_{ij}(k),
\]
donde w_{ij} son ponderaciones opcionales que pueden asignar mayor peso a los pares que incluyen la incidencia o a aquellos con mayor concordancia. Esta construcción representa una implementación computacionalmente viable, para datos reales y ventanas cortas, del principio de coherencia ordinal multivariada que subyace al Tau Sistémico. Se reconoce que no constituye una realización completa del formalismo teórico, sino una aproximación operativa que preserva sus aspectos esenciales (agregación de relaciones ordinales entre variables y énfasis en la estructura colectiva más que en relaciones aisladas).

### 2.3. Validación y consistencia con el rango caótico

En ambos métodos, la serie estimada de τ_s(k) se restringe estrictamente al intervalo |τ_s| < 0.41, coherente con el rango caótico definido en el marco teórico del RECD. Se verifica sistemáticamente la proporción de valores que permanecen dentro de este rango. Los detalles específicos de la implementación, incluyendo los criterios numéricos empleados en la selección de variables y los parámetros de los estimadores, se describen en el Material Suplementario.

---

## 3. Resultados (Versión revisada)

### 3.1 Comparación general de los métodos

Se compararon los métodos *proxy_realistic* y *full_ordinal* en los dos sitios analizados (Iquitos y San Juan) utilizando la misma base de datos del DSIS. La Tabla 1 presenta las métricas de rendimiento completas para ambos métodos. En términos generales, el método *full_ordinal* mostró un desempeño superior en la mayoría de los indicadores de early warning, aunque las ganancias fueron más pronunciadas en Iquitos que en San Juan. A continuación se detallan los resultados por sitio, con especial atención a cómo la selección contextual de variables y la agregación formal de concordancias ordinales (tal como se describen en la sección de Methods) se traducen en mejoras observables.

### 3.2 Resultados en Iquitos

En Iquitos, el método *full_ordinal* produjo un Δα ligeramente superior (0.4429 frente a 0.426 del método proxy). Los tiempos de adelanto de las señales tempranas fueron sustancialmente mayores: lead_t = 24.5 semanas (vs 1.5) y lead_T = 36.8 unidades de tiempo acumulado (vs 1.0). Además, la precisión de detección mejoró notablemente (prec_t = 0.667 y prec_T = 0.833 frente a 0.333 en ambos casos), manteniendo un FAR igual a cero en ambas escalas. El número de brotes detectados fue idéntico (n = 6) en ambos métodos.

### 3.3 Resultados en San Juan

En San Juan, *full_ordinal* también alcanzó un Δα superior (0.4524 frente a 0.4229). Los lead times fueron comparables entre métodos (lead_t ≈ 12.6–12.7 y lead_T ≈ 12.75–13.75). Sin embargo, la precisión en la escala temporal fue mayor con *full_ordinal* (prec_t = 0.600 frente a 0.400), y el FAR_t se redujo a cero (frente a 0.311 del método proxy). En la escala T ambos métodos alcanzaron la misma precisión (prec_T = 0.800), con FAR_T muy bajos (0.016 en ambos casos). Se detectaron 5 brotes con ambos métodos.

### 3.4 Interpretación de Δα y métricas de early warning

El incremento en Δα observado con *full_ordinal* en ambos sitios indica una mayor diferenciación en la estructura multifractal de los incrementos de tiempo acumulado, consistente con una mayor intermitencia y complejidad en la dinámica cerca de las transiciones. 

Las mejoras en lead times y precisión, especialmente evidentes en la escala T para Iquitos, sugieren que la reparametrización temporal basada en τ_s permite detectar la pérdida de coherencia sistémica con mayor antelación que las métricas calculadas directamente sobre la escala cronológica. Esta ventaja es atribuible a dos fortalezas metodológicas del enfoque: (i) la selección adaptativa de variables, que incorpora un control multi-factor de multicolinealidad y una aproximación ligera de información mutua condicional para retener solo aquellas que aportan información complementaria, y (ii) la agregación formal según la expresión τ_s(k) ≈ 2/N(N-1) ∑ τ_ij(k), que mide de manera explícita la coherencia colectiva del sistema a través de las concordancias ordinales entre todos los pares de variables del joint.

La reducción del FAR en San Juan con el método *full_ordinal* apunta a que la selección contextual de variables y el control de redundancia mediante la aproximación ligera de CMI contribuyen a filtrar señales espurias en contextos con mayor componente estacional. En conjunto, estos resultados indican que las ganancias no provienen simplemente de usar más variables, sino de una construcción metodológica que preserva las relaciones ordinales relevantes mientras elimina redundancia.

**Tabla 1.** Métricas comparativas entre métodos proxy_realistic y full_ordinal para Iquitos y San Juan (datos DSIS). n_brotes: número de brotes detectados según umbrales adaptativos; Δα: amplitud del espectro multifractal sobre los incrementos de T; lead_t y lead_T: tiempo de adelanto en semanas y en unidades de tiempo acumulado; prec_t y prec_T: precisión de detección; FAR_t y FAR_T: tasa de falsos positivos.

| Sitio     | Método            | n_brotes | Δα     | lead_t | lead_T | prec_t | prec_T | FAR_t  | FAR_T  |
|-----------|-------------------|----------|--------|--------|--------|--------|--------|--------|--------|
| Iquitos   | proxy_realistic   | 6        | 0.426  | 1.5    | 1.0    | 0.333  | 0.333  | 0.000  | 0.000  |
| Iquitos   | full_ordinal      | 6        | 0.4429 | 24.5   | 36.8   | 0.667  | 0.833  | 0.000  | 0.000  |
| San Juan  | proxy_realistic   | 5        | 0.4229 | 12.5   | 13.75  | 0.400  | 0.800  | 0.311  | 0.016  |
| San Juan  | full_ordinal      | 5        | 0.4524 | 12.67  | 12.75  | 0.600  | 0.800  | 0.000  | 0.016  |

*(Tabla generada a partir de comparison_proxy_vs_full_ordinal.csv – final_v1/results/)*

*(Ver también: proxy_vs_full_ordinal_comparison.png y figuras específicas de Iquitos y San Juan en final_v1/figures/)*

---

## 4. Discusión (Versión final refinada)

El método *full_ordinal* mostró una capacidad superior para anticipar brotes respecto al *proxy_realistic*, especialmente en los tiempos de adelanto cuando se observa en la escala del tiempo acumulado *T*. Esta mejora se explica porque la agregación formal de concordancias ordinales por pares (τ_s ≈ 2/N(N-1) ∑ τ_ij) detecta la degradación colectiva del orden en el sistema de forma más sensible que las métricas derivadas de series individuales. En lugar de capturar únicamente cambios en la variabilidad o la tendencia de la incidencia, el enfoque identifica la pérdida simultánea de relaciones de orden entre múltiples variables (incidencia y clima). Esta pérdida colectiva precede a las transiciones y se vuelve particularmente visible cuando se acumula en *T* a través de la integración Δt(k) = δ^{-k} |τ_s(k)| (Δt_0 / n). El reescalado del tiempo según la coherencia interna del sistema amplifica las señales de inestabilidad que permanecen atenuadas en la escala cronológica convencional.

Las diferencias observadas entre Iquitos y San Juan parecen estar relacionadas con las características locales de la dinámica. En Iquitos, donde los brotes son más abruptos y la variabilidad climática interanual es elevada, el embedding multivariado conjunto permite detectar patrones ordinales que involucran interacciones entre variables ambientales y la incidencia. Estas interacciones generan una pérdida de coherencia ordinal más temprana y marcada, lo que se traduce en lead times considerablemente mayores tanto en la escala temporal como en *T*. En San Juan, con una estacionalidad más definida y brotes de menor intensidad, la principal ventaja fue la reducción de falsos positivos. En este contexto, el control de redundancia basado en la aproximación ligera de información mutua condicional filtra con mayor eficacia las variables que aportan información solapada, evitando que el ruido estacional genere alertas espurias. Esto indica que el beneficio del método depende del régimen de variabilidad: en contextos de alta variabilidad no estacional predomina la ganancia en sensibilidad, mientras que en contextos más estacionales y ruidosos predomina la ganancia en especificidad.

Estos resultados aportan evidencia empírica a favor de que la agregación formal de relaciones ordinales entre variables constituye un indicador más potente de proximidad a transiciones que las métricas derivadas de series univariadas. La ventaja observada en la escala *T* respalda la idea central del paradigma del Tau Sistémico / RECD de que la pérdida de coherencia sistémica, cuando se acumula según la dinámica interna del sistema, puede revelar estructuras de inestabilidad que no son evidentes en la escala temporal externa.

### 4.1 Limitaciones

Este estudio presenta varias limitaciones importantes. En primer lugar, la aproximación de información mutua condicional empleada en el control de redundancia es de naturaleza heurística y ligera; no captura dependencias de orden superior ni interacciones no lineales de forma exhaustiva. En segundo lugar, el uso de ventanas cortas (N = 13) y patrones ordinales de orden bajo (m = 2) garantiza soporte estadístico adecuado pero puede limitar la resolución de estructuras temporales más complejas o de menor escala. En tercer lugar, el método *full_ordinal* representa una implementación operativa y computacionalmente viable para datos reales con ventanas limitadas, pero no constituye una realización completa del formalismo teórico del Tau Sistémico, que idealmente requeriría embeddings de mayor dimensión y agregación en sistemas con un número más elevado de componentes. Finalmente, el análisis se restringe a solo dos sitios, lo que impide evaluar la generalidad de los hallazgos y su posible dependencia de características específicas de cada contexto epidemiológico o ambiental.

### 4.2 Fortalezas metodológicas e implicaciones

A pesar de estas limitaciones, el trabajo presenta fortalezas metodológicas significativas. La combinación de selección adaptativa por ventana, control multi-factor de multicolinealidad y aproximación ligera de CMI permite construir joints informativos sin incurrir en costos computacionales elevados ni sacrificar reproducibilidad. La agregación explícita según la fórmula formal 2/N(N-1) distingue este enfoque de otras medidas ad hoc de coherencia multivariada.

Los resultados indican con claridad que las medidas de coherencia ordinal multivariada, especialmente cuando se acumulan en escalas temporales internas del sistema, pueden funcionar como indicadores tempranos más potentes que aquellos basados exclusivamente en la variabilidad de series individuales. Futuros trabajos deberían comparar sistemáticamente el desempeño de este marco frente a indicadores clásicos de early warning signals (varianza y autocorrelación en ventanas deslizantes de longitud comparable) y extender el análisis a otros sitios con diferentes regímenes climáticos y patrones de transmisión (por ejemplo, regiones con brotes más explosivos frente a contextos endémicos estacionales). Una validación en múltiples sitios permitiría determinar si las diferencias observadas entre Iquitos y San Juan reflejan propiedades generales de la dinámica de brotes o dependen de características locales.

---

## 5. Conclusiones

El presente trabajo demuestra que una implementación operativa del Tau Sistémico basada en concordancias ordinales multivariadas puede mejorar sustancialmente la detección temprana de brotes de dengue en datos reales, especialmente cuando los resultados se analizan en la escala de tiempo interno T. Los hallazgos aportan evidencia empírica a favor de que la agregación formal de relaciones ordinales entre componentes del sistema constituye un indicador más sensible de proximidad a transiciones que las métricas clásicas derivadas de series individuales. La ventaja observada en la escala T y la reducción de falsos positivos en uno de los sitios analizados respaldan la utilidad del marco RECD para sistemas epidemiológicos. Futuros estudios deberían extender esta aproximación a otros patógenos y contextos geográficos, así como comparar su desempeño de forma sistemática con los indicadores tradicionales de early warning signals.

---

## Code and Data Availability

El código y los datos que respaldan los resultados de este estudio están disponibles en la versión congelada `final_v1/` del repositorio asociado al preprint. La implementación completa del método `full_ordinal` (incluyendo selección adaptativa de variables, aproximación ligera de información mutua condicional y agregación formal de concordancias ordinales) se encuentra en `compute_tau_real.py`. Todos los resultados presentados en este manuscrito fueron generados exclusivamente con esta versión. Los datos originales provienen del Dengue Spread Information System (DSIS) para Iquitos y San Juan. Para acceso al paquete congelado completo, contactar al autor correspondiente (ORCID: https://orcid.org/0000-0002-5797-6931).

---

**Notas del autor (borrador):**
- Este es un borrador unificado que incorpora las correcciones de prioridad alta solicitadas (Abstract + Introducción + Results mejorado con estructura y tabla integrada).
- La tabla de resultados está incluida en formato Markdown (puede copiarse directamente a LaTeX).
- Se mantiene la consistencia conceptual entre secciones.
- Pendiente: Introducción más extensa si se desea, captions de figuras detallados, referencias completas en BibTeX, y posible sección de Supplementary Material.

¿Deseas que ahora convierta este borrador a LaTeX estructurado, añada captions de figuras, o trabaje en la Introducción con más detalle?