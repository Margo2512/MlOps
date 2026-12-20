from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG("hello_airflow", start_date=datetime(2026, 1, 1),
         schedule=None, catchup=False):
    hello = BashOperator(task_id="hello", bash_command="echo 'Привет из Airflow'")
    show_date = BashOperator(task_id="show_date", bash_command="date")
    hello >> show_date