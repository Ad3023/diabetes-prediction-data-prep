
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder

class DiabetesFeatureEngineer:
    def create_age_groups(self, df):
        """Create age group categories."""
        bins = [20, 30, 40, 50, 100]
        labels = ['Young', 'Middle-Aged', 'Senior', 'Elderly']
        df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)
        return df

    def create_bmi_categories(self, df):
        """Create BMI categories."""
        bins = [0, 18.5, 25, 30, 100]
        labels = ['Underweight', 'Normal', 'Overweight', 'Obese']
        df['BMI_Category'] = pd.cut(df['BMI'], bins=bins, labels=labels)
        return df

    def encode_categorical_features(self, df):
        """Encode categorical features."""
        le = LabelEncoder()
        if 'Age_Group' in df.columns:
            df['Age_Group_Encoded'] = le.fit_transform(df['Age_Group'])
        if 'BMI_Category' in df.columns:
            df['BMI_Category_Encoded'] = le.fit_transform(df['BMI_Category'])
        return df
