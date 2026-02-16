import pandas as pd
from sentence_transformers import SentenceTransformer
import xgboost as xgb
from sklearn.metrics import r2_score

def train():
    df = pd.read_csv("data/processed/master_aligned_data.csv")
    model_st = SentenceTransformer('all-MiniLM-L6-v2')
    X = model_st.encode(df['llm_nutrition'].tolist())
    y = df['danger_score'].values
    
    reg = xgb.XGBRegressor(n_estimators=100)
    reg.fit(X, y)
    
    df['risk_score'] = reg.predict(X)
    report = df.groupby('meal').agg({'risk_score':'mean', 'max_g':'mean'})
    report['Category'] = report['max_g'].apply(lambda x: 'RED' if x > 140 else 'GREEN')
    report.to_csv("data/outputs/Final_Food_Risk_Report.csv")

if __name__ == "__main__":
    train()