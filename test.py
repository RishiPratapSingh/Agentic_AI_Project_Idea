import time
import sys

print("====================================")
print("Hello from test.py!")
print(f"Python version: {sys.version}")
print("This script is being monitored by service.py.")
print("====================================")

while True:
    print("test.py is active and running...")
    time.sleep(5)
