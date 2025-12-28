import time
from .celery_app import app

@app.task
def perform_heavy_lift(data):
    print(f"Starting heavy lift task with data: {data}")
    time.sleep(5)
    print("Heavy lift task completed")
    return {"status": "success", "data": data}
