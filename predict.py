from functools import lru_cache
from pathlib import Path

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

from .preprocess import clean_article

LOCAL_MODEL = Path(__file__).resolve().parent.parent / "t5-final"

HUB_MODEL = "final_project_route/t5-summarizer"


@lru_cache(maxsize=1)
def load_model():
    source = str(LOCAL_MODEL) if LOCAL_MODEL.is_dir() else HUB_MODEL

    tokenizer = AutoTokenizer.from_pretrained(source)
    model = AutoModelForSeq2SeqLM.from_pretrained(source)
    model.eval()

    return tokenizer, model


def summarize_text(text):
    text = clean_article(text or "")
    if not text:
        raise ValueError("Please enter an article to summarize.")

    tokenizer, model = load_model()

    inputs = tokenizer(
        "summarize: " + text,
        return_tensors="pt",
        max_length=512,
        truncation=True,
    )

    with torch.inference_mode():
        summary_ids = model.generate(
            **inputs,
            max_new_tokens=128,
            num_beams=4,
            no_repeat_ngram_size=3,
            early_stopping=True,
        )

    return tokenizer.decode(summary_ids[0], skip_special_tokens=True)