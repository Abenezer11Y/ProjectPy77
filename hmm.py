import pandas as pd
import numpy as np

students = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", "", "", ""],
    "Salary": [100, 200, "", ""]
}

df = pd.DataFrame(students)
print(df.to_string(index=False))
