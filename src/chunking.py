def chunk_text_by_tokens(text, tokenizer, max_tokens=700):
    tokens = tokenizer.encode(text, truncation=False)
    return [
        tokenizer.decode(tokens[i:i + max_tokens], skip_special_tokens=True)
        for i in range(0, len(tokens), max_tokens)
    ]
