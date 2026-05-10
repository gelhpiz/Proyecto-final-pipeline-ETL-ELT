{% macro publish() %}
    {% set create_schema_sql %}
        CREATE SCHEMA IF NOT EXISTS dbt_green;
    {% endset %}
    {% set copy_sql %}
        CREATE OR REPLACE TABLE dbt_green.dim_employees AS SELECT * FROM dbt_blue.dim_employees;
    {% endset %}
    {%- if target.name == 'green' -%}
        {% do log("Creando esquema dbt_green si no existe...", info=True) %}
        {% do run_query(create_schema_sql) %}
        {% do log("Publicando dim_employees en entorno green...", info=True) %}
        {% do run_query(copy_sql) %}
        {% do log("Publicación completada.", info=True) %}
    {%- else -%}
        {% do exceptions.warn("[WARNING]: Target no es 'green'. No se publica.") %}
    {%- endif -%}
{% endmacro %}