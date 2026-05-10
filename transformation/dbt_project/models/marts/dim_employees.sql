{{ config(materialized='table') }}

select
    {{ dbt_utils.generate_surrogate_key(['name', 'job_title', 'department']) }} as employee_key,
    name,
    job_title,
    department,
    employment_type,
    case
        when pay_frequency = 'Salary' then annual_salary
        when pay_frequency = 'Hourly' then (hourly_rate * typical_hours * 52)
        else null
    end as annualized_salary
from {{ ref('stg_employees') }}
where name is not null