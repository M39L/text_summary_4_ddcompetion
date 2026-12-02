# Document Summarization Baseline

A Python batch-inference experiment using the pretrained `facebook/bart-large-cnn` model through Hugging Face Transformers. It reads documents from CSV, summarizes token-based chunks, and exports predictions. No fine-tuning is performed.

## Pipeline

1. Read `paper_id` and `text` columns from `data/test_features.csv`.
2. Select CUDA when available, otherwise CPU.
3. Split text into token-based chunks and process up to the first six chunks.
4. Skip chunks shorter than 80 whitespace-separated words; generate summaries with `do_sample=False`.
5. Concatenate chunk summaries and retain up to 180 words. When none are generated, use the first 500 characters of the first chunk.
6. Write `paper_id` and `summary` to `submission.csv`; rows with missing text are skipped.

## Setup and run

```bash
git clone https://github.com/M39L/text_summary_4_ddcompetion.git
cd text_summary_4_ddcompetion
python -m venv .venv
```

Activate `.venv` for your shell, then run from the repository root:

```bash
python -m pip install -r requirements.txt
python -m src.inference
```

Download the relevant dataset under its original terms and place the input file at `data/test_features.csv`. Model weights are downloaded on the first run; memory and runtime depend on the input and hardware.

## Structure

- `src/model.py`: pretrained model loading and CPU/CUDA selection.
- `src/chunking.py`: token-based chunking.
- `src/summarize.py`: chunk inference, fallback, and output truncation.
- `src/inference.py`: CSV input and batch output.

## Scope and limitations

This is an exploratory baseline, not a validated production summarizer. The repository does not establish summarization quality through a reproducible benchmark or human evaluation. The six-chunk limit can omit later content; concatenation and truncation can lose context, and model-generated summaries can contain unsupported statements. The fallback is an excerpt, not a generated summary.

Potential follow-up work includes a held-out evaluation set, comparison against an extractive baseline, factuality checks, and tests for empty or malformed inputs. These are not implemented capabilities.

## Data and model terms

Competition data is not redistributed. The pretrained model and datasets remain subject to their respective licenses and usage terms.