
                              # Cleaning And Analysis
                             

import pandas as pd
import numpy as np
department_info = {
    "Department": ["HR", "IT", "Finance"],
    "Location": ["New York", "San Francisco", "Chicago"],
    "Manager": ["Laura", "Steve", "Nina"]
}
dav2 =pd.DataFrame(department_info)


data = {
    "Name": ["Alice_", "Bob", "Charlie", "David", "Eve", "Alice_"],
    "Age": [25, 30, 35, np.nan, 29, 25],
    "Department": ["HR", "IT", "Finance", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 70000, 62000, np.nan, 50000]
}
dav = pd.DataFrame(data)



dav = pd.read_csv("Data___/Pandas/sample.csv")       # load
print(dav.info())                     # inspect types & nulls
dav["Salary"] = dav["Salary"].fillna(dav["Salary"].mean())   # fill missing salary
dav["Promotion Salary"] = dav["Salary"] * 1.1  # compute new column
dav = pd.merge(dav, dav2, on="Department", how="left")      # add dept info
result = dav[dav["Age"] > 30]         # filter
print(result.head())
