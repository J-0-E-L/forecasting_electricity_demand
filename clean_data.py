#!venv/bin/python3
import numpy as np
import pandas as pd
import os
from os import path

"""

Converts decompressed operational demand data archive in <in_dir> into a single csv file in <out_dir> with the following structure.

"interval_datetime", <REGION1>  , <REGION2>  , <REGION3>  , ...
<DATETIME>	   , <DEMAND_MW>, <DEMAND_MW>, <DEMAND_MW>, ...
"""

# Specify data archive in <in_dir> and output location in <out_dir> respectively
in_dir = "./raw_data/"
out_dir = "./data/"

# Find the files in the input directory
assert os.path.isdir(in_dir)
in_dirs = [in_dir + path for path in sorted(os.listdir(in_dir))]
in_dirs = filter(lambda p: os.path.splitext(p)[1].lower() == ".csv", in_dirs)

# Process each file in the input directory one at a time
all_data = []
for filename in in_dirs:
	# Each file has the format: "PUBLIC_ACTUAL_OPERATIONAL_DEMAND_DAILY_YYYYMMDD_YYYYMMDDTTTTTT.CSV" # TODO: find the date by looking at the 'informational' or 'comment' row
	date = pd.to_datetime(filename.split("_")[-2], utc=False)
	print(f"Extracting data for {date.strftime('%Y-%m-%d')}: {filename}")
	
	# Read in the data
	data = pd.read_csv(filename, header=1, skipfooter=1, parse_dates=False, date_format="%d/%m/%Y %H:%M", engine="python") # NOTE: This may not work for older AEMO CSV records
	# For some reason we have to expliciltly convert the datetimes # TODO: figure out why this is necessary
	data["INTERVAL_DATETIME"] = pd.to_datetime(data["INTERVAL_DATETIME"], utc=False)
	
	# Put the data in its final format
	data = data.pivot(index="INTERVAL_DATETIME", columns="REGIONID", values="OPERATIONAL_DEMAND.1") # NOTE: should the demand include OPERATIONAL_DEMAND_ADJUSTMENT and WDR_ESTIMATE?  

	# Make sure everything is sorted in order of time, then record this batch of data
	data.sort_index(inplace=True)
	all_data.append(data.copy())

# Join all of our data together
all_data = pd.concat(all_data) # this process is stable, so the data is still in order

# Ensure that the output directory exists
if not os.path.isdir(out_dir):
	os.mkdir(out_dir)

# Save the extracted data
all_data.to_csv(out_dir + "demand.csv")
