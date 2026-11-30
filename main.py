"""FastAPI endpoints for basic arithmetic and greeting operations."""

import socket
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    """Return a basic health/welcome message."""
    return {"message": "it works !"}


@app.get("/addition")
def addition(a: int, b: int):
    """Return the sum of two integers."""
    return {
        "result a+b=": a + b,
        "developer": "Dev1",
    }


@app.get("/soustraction")
def soustraction(a: int, b: int):
    """Return the difference between two integers."""
    return {
        "result a-b=": a - b,
        "developer": "Dev1",
    }


@app.get("/greeting")
def greeting(name: str):
    """Return a greeting message along with host information."""
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
    except OSError:
        ip_address = "127.0.0.1"

    return {
        "message": f"Hello, {name}",
        "developer": "Dev2",
        "hostname": hostname,
        "IP": ip_address,
    }


@app.get("/multiply")
@app.post("/multiply")
def multiply(a: int = 0, b: int = 0):
    """Return the product of two integers."""
    return {
        "result a*b=": a * b,
        "developer": "Dev1",
    }


@app.post("/divide")
def divide(a: float, b: float):
    """Return the quotient of two floats or an error on division by zero."""
    if b == 0:
        return {"error": "Division par zéro impossible"}
    return {
        "result a/b=": a / b,
        "developer": "Dev2",
    }
