#!venv/bin/python3
from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

in_filename = "data/demand.csv"
data = pd.read_csv(in_filename)
data["INTERVAL_DATETIME"] = pd.to_datetime(data["INTERVAL_DATETIME"])
data.set_index("INTERVAL_DATETIME", inplace=True)

fig, ax = plt.subplots()

week_means = data["VIC1"].resample("D").mean()
week_means.plot(ax=ax)
fig.savefig("out")
