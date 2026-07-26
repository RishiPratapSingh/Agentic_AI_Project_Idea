import os
import time
import subprocess
import psutil

print("Watchdog Service Started...")

PROJECT_PATH = r"C:\Users\userp\OneDrive\Desktop\hellopython"
def is_test_running():
    for process in psutil.process_iter(['name', 'cmdline']):
        try:
            cmdline = process.info['cmdline']

            if cmdline and "test.py" in " ".join(cmdline):
                return True

        except:
            pass

    return False

os.system("start chrome")
os.system("start https://www.google.com")
os.system("start https://www.youtube.com")
os.system("start https://web.whatsapp.com")

subprocess.Popen(
    f'start cmd /k python "{PROJECT_PATH}\\test.py"',
    shell=True
)

while True:

    print("Test Running =", is_test_running())

    if not is_test_running():

        print("TEST.PY CLOSED - REOPENING")

        subprocess.Popen(
            f'start cmd /k python "{PROJECT_PATH}\\test.py"',
            shell=True
        )

    time.sleep(10)