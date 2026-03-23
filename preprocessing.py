import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess_data(df):
    df = df.copy()

    # Remove missing values
    df.dropna(inplace=True)

    # Encode categorical column
    if 'Crime_Type' in df.columns:
        le = LabelEncoder()
        df['Crime_Type'] = le.fit_transform(df['Crime_Type'])

    # Extract hour
    if 'Time' in df.columns:
        df['Hour'] = pd.to_datetime(df['Time'], errors='coerce').dt.hour
        df['Hour'].fillna(df['Hour'].median(), inplace=True)
    else:
        df['Hour'] = np.random.randint(0, 24, size=len(df))

    # Create target
    df['High_Risk'] = np.where(
        df['Crime_Count'] > df['Crime_Count'].mean(), 1, 0
    )

    return df