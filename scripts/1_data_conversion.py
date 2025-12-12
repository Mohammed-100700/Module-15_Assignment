import pandas as pd
from sqlalchemy import create_engine
import os
import re

def create_db_folders():
    """Creates the data/ and databases/ directories if they don't exist."""
    os.makedirs('data', exist_ok=True)
    os.makedirs('databases', exist_ok=True)
    print("✅ Created data/ and databases/ directories.")

def convert_csv_to_sqlite():
    """Reads CSVs, cleans column names, and writes them to SQLite databases."""
    
    # Mapping: (CSV filename, DB filename, Table name)
    datasets = [
        ("heart.csv", "heart_disease.db", "heart_data"),
        ("cancer.csv", "cancer.db", "cancer_data"),
        ("diabetes.csv", "diabetes.db", "diabetes_data"),
    ]

    print("\n--- Starting Task 1: Converting CSVs to SQLite DBs ---")
    
    for csv_file, db_name, table_name in datasets:
        csv_path = os.path.join('data', csv_file)
        db_path = os.path.join('databases', db_name)

        if not os.path.exists(csv_path):
            print(f"⚠️ Warning: {csv_path} not found. Skipping {db_name}.")
            continue

        try:
            # 1. Load the data
            df = pd.read_csv(csv_path)

            # 2. Clean up column names for SQL compatibility
            def clean_col_name(col):
                # Convert to snake_case, remove special characters
                col = col.lower().strip()
                col = re.sub(r'\s+', '_', col)
                col = re.sub(r'[^0-9a-z_]', '', col)
                return col
            
            df.columns = [clean_col_name(col) for col in df.columns]

            # 3. Create the SQLite engine and write to DB
            engine = create_engine(f'sqlite:///{db_path}')
            df.to_sql(table_name, engine, if_exists='replace', index=False)
            print(f"✅ Created {db_name} with table '{table_name}'. Saved to databases/.")

        except Exception as e:
            print(f"❌ Error processing {csv_file}: {e}")

    print("\n--- Task 1 Complete ---")

if __name__ == "__main__":
    # YOU MUST FIRST PLACE YOUR DOWNLOADED CSV FILES (e.g., heart.csv) into the data/ folder.
    create_db_folders()
    convert_csv_to_sqlite()