import numpy as np

def clean_data(df):
    return df.dropna()

def analyze(df):
    scores = df['Score'].values
    return {
        "Mean": np.mean(scores),
        "Max": np.max(scores),
        "Min": np.min(scores)
    }