import pandas as pd
import numpy as np
import os

def load_diabetes_data():
    # Try multiple possible paths
    possible_paths = [
        '../data/raw/Diabetes Missing Data.csv',  # From notebook folder
        'data/raw/Diabetes Missing Data.csv',     # From root folder
        '../../DATASCIENCE/data/raw/Diabetes Missing Data.csv'  # Absolute-like
    ]
    
    for path in possible_paths:
        try:
            df = pd.read_csv(path)
            print(f"✅ Dataset loaded from: {path}")
            print(f"✅ Dataset shape: {df.shape[0]} rows, {df.shape[1]} columns")
            return df
        except FileNotFoundError:
            continue
    
    print("❌ File not found in any location. Please check file path.")
    return None

def explore_data(df):
    """Perform comprehensive data exploration."""
    print("📊 DATA EXPLORATION")
    print("=" * 50)
    print(f"Shape: {df.shape}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nMissing Values:\n{df.isnull().sum()}")
    print(f"\nClass Distribution:\n{df['Class'].value_counts()}")
    return df