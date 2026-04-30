import json
import time
import random
from datetime import datetime
import os

base_path = "../local_data/stream/"

event_types = ["ORDER_CREATED", "ORDER_UPDATED", "ORDER_CANCELLED"]

def generate_event():
    event = {
        "event_type": random.choice(event_types),
        "order_id": random.randint(1000, 9999),
        "customer_id": random.randint(1, 100),
        "product_id": random.randint(1, 50),
        "amount": random.randint(100, 5000),
        "event_time": datetime.now().isoformat(),
        "last_updated": datetime.now().isoformat()
    }

    # Late arriving data (20%)
    if random.random() < 0.2:
        event["event_time"] = "2026-04-14T10:00:00"

    # Bad data (10%)
    if random.random() < 0.1:
        event["amount"] = None

    return event


def get_file_path():
    now = datetime.now()

    # Partition folders (YEAR/MONTH/DAY/HOUR)
    folder = now.strftime("%Y/%m/%d/%H/")
    full_path = base_path + folder

    os.makedirs(full_path, exist_ok=True)

    # File name per minute
    file_name = now.strftime("orders_%Y%m%d_%H%M.json")

    return full_path + file_name


while True:
    event = generate_event()
    file_path = get_file_path()

    with open(file_path, "a") as f:
        f.write(json.dumps(event) + "\n")

        # Duplicate (10%)
        if random.random() < 0.1:
            f.write(json.dumps(event) + "\n")

    print("Written to:", file_path)
    time.sleep(2)