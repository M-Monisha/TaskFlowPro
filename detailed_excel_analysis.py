import pandas as pd
import numpy as np
import os

def detailed_excel_analysis(file_path):
    """Perform detailed analysis of Excel file with different reading strategies"""
    try:
        print("=== DETAILED EXCEL FILE ANALYSIS ===")
        print(f"File: {file_path}")
        print()
        
        # Try different reading strategies
        strategies = [
            ("Default", {}),
            ("Header=0", {"header": 0}),
            ("Header=1", {"header": 1}),
            ("Header=None", {"header": None}),
            ("Skip first 3 rows", {"skiprows": 3}),
            ("Skip first 5 rows", {"skiprows": 5}),
        ]
        
        excel_file = pd.ExcelFile(file_path)
        print(f"Sheet names: {excel_file.sheet_names}")
        print()
        
        for sheet_name in excel_file.sheet_names:
            print(f"--- ANALYZING SHEET: {sheet_name} ---")
            
            for strategy_name, params in strategies:
                print(f"\n--- Strategy: {strategy_name} ---")
                try:
                    df = pd.read_excel(file_path, sheet_name=sheet_name, **params)
                    
                    print(f"Shape: {df.shape}")
                    print(f"Columns: {list(df.columns)}")
                    
                    # Show first few rows with actual data
                    print("First 10 rows:")
                    print(df.head(10))
                    
                    # Check if we have meaningful data
                    non_null_count = df.count().sum()
                    print(f"Total non-null values: {non_null_count}")
                    
                    if non_null_count > 0:
                        print("This strategy shows meaningful data!")
                        print("=" * 50)
                        return df, sheet_name, strategy_name
                    
                except Exception as e:
                    print(f"Error with strategy {strategy_name}: {e}")
            
            print("=" * 50)
        
        # If no strategy worked well, return the first one
        df = pd.read_excel(file_path, sheet_name=excel_file.sheet_names[0])
        return df, excel_file.sheet_names[0], "default"
        
    except Exception as e:
        print(f"Error analyzing Excel file: {e}")
        return None, None, None

def analyze_data_content(df):
    """Analyze the content of the dataframe"""
    print("\n=== DATA CONTENT ANALYSIS ===")
    
    # Try to identify the structure
    print("Looking for patterns in the data...")
    
    # Check each column for patterns
    for col in df.columns:
        print(f"\nColumn '{col}':")
        non_null_values = df[col].dropna()
        if len(non_null_values) > 0:
            print(f"  Non-null values: {len(non_null_values)}")
            print(f"  Sample values: {non_null_values.head().tolist()}")
            print(f"  Data type: {df[col].dtype}")
        else:
            print("  All values are null")
    
    # Look for potential headers in the data
    print("\nLooking for potential headers in the data...")
    for idx, row in df.iterrows():
        if idx < 10:  # Check first 10 rows
            non_null_in_row = row.dropna()
            if len(non_null_in_row) > 0:
                print(f"Row {idx}: {non_null_in_row.tolist()}")

if __name__ == "__main__":
    file_path = "Project.xlsx"
    if os.path.exists(file_path):
        df, sheet_name, strategy = detailed_excel_analysis(file_path)
        if df is not None:
            analyze_data_content(df)
    else:
        print(f"File {file_path} not found!")

