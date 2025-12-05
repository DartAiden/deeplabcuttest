import os
import random
datapath = r"MouseLickProject-adart-2025-11-26\labeled-data"
for i in os.listdir(datapath):
    for num in range(400):
        files = os.listdir(os.path.join(datapath, i))
        removable = random.sample(files, 400)
        for j in removable:
            path = os.path.join(datapath, i, j)
            os.remove(path)

    