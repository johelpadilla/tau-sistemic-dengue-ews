# Tau Sistémico y patrones ordinales multivariados para la detección temprana de brotes de dengue: evidencia en datos reales de Iquitos y San Juan

**Repositorio de código (GitHub):**  
https://github.com/johelpadilla/tau-sistemic-dengue-ews (snapshot final_v1 reproducible)

**Título del trabajo**  
Implementación operativa del Tau Sistémico (RECD) mediante patrones ordinales multivariados conjuntos para la generación de señales tempranas de alerta en datos reales de dengue (Iquitos y San Juan, DSIS).

**Descripción breve**  
Este repositorio contiene el código, resultados, figuras y el manuscrito LaTeX del preprint sobre la aplicación del paradigma del Tau Sistémico a datos epidemiológicos reales. 

El método principal (`full_ordinal`) estima la coherencia ordinal sistémica \(\tau_s(k)\) utilizando concordancias ordinales calculadas entre todas las variables de un embedding conjunto multivariado (incluyendo la variable de incidencia). Incorpora selección adaptativa de variables por ventana, control multi-factor de multicolinealidad y una aproximación ligera de información mutua condicional. Los resultados se agregan formalmente según la expresión \(\tau_s(k) \approx \frac{2}{N(N-1)} \sum_{i<j} \tau_{ij}(k)\) y se presentan en la escala de tiempo interno acumulado \(T\).

Se compara con un método proxy_realistic utilizando datos semanales del Dengue Spread Information System (DSIS). El enfoque *full_ordinal* muestra mejoras significativas en lead times (especialmente en la escala \(T\)) y reducción de falsos positivos, aportando evidencia empírica al valor del marco RECD en sistemas reales.

Todos los resultados presentados corresponden a la versión congelada `final_v1`.

**Estructura del repositorio**

Este repositorio en GitHub contiene directamente el snapshot reproducible `final_v1` (los archivos del preprint congelado). La estructura es:

```
├── README.md
├── .gitignore
├── manuscript/
│   ├── tau_sistemic_dengue_ews_preprint.tex   # Manuscrito principal en LaTeX (compilable)
│   └── tau_sistemic_dengue_ews_preprint.pdf   # PDF del preprint
├── docs/
│   ├── tau_sistemic_dengue_ews_preprint.md    # Versión Markdown de respaldo del manuscrito
│   ├── discussion_tau_sistemic_dengue.md      # Sección Discussion
│   └── implementation_notes.md                # Notas técnicas y resumen de implementación
├── code/
│   ├── compute_tau_real.py                    # Implementación principal (full_ordinal + proxy)
│   └── load_real_data.py                      # Cargador de datos DSIS
├── results/
│   ├── comparison_proxy_vs_full_ordinal.csv
│   ├── comparison_proxy_vs_full_ordinal.tex
│   ├── results_iquitos_full_ordinal.csv
│   ├── results_san_juan_full_ordinal.csv
│   └── real_vs_synthetic_summary.csv
├── figures/
│   ├── proxy_vs_full_ordinal_comparison.png
│   ├── iquitos_real_ews_comparison.png
│   └── real_data_ews_comparison_san_juan.png
└── final_implementation_summary.md            # Resumen técnico
```

**Instrucciones para compilar el LaTeX**

```bash
cd manuscript
pdflatex -interaction=nonstopmode tau_sistemic_dengue_ews_preprint.tex
pdflatex -interaction=nonstopmode tau_sistemic_dengue_ews_preprint.tex
```

- Requiere una distribución TeX completa (TeX Live o MiKTeX) con los paquetes: `booktabs`, `natbib`, `graphicx`, `amsmath`, `geometry`, `setspace`, `hyperref`, `float`.
- Las figuras se buscan en `../figures/` (ruta relativa desde la carpeta `manuscript/`).
- El PDF resultante incluye la tabla integrada con `booktabs` y referencias a las figuras.
- Para una compilación limpia, se recomienda ejecutar dos veces (la segunda pasada resuelve referencias y el índice).

**Instrucciones para ejecutar el código**

```bash
cd code
python3 compute_tau_real.py
```

Esto ejecuta las pruebas internas del módulo (métodos proxy_realistic y full_ordinal sobre datos de Iquitos).

Para reproducir los resultados completos del preprint (ambos sitios):

```bash
cd code
python3 -c "
from load_real_data import load_real_data
from compute_tau_real import estimate_tau_s_from_real_series, validate_tau_s_series

print('=== Iquitos ===')
df = load_real_data(site='iquitos')
tau = estimate_tau_s_from_real_series(df, method='full_ordinal')
print('Validación:', validate_tau_s_series(tau))

print('\n=== San Juan ===')
df = load_real_data(site='san_juan')
tau = estimate_tau_s_from_real_series(df, method='full_ordinal')
print('Validación:', validate_tau_s_series(tau))
"
```

**Dependencias**
- Python ≥ 3.8
- numpy, pandas
- (Opcional pero recomendado) scikit-learn para `mutual_info_regression` (usada en la aproximación ligera de CMI)
- Para el pipeline completo de EWS: matplotlib, scipy

**Referencia al autor**

**Johel Padilla-Villanueva**  
Email: \texttt{joel.padilla2@upr.edu}  
ORCID: https://orcid.org/0000-0002-5797-6931

Este trabajo forma parte de la línea de investigación sobre el paradigma del Tau Sistémico / RECD. Para consultas o acceso a datos originales del DSIS, contactar al autor correspondiente (Johel Padilla-Villanueva, joel.padilla2@upr.edu).

---

**Licencia y uso**  
Este material corresponde a un preprint. La versión congelada `final_v1` se proporciona para reproducibilidad exacta de los resultados reportados en el manuscrito. No modificar los archivos de este snapshot si se desea replicar los números del artículo.

**Estado del snapshot (limpieza)**  
Este repositorio (snapshot `final_v1`) se mantiene limpio: sin archivos `.aux`, `.log`, `.out`, `.DS_Store`, `__pycache__` ni `.pyc` (estos se generan localmente al compilar o ejecutar y son ignorados por `.gitignore`). El PDF compilado `manuscript/tau_sistemic_dengue_ews_preprint.pdf` está incluido intencionalmente como artefacto reproducible.

---

**Depósito en Zenodo (PDF + código fuente reproducible + metadatos completos)**

Se incluyen herramientas listas para publicar el preprint en Zenodo de forma profesional y reproducible:

- `zenodo_metadata.json`: metadatos completos (título, autor con ORCID, afiliación UPR-RCM, abstract, 14+ keywords bilingües, subjects/categorías temáticas, 4 identificadores relacionados a trabajos previos del autor, licencia CC-BY-4.0, versión final_v1, etc.).
- `zenodo_upload.py`: script de un solo uso que:
  - Genera un paquete zip limpio y profesional (`tau_sistemic_dengue_ews_preprint_final_v1_reproducible_package.zip`) con el `.tex`, el PDF, código, figuras y resultados exactos.
  - Crea el depósito vía API de Zenodo, sube el PDF + el zip, y aplica automáticamente todos los metadatos ricos.
  - Soporta modo sandbox para pruebas. **Nunca publica automáticamente** (tú revisas en la interfaz web y pulsas Publish cuando todo esté correcto).

**Comandos recomendados (token nunca en el historial):**

```bash
# Ejecuta desde la raíz del repositorio (este snapshot en GitHub)

# 1. Preparar el paquete (sin token)
python3 zenodo_upload.py --prepare

# 2. Subir a Zenodo (recomendado)
export ZENODO_TOKEN="tu_token_personal_de_zenodo"
python3 zenodo_upload.py --upload

# Prueba primero en sandbox (sin DOI real)
python3 zenodo_upload.py --upload --sandbox
```

Obtén tu token en: https://zenodo.org/account/settings/applications/ (scopes: `deposit:actions` + `deposit:write`).

Tras publicar, reemplaza el placeholder del DOI en la descripción y actualiza este README si lo deseas. El paquete zip + el PDF individual quedan disponibles para descarga directa desde el registro Zenodo.

**Categorías y comunidades sugeridas (se pueden añadir/editar en la web de Zenodo tras el upload):**
- Subjects: Epidemiology, Public Health, Dynamical Systems, Applied Mathematics, Time Series Analysis, Complex Systems.
- Keywords ya incluidos (bilingües): Tau Sistémico, RECD, early warning signals, dengue, ordinal patterns / patrones ordinales multivariados, Bandt-Pompe, Iquitos, San Juan, DSIS, etc.
- Comunidades: busca "public health", "dynamical systems" o "epidemiology" y únete a las relevantes antes o después de publicar.
