import streamlit as st
import duckdb
import pandas as pd
import os

st.set_page_config(layout="wide")
st.title("Análisis de empleados de Chicago")

# Ruta al archivo DuckDB
db_path = os.path.join(os.path.dirname(__file__), '..', 'output', 'nyc_taxi.duckdb')
if not os.path.exists(db_path):
    st.error(f"Archivo DuckDB no encontrado en {db_path}. Asegúrate de ejecutar 'dbt run' y 'dbt run-operation publish'.")
    st.stop()

conn = duckdb.connect(db_path)

st.header("Métricas globales")
query_metrics = """
SELECT 
    COUNT(*) as total_employees,
    ROUND(AVG(annualized_salary), 2) as avg_salary,
    COUNT(DISTINCT department) as total_departments
FROM dbt_green.dim_employees
WHERE annualized_salary IS NOT NULL
"""
df_metrics = conn.execute(query_metrics).fetchdf()
st.dataframe(df_metrics)

st.header("Top 10 departamentos por salario promedio")
query_deps = """
SELECT department, COUNT(*) as employees, ROUND(AVG(annualized_salary), 2) as avg_salary
FROM dbt_green.dim_employees
WHERE annualized_salary IS NOT NULL
GROUP BY department
ORDER BY avg_salary DESC
LIMIT 10
"""
df_deps = conn.execute(query_deps).fetchdf()
st.bar_chart(df_deps.set_index('department')['avg_salary'])

st.header("Distribución por tipo de jornada")
query_type = """
SELECT employment_type, COUNT(*) as total,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM dbt_green.dim_employees), 2) as percentage
FROM dbt_green.dim_employees
GROUP BY employment_type
"""
df_type = conn.execute(query_type).fetchdf()
st.table(df_type)
