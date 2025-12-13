# From this post https://medium.com/@rganesh0203/databricks-workflow-or-airflow-which-should-go-738ff6d31125
# How to organise differently DAGS
from airflow import DAG
from airflow.operators.python_operator import PythonOperator
from airflow.utils.dates import days_ago


from datetime import datetime
import pandas as pd

# Storage on Azure
# I'll skip that from their example
# from azure.storage.blob import BlobServiceClient

# Default arguments
# So this normally specified in the DAG definition, but here we set it at the top
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': days_ago(1),
    'retries': 1,
}

# Define the DAG separatately
dag = DAG(
  'daily_file_processing',
  default_args=default_args,
  description='A simple DAG to process daily files',
  schedule_interval='@daily',
)

def process_file():
  # Parameters
  date_suffix = datetime.now().strftime('%Y%m%d-%H%M')
  output_file_name = f"processed_baby_feed_{date_suffix}.csv"

  data = pd.read_csv("data/baby_feed_times.csv", sep=";")
  data = data.fillna("")

  # Write back the file
  data.to_csv(f"data/{output_file_name}", index=False)

# Define the task
process_task = PythonOperator(
  task_id='process_file', # Probably the name of the task in the Airflow UI
  python_callable=process_file,
  dag=dag
)