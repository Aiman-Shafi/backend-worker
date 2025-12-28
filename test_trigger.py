import time
import os
# Override REDIS_URL for local execution before importing app
os.environ["REDIS_URL"] = "redis://localhost:6379/0"

from src.tasks import perform_heavy_lift

# Enqueue the task
print("Triggering task...")
result = perform_heavy_lift.delay({"foo": "bar"})
print(f"Task triggered with ID: {result.id}")

# Wait a bit to let the worker pick it up
time.sleep(2)
print("Check worker logs to verify execution.")
