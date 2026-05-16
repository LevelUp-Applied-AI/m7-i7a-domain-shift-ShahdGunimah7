"""
Module 7 Week A — Integration Task: Domain-Shift Analysis.
"""

import os

import pandas as pd
import torch
from dotenv import load_dotenv
from transformers import AutoModelForSequenceClassification, AutoTokenizer


def load_classifier(model_hub_id: str):
    """
    Load model and tokenizer from Hugging Face Hub.

    Returns (model, tokenizer).
    """
    model = AutoModelForSequenceClassification.from_pretrained(model_hub_id)
    tokenizer = AutoTokenizer.from_pretrained(model_hub_id)

    model.eval()

    return model, tokenizer


def predict(text: str, model, tokenizer):
    """
    Predict label and probability for a single string.

    Returns (predicted_label_name, predicted_probability).
    """
    inputs = tokenizer(
        str(text),
        truncation=True,
        max_length=128,
        return_tensors="pt",
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = torch.softmax(outputs.logits, dim=-1)

    predicted_index = torch.argmax(probabilities, dim=-1).item()
    predicted_probability = probabilities[0][predicted_index].item()

    predicted_label = model.config.id2label[predicted_index]

    return predicted_label, float(predicted_probability)


def apply_to_corpus(csv_path: str, model_hub_id: str, output_path: str) -> None:
    """
    Read corpus CSV and write predictions.
    """
    model, tokenizer = load_classifier(model_hub_id)

    df = pd.read_csv(csv_path)

    rows = []

    for _, row in df.iterrows():
        text = row["text"]

        predicted_label, predicted_probability = predict(text, model, tokenizer)

        rows.append(
            {
                "article_id": row["article_id"],
                "text_excerpt": str(text)[:200],
                "predicted_label": predicted_label,
                "predicted_probability": predicted_probability,
            }
        )

    output_df = pd.DataFrame(
        rows,
        columns=[
            "article_id",
            "text_excerpt",
            "predicted_label",
            "predicted_probability",
        ],
    )

    output_df.to_csv(output_path, index=False)


def main() -> None:
    """Read env vars; orchestrate."""
    load_dotenv()

    model_hub_id = os.environ.get("MODEL_HUB_ID")
    if not model_hub_id:
        raise SystemExit(
            "MODEL_HUB_ID is not set. Either set it in your environment or copy "
            ".env.example to .env and fill in your Hugging Face Hub model id."
        )

    corpus_path = os.environ.get("CORPUS_PATH", "data/tech_news_articles.csv")
    output_path = os.environ.get("OUTPUT_PATH", "predictions.csv")

    apply_to_corpus(corpus_path, model_hub_id, output_path)
    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()