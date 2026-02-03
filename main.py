from fastapi import FastAPI
import json

app = FastAPI()

global data

with open('./data.json') as f:
    data = json.load(f)


@app.get('/')
def hello_world():
    return 'Hello, World!'

@app.get("/stats")
def get_stats():
    stats = {}

    for student in students:
        meal = student["pref"]
        programme = student["programme"]

        if meal in stats:
            stats[meal] += 1
        else:
            stats[meal] = 1

        if programme in stats:
            stats[programme] += 1
        else:
            stats[programme] = 1

    return stats

#Exercise 2
@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}


@app.get("/subtract/{a}/{b}")
def subtract(a: int, b: int):
    return {"result": a - b}


@app.get("/multiply/{a}/{b}")
def multiply(a: int, b: int):
    return {"result": a * b}


@app.get("/divide/{a}/{b}")
def divide(a: int, b: int):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}
