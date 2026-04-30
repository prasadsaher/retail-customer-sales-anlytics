import json
import time

file_path = "../local_data/stream/orders_stream.json"

with open(file_path, "r") as f:
    f.seek(0, 2)

    while True:
        line = f.readline()
        if not line:
            time.sleep(1)
            continue

        event = json.loads(line)
        print("Consumed:", event)