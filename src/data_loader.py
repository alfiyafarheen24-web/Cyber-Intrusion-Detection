import pandas as pd

def load_data(filepath):
    """
    Load network traffic data from CSV file
    """
    try:
        data = pd.read_csv(filepath)
        return data
    except Exception as e:
        print("Error loading data:", e)
        return None
