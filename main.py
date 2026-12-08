import os

os.makedirs("/output", exist_ok=True)
line = "My GPS told me to turn left into a lake, then, with total confidence, rerouted me through a car park in a country I've never visited."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
