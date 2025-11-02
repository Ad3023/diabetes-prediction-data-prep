import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

class DiabetesDataCleaner:
    def __init__(self):
        self.zero_invalid_cols = ['Glucose', 'Diastolic_BP', 'Skin_Fold', 'Serum_Insulin', 'BMI']
    
    def handle_biological_zeros(self, df):
        """Replace biologically impossible zeros with NaN."""
        df_clean = df.copy()
        print("🔄 Handling biological zeros...")
        for col in self.zero_invalid_cols:
            zero_count = (df_clean[col] == 0).sum()
            if zero_count > 0:
                print(f"   Replacing {zero_count} zeros in {col} with NaN")
                df_clean[col] = df_clean[col].replace(0, np.nan)
        return df_clean
    
    def impute_missing_values(self, df, strategy='median'):
        """Impute missing values using specified strategy."""
        imputer = SimpleImputer(strategy=strategy)
        df_imputed = df.copy()
        df_imputed[self.zero_invalid_cols] = imputer.fit_transform(df_imputed[self.zero_invalid_cols])
        print(f"✅ Missing values imputed using {strategy} strategy")
        return df_imputed