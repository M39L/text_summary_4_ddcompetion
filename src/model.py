from transformers import pipeline, AutoTokenizer
import torch

MODEL_NAME = "facebook/bart-large-cnn"

def load_summarizer():
    device = 0 if torch.cuda.is_available() else -1
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    return pipeline(
        "summarization",
        model=MODEL_NAME,
        tokenizer=tokenizer,
        device=device
    )
