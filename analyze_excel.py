import pandas as pd
import numpy as np
import os

def analyze_excel_file(file_path):
    """Analyze the Excel file to understand its structure and content"""
    try:
        # Read the Excel file
        excel_file = pd.ExcelFile(file_path)
        
        print("=== EXCEL FILE ANALYSIS ===")
        print(f"File: {file_path}")
        print(f"Sheet names: {excel_file.sheet_names}")
        print()
        
        # Analyze each sheet
        for sheet_name in excel_file.sheet_names:
            print(f"--- SHEET: {sheet_name} ---")
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            
            print(f"Shape: {df.shape} (rows, columns)")
            print(f"Columns: {list(df.columns)}")
            print()
            
            # Show first few rows
            print("First 5 rows:")
            print(df.head())
            print()
            
            # Show data types
            print("Data types:")
            print(df.dtypes)
            print()
            
            # Show basic statistics for numeric columns
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 0:
                print("Basic statistics for numeric columns:")
                print(df[numeric_cols].describe())
                print()
            
            # Check for missing values
            missing_values = df.isnull().sum()
            if missing_values.sum() > 0:
                print("Missing values:")
                print(missing_values[missing_values > 0])
                print()
            
            print("=" * 50)
            print()
        
        return excel_file.sheet_names, df
        
    except Exception as e:
        print(f"Error analyzing Excel file: {e}")
        return None, None

if __name__ == "__main__":
    file_path = "Project.xlsx"
    if os.path.exists(file_path):
        sheet_names, sample_df = analyze_excel_file(file_path)
    else:
        print(f"File {file_path} not found!")

