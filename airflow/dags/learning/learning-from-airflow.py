from datetime import datetime

# Airflow imports
# From what I understand I need DAG and tasks (decorator?)
# The operators are what to define tasks as names? Essentially the "task" decorator 
# is useful to define python tasks without calling the PythonOperator?
from airflow.sdk import DAG, task
from airflow.providers.standard.operators.bash import BashOperator

# Dag represents a workflow (collection of tasks)
with DAG(dag_id="demo", start_date=datetime(2025, 12, 13), schedule="0 0 * * *") as dag:
  # Task with an operator
  hello = BashOperator(task_id="hello", bash_command="echo Hello World!")

  # Task with a decorator (python)
  @task()
  def airflow():
    print("airflow")

  # Set dependencies between tasks
    hello >> airflow()
