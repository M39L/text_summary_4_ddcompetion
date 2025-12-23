import pandas as pd
from tqdm import tqdm

from src.model import load_summarizer
from src.summarize import summarize_document


def run(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    summarizer = load_summarizer()

    predictions = []

    for _, row in tqdm(df.iterrows(), total=len(df)):
        if pd.notna(row["text"]):
            predictions.append({
                "paper_id": row["paper_id"],
                "summary": summarize_document(row["text"], summarizer)
            })

    pd.DataFrame(predictions).to_csv(output_csv, index=False)

if __name__ == "__main__":
    run("data/test_features.csv", "submission.csv")
