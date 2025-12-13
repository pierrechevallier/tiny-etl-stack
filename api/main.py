from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pandas import read_csv

app = FastAPI()

@app.get("/baby-feed/all")
async def fetch_all_baby_feed_data():
    data = read_csv("data/baby_feed_times.csv", sep=";")
    data = data.fillna("")
    return data.to_dict()
