import pandas as pd

path = "sample.pdf/random_sample_data.xlsx"

df = pd.read_excel(path)

print(df)
print(dir(pd))

sheets= pd.read_excel(path, sheet_name=None)

#print all sheets
print(sheets.keys)