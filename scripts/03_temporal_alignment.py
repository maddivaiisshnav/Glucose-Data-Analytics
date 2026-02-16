import pandas as pd
import os
import re
from datetime import datetime, timedelta

DATA_DIR = "data/processed/"

def extract_dt(text):
    d = re.search(r'(\d{1,2}/\d{1,2}/\d{2,4})', str(text))
    t = re.search(r'(\d{1,2}:\d{2}\s?[ap]m)', str(text), re.I)
    if d and t:
        return datetime.strptime(f"{d.group(1)} {t.group(1).replace(' ','')}", "%m/%d/%y %I:%M%p")
    return None

def align():
    master = []
    enriched = [f for f in os.listdir(DATA_DIR) if 'enriched.csv' in f]
    for f in enriched:
        pid = f.split('_')[0]
        df_d = pd.read_csv(os.path.join(DATA_DIR, f))
        df_g = pd.read_csv(os.path.join(DATA_DIR, f"{pid}_glucose_clean.csv"))
        
        t_col = [c for c in df_g.columns if 'time' in c][0]
        v_col = [c for c in df_g.columns if 'value' in c][0]
        df_g[t_col] = pd.to_datetime(df_g[t_col])
        df_g[v_col] = pd.to_numeric(df_g[v_col], errors='coerce')
        df_g = df_g.dropna().sort_values(t_col)

        for _, meal in df_d.iterrows():
            m_start = extract_dt(meal.iloc[0]) 
            if not m_start: continue
            
            window = df_g[(df_g[t_col] >= m_start) & (df_g[t_col] <= m_start + timedelta(minutes=120))]
            if not window.empty:
                max_g = window[v_col].max()
                dur = len(window[window[v_col] > 140]) * 5
                master.append({
                    'pid': pid, 'meal': meal.iloc[0], 'max_g': max_g, 
                    'danger_score': max_g * dur, 'llm_nutrition': meal['llm_nutrition']
                })
    pd.DataFrame(master).to_csv(f"{DATA_DIR}master_aligned_data.csv", index=False)

if __name__ == "__main__":
    align()