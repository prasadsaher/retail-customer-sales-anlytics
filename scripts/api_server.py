from fastapi import FastAPI
import random
from datetime import datetime

app = FastAPI()

@app.get("/orders")
def get_orders():
    return {
        "order_id": random.randint(1000, 9999),
        "customer_id": random.randint(1, 100),
        "product_id": random.randint(1, 50),
        "amount": random.randint(100, 5000),
        "timestamp": datetime.now().isoformat()
    }