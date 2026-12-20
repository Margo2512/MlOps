from datetime import datetime, timedelta
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG("broken_demo", start_date=datetime(2026, 1, 1),
         schedule=None, catchup=False,
         default_args={"retries": 2, "retry_delay": timedelta(seconds=10)}):
    step1 = BashOperator(task_id="step1", bash_command="echo ok")
    step2 = BashOperator(task_id="step2", bash_command="exit 1")
    step3 = BashOperator(task_id="step3", bash_command="echo done")
    step1 >> step2 >> step3