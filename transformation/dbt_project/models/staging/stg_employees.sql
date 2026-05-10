{{ config(materialized='table') }}

select
    "Name" as name,
    "Job Titles" as job_title,
    "Department" as department,
    "Full or Part-Time" as employment_type,
    "Salary or Hourly" as pay_frequency,
    try_cast("Annual Salary" as double) as annual_salary,
    try_cast("Hourly Rate" as double) as hourly_rate,
    try_cast("Typical Hours" as double) as typical_hours
from {{ ref('raw_employee_data') }}