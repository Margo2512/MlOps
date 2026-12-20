from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG("daily_report", start_date=datetime(2026, 11, 28),
         schedule="@daily", catchup=True):
    BashOperator(task_id="report",
                 bash_command="echo 'Отчёт за {{ ds }}'")