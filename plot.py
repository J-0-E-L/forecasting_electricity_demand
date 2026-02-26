#!venv/bin/python3
from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

data = pd.read_csv("data/VIC1_demand.csv")
data["interval_datetime"] = pd.to_datetime(data["interval_datetime"], utc=False)
x, y = data.resample("D").mean().transpose().values

print(x)
#x, y = data[0 <= data["interval_datetime"].dt.hour <= 24)].head(24*2*30).transpose().values
fig, ax = plt.subplots()

ax.plot(x, y)
ax.tick_params(labelbottom=False)
fig.savefig("out")
