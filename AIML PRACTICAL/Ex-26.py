import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Dataset
data = pd.DataFrame({'Marks': [40, 50, 60, 70, 80]})

# Min-Max Scaling
mms = MinMaxScaler()
print("Min-Max Scaling:")
print(mms.fit_transform(data))

# Standardization
ss = StandardScaler()
print("Standardization:")
print(ss.fit_transform(data))