from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 8, 20),
}

with DAG(
    'spotify_data_pipeline',
    default_args=default_args,
    description='Generate and upload Spotify data daily',
    schedule_interval='@daily',
    catchup=False,
) as dag:

    generate = BashOperator(
        task_id='generate_data',
        bash_command='cd /absolute/path/to/data_generator && source ../venv/bin/activate && python3 generator.py'
    )

    upload = BashOperator(
        task_id='upload_data',
        bash_command='cd /absolute/path/to/data_generator && source ../venv/bin/activate && python3 uploader.py'
    )

    generate >> upload