# ==========================================
# MONITORING SCRIPT
# ==========================================

import os
import time

print("Monitoring Started...")

while True:

    print("\nChecking Model Files...")

    if os.path.exists("wine_model.pkl"):
        print("Model File Found")

    else:
        print("Model File Missing")

    if os.path.exists("WineQT.csv"):
        print("Dataset Found")

    else:
        print("Dataset Missing")

    print("Application Running Properly")

    time.sleep(10)
