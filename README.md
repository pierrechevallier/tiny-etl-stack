# tiny-etl-stack

A small repository to store code to do small ETL/ELT shenanigans.

## Summary

Right now I'm going to build something to process a CSV file with the time when my wife was feeding our daughter after she was born.

The business case? How long do we have to be able to sleep a bit and recover before we had to tend to the baby again? Honestly this is useful for both the mum and the baby, because babies don't talk and can't tell you when they are hungry, want to sleep or need to have their diaper changed. The more you know...

Anyway, back to the topic at hand.

## Tech stack

The stack I'm currently using is:

- FastAPI for processing data
- Streamlit for visualizing data
- Airflow for some automation and data orchestration

Later:

- `uv` to install the libraries (my MacBook is from 2012 and is seriously getting old)
- K8s at some point when I have the time
- Apache Kafa to integrate some things I want to learn (different events being logged)

## Structure

- `data/`: Directory to store sample data files.

## Get started

Set up a python virtual environment and activate it (duh)

```bash
python -m venv venv
source venv/bin/activate
```

Install the dependencies

```bash
pip install -r requirements.txt
```

As written above, my computer is just too old and doesn't support more modern dependency management. Right now I'm using `pip` and `venv`, but I plan on upgrading to `uv` as soon as I can. I might add it to the GH Actions workflow in the meantime though.

## FastAPI

Run the API

```bash
fastapi dev api/main.py
```

## Airflow

Initialise Airflow

```bash
# This is to register the new dags for Airflow
airflow db migrate

# Check the list of dags
airflow dags list

```
