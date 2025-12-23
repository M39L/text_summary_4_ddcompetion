from src.chunking import chunk_text_by_tokens

def summarize_document(text, summarizer):
    tokenizer = summarizer.tokenizer
    chunks = chunk_text_by_tokens(text, tokenizer)

    summaries = []
    for chunk in chunks[:6]:
        if len(chunk.split()) < 80:
            continue

        summary = summarizer(
            chunk,
            max_length=140,
            min_length=60,
            do_sample=False
        )[0]["summary_text"]

        summaries.append(summary)

    if not summaries:
        return chunks[0][:500]

    final = " ".join(summaries)
    return " ".join(final.split()[:180])
