from datetime import datetime
from airflow.sdk import dag, task

@dag(start_date=datetime(2026, 12, 3), schedule=None, catchup=False)
def etl_demo():
    @task
    def extract():
        return [1, 2, 3, 4, 5]

    @task
    def transform(nums):
        return [n * n for n in nums]

    @task
    def load(nums):
        print(f"Сумма квадратов: {sum(nums)}")

    load(transform(extract()))

etl_demo()