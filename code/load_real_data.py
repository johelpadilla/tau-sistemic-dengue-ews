"""
load_real_data.py
Módulo para cargar y preprocesar datos reales (San Juan / Iquitos / DSIS repo).

Soporta carga real desde CSV de diferentes fuentes, incluyendo el repositorio
DengueSpreadInformationSystemDSIS (con datos de Iquitos y San Juan).

Incluye get_expected_columns para mapear columnas según sitio.
Reutiliza la lógica del pipeline sintético.
"""

import numpy as np
import pandas as pd
from datetime import datetime

def get_expected_columns(site):
    """
    Devuelve las columnas esperadas según el sitio/fuente de datos.
    Soporta el repositorio DSIS (Iquitos/San Juan dengue data).
    """
    site = str(site).lower()
    if site in ("iquitos", "dsis_iquitos"):
        # Del repo DSIS: data/iquitos/combined_data.csv o complete_data.csv filtrado
        return ['date', 'total_cases', 'population', 'TMAX', 'TMIN', 'TAVG', 'TDTR', 'PRCP', 
                'air_temperature', 'dew_point_temperature', 'relative_humidity', 'specific_humidity']
    elif site in ("san_juan", "sanjuan", "dsis_san_juan", "prvcu"):
        # Datos de San Juan del mismo repo o del doctorado (AedesG8, epi weeks)
        return ['date', 'incidence', 'total_cases', 'Mosquito count', 'Rate Week', 'Risk', 'trapid']
    elif site in ("iquitos_dengue",):
        # dengue_data.csv del repo (season, season_week, total_cases)
        return ['week_start_date', 'total_cases', 'denv1_cases', 'denv2_cases', 'denv3_cases', 'denv4_cases']
    else:
        return ['date', 'density', 'temp_mean', 'rainfall', 'incidence']

def load_real_data(path=None, site="example", variables=None, start_date=None, freq='D'):
    """
    Carga datos reales de series temporales o genera ejemplos.

    Si path se proporciona, carga el CSV real (soporta el formato del repo DSIS).
    Renombra 'total_cases' o 'cases' a 'incidence' para compatibilidad con el pipeline.
    Añade 'time_index'.
    """
    if variables is None:
        variables = get_expected_columns(site)

    if path is not None:
        try:
            df = pd.read_csv(path)
            # Parse date - soportar 'date', 'week_start_date' o primera columna
            date_col = None
            for col in df.columns:
                lcol = col.lower()
                if lcol in ['date', 'week_start_date', 'fecha']:
                    date_col = col
                    break
            if date_col:
                df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
                df = df.set_index(date_col).sort_index()
            else:
                # Intentar primera columna como fecha
                first = df.columns[0]
                try:
                    df[first] = pd.to_datetime(df[first], errors='coerce')
                    if df[first].notna().sum() > 0:
                        df = df.set_index(first).sort_index()
                except:
                    pass

            # Renombrar para compatibilidad con pipeline (incidence)
            if 'total_cases' in df.columns and 'incidence' not in df.columns:
                df['incidence'] = df['total_cases']
            if 'cases' in df.columns and 'incidence' not in df.columns:
                df['incidence'] = df['cases']

            # Seleccionar variables disponibles
            available = [v for v in variables if v in df.columns]
            if not available and variables:
                available = [v for v in variables if v in df.columns]
            if not available:
                # Keep useful columns: incidence if present, or first numeric cols
                available = [c for c in df.columns if c in ['incidence', 'total_cases', 'cases', 'density', 'population'] or str(df[c].dtype) in ['float64', 'int64']][:6]

            df = df[[c for c in available if c in df.columns]].copy()
            print(f"[INFO] Datos reales cargados desde: {path} (sitio={site})")

            # Validaciones y manejo de missing data
            missing = df.isnull().sum().sum()
            missing_pct = (missing / df.size) * 100 if df.size > 0 else 0
            if missing > 0:
                print(f"[WARN] {missing} valores faltantes detectados ({missing_pct:.1f}% del total).")
                if missing_pct < 10:
                    print("[INFO] Bajo porcentaje de missing (<10%), aplicando interpolación lineal simple.")
                    df = df.interpolate(method='linear', limit_direction='both')
                    df = df.fillna(method='bfill').fillna(method='ffill')
                else:
                    print("[WARN] Alto porcentaje de missing. Considere imputación más avanzada.")
            if len(df) < 50:
                print("[WARN] Pocas observaciones (<50); resultados pueden no ser robustos.")

        except Exception as e:
            print(f"[ERROR] Falló carga de {path}: {e}. Usando datos de ejemplo.")
            path = None

    if path is None:
        # Datos de ejemplo (estructura similar a Iquitos/San Juan)
        print(f"[INFO] Generando datos de ejemplo para sitio '{site}' (placeholder).")
        n_steps = 1500
        if start_date is None:
            start_date = datetime(2010, 1, 1)
        else:
            start_date = pd.to_datetime(start_date)

        dates = pd.date_range(start=start_date, periods=n_steps, freq=freq)
        t = np.arange(n_steps)
        density = 500 + 50 * np.sin(2 * np.pi * t / 365) + np.random.normal(0, 20, n_steps)
        temp_mean = 27 + 2 * np.sin(2 * np.pi * t / 365) + np.random.normal(0, 1, n_steps)
        rainfall = 5 + 4 * np.sin(2 * np.pi * t / 365 + 1) + np.random.exponential(2, n_steps)
        incidence = np.abs(10 + 8 * np.sin(2 * np.pi * t / 180) + np.random.normal(0, 3, n_steps))

        data = {
            'density': density,
            'temp_mean': temp_mean,
            'rainfall': rainfall,
            'incidence': incidence
        }
        df = pd.DataFrame(data, index=dates)
        df = df[[v for v in variables if v in data]] if variables else df
        df.index.name = 'date'

    # Asegurar time_index
    if not isinstance(df.index, pd.DatetimeIndex):
        df = df.sort_index()
    df = df.dropna(how='all')
    if 'time_index' not in df.columns:
        df['time_index'] = np.arange(len(df))

    print(f"[INFO] Datos listos: {len(df)} pasos, variables: {list(df.columns)}")
    return df

def align_temporal_resolution(df, target_freq='D'):
    if target_freq != 'D':
        print(f"[INFO] Remuestreo a {target_freq} (placeholder).")
        df = df.resample(target_freq).mean()
    df = df.dropna(how='all')
    df['time_index'] = np.arange(len(df))
    return df

if __name__ == "__main__":
    # Prueba con datos de ejemplo
    df = load_real_data(site="iquitos")
    print(df.head())
    print("Columnas:", list(df.columns))
