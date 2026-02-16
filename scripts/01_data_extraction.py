import os
import pandas as pd
from docx import Document

GLUCOSE_RAW = "data/raw/glucose/"
DIARY_RAW = "data/raw/diary/"
PROCESSED_DIR = "data/processed/"
os.makedirs(PROCESSED_DIR, exist_ok=True)

def extract_from_word(file_path):
    doc = Document(file_path)
    content = [p.text for p in doc.paragraphs if p.text.strip()]
    for table in doc.tables:
        for row in table.rows:
            content.append(" | ".join(cell.text.strip() for cell in row.cells))
    return pd.DataFrame(content, columns=['raw_content'])

def clean_column_names(df):
    df.columns = [str(c).strip().replace(' ', '_').lower() for c in df.columns]
    return df

def run_etl():
    print("Starting ETL Pipeline...")
    # Process Glucose 2201-2230
    for pid in range(2201, 2231):
        p_folder = os.path.join(GLUCOSE_RAW, str(pid))
        if os.path.exists(p_folder):
            for f in os.listdir(p_folder):
                if f.endswith(('.csv', '.xlsx')):
                    df = pd.read_csv(os.path.join(p_folder, f), skiprows=12)
                    df = clean_column_names(df)
                    df.to_csv(f"{PROCESSED_DIR}{pid}_glucose_clean.csv", index=False)

    # Process Diaries 2210-2230
    for pid in range(2210, 2231):
        p_folder = os.path.join(DIARY_RAW, str(pid))
        if os.path.exists(p_folder):
            for f in os.listdir(p_folder):
                path = os.path.join(p_folder, f)
                df = pd.read_excel(path) if f.endswith('.xlsx') else extract_from_word(path)
                df = clean_column_names(df)
                df.to_csv(f"{PROCESSED_DIR}{pid}_diary_clean.csv", index=False)

if __name__ == "__main__":
    run_etl()