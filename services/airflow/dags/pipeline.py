import sys
import os
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../.."))

with DAG(
    dag_id='automated_ml_pipeline',
    start_date=datetime(2025, 1, 1),
    schedule_interval='*/5 * * * *',
    catchup=False,
    max_active_runs=1,
    ) as dag:

    def data_engineering():
        from code.datasets.prepare_data import preprocess_and_split
        preprocess_and_split()
        print('Data engineering done: processed files saved.')


    def model_engineering():
        from code.models.train_model import train_and_save
        train_and_save()
        print('Model engineering done.')

    t1 = PythonOperator(task_id='data_engineering', python_callable=data_engineering)
    t2 = PythonOperator(task_id='model_engineering', python_callable=model_engineering)
    path = os.path.abspath('code/deployment')
    t3 = BashOperator(
        task_id='deploy',
        bash_command=f'cd {path} && docker-compose up -d --build'
    )
    t1 >> t2 >> t3
