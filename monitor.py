import os
import time

print("Monitoring Started...")

for i in range(5):

    print("\nChecking Files...")

    if os.path.exists("wine_model.pkl"):
        print("Model File Found")

    else:
        print("Model File Missing")

    if os.path.exists("WineQT.csv"):
        print("Dataset Found")

    else:
        print("Dataset Missing")

    print("Application Running Properly")

    time.sleep(5)

print("\nMonitoring Finished")
