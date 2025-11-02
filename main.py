from src.data_loader import load_diabetes_data
from src.data_cleaner import DiabetesDataCleaner

def main():
    # Load data
    df = load_diabetes_data()
    if df is None:
        return
    
    # Clean data
    cleaner = DiabetesDataCleaner()
    df_clean = cleaner.handle_biological_zeros(df)
    df_imputed = cleaner.impute_missing_values(df_clean)
    
    # Save processed data
    df_imputed.to_csv('data/processed/cleaned_diabetes.csv', index=False)
    print("✅ Processing completed!")

if __name__ == "__main__":
    main()