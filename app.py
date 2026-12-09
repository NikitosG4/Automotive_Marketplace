from flask import Flask

app = Flask(__name__)

cars = [{
        "id": 1,
        "make": "Toyota",
        "model": "Camry",
        "year": 2020,
        "price": 18500
    },
    {
        "id": 2,
        "make": "Honda",
        "model": "Civic",
        "year": 2021,
        "price": 20000
    }

]

@app.get("/cars")
def get_cars():
    return cars