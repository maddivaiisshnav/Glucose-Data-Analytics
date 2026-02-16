import os
import pandas as pd
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, pipeline

# Setup Local LLM (Mistral-7B)
model_id = "mistralai/Mistral-7B-Instruct-v0.2"
quant_config = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16)

tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, quantization_config=quant_config, device_map="auto")
pipe = pipeline("text-generation", model=model, tokenizer=tokenizer)

def get_nutrition(text):
    prompt = f"<s>[INST] Analyze food: '{text}'. Return ONLY: Ingredients: [list], Carbs: [number]g [/INST]"
    out = pipe(prompt, max_new_tokens=60, do_sample=False)
    return out[0]['generated_text'].split('[/INST]')[-1].strip()

def enrich_diaries():
    PROCESSED_DIR = "data/processed/"
    files = [f for f in os.listdir(PROCESSED_DIR) if 'diary_clean.csv' in f]
    for f in files:
        df = pd.read_csv(os.path.join(PROCESSED_DIR, f))
        col = [c for c in df.columns if any(k in c for k in ['food', 'content', 'raw'])][0]
        df['llm_nutrition'] = df[col].apply(lambda x: get_nutrition(str(x)))
        df.to_csv(os.path.join(PROCESSED_DIR, f.replace('clean', 'enriched')), index=False)

if __name__ == "__main__":
    enrich_diaries()