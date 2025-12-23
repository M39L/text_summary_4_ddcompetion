# Document Summarization Project

This repository contains a simple document summarization pipeline created for a
DrivenData-style competition.

The project focuses on loading documents from CSV files, generating summaries,
and producing a valid submission file. Prompt engineering and advanced model
configuration are intentionally out of scope at this stage.

---

## Project Goals

- Load competition documents from CSV files
- Generate one-paragraph summaries
- Produce a valid submission file

---

## Project Structure

.
├── data/
│   ├── .gitkeep
│   └── data_features.csv
├── src/
│   ├── chunking.py
│   ├── inference.py
│   ├── model.py
│   ├── summarize.py
│   └── __init__.py
├── requirements.txt
└── README.md

---

## Data

Competition data is **not included** in this repository.

### Required file

- `test_features.csv`

### How to add the data

1. Download `test_features.csv` from the DrivenData competition page
2. Place it into the `data/` directory:

data/test_features.csv

The `.gitkeep` file ensures the `data/` directory exists in the repository.

---

## Installation

### 1. Clone the repository

git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

### 2. Create a virtual environment (recommended)

python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate    # Windows

### 3. Install dependencies

pip install -r requirements.txt

---

## Usage

### Generate summaries

python src/summarize.py data/test_features.csv submission.csv

This script:
- Reads documents from `test_features.csv`
- Generates a summary for each document using default model behavior
- Saves results to `submission.csv`

---


---

## Model Behavior

- Summarization is performed using default model settings
- No explicit prompt templates are defined
- No manual prompt engineering is applied
- Model configuration may change during experimentation

---

## Notes

- Dataset files are intentionally excluded from Git
- The repository is focused on learning and experimentation
- The codebase is expected to evolve during the competition
![Leaderboard Screenshot](competition_results/placement.png)
---

## License

This project is provided for educational and research purposes only.

---

