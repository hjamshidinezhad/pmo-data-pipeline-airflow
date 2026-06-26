from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def say_hello():
    print("Hello Hassan")
    print("Airflow is running successfully")

with DAG(
    dag_id="hello_hassan",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:

    hello = PythonOperator(
        task_id="hello_task",
        python_callable=say_hello
    )