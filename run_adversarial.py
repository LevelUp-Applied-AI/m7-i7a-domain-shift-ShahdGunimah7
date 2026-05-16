import pandas as pd
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification


def load_model(model_path: str = "Shahdgunimah7/m7-app-review-sentiment"):
    """Load model and tokenizer from Hugging Face."""
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    model.eval()
    return model, tokenizer


def normalize_label(label: str) -> str:
    label = str(label).lower()

    if "positive" in label or label in ["label_2", "2"]:
        return "positive"
    if "neutral" in label or label in ["label_1", "1"]:
        return "neutral"
    if "negative" in label or label in ["label_0", "0"]:
        return "negative"

    return label


def predict(text: str, model, tokenizer):
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = torch.softmax(outputs.logits, dim=1)[0]
    predicted_id = int(torch.argmax(probabilities).item())

    predicted_label = model.config.id2label[predicted_id]
    predicted_probability = float(probabilities[predicted_id].item())

    return normalize_label(predicted_label), predicted_probability


def run_against_set(adv_csv_path: str, model, tokenizer) -> pd.DataFrame:
    """
    Run the model on every row of adv_csv_path.
    Returns original columns plus predicted_label, predicted_probability, correct.
    """
    df = pd.read_csv(adv_csv_path)

    predicted_labels = []
    predicted_probabilities = []
    correct_values = []

    for _, row in df.iterrows():
        predicted_label, predicted_probability = predict(
            row["text"],
            model,
            tokenizer
        )

        expected_label = normalize_label(row["expected_label"])

        predicted_labels.append(predicted_label)
        predicted_probabilities.append(predicted_probability)
        correct_values.append(predicted_label == expected_label)

    df["predicted_label"] = predicted_labels
    df["predicted_probability"] = predicted_probabilities
    df["correct"] = correct_values

    return df


def main() -> None:
    """Run adversarial evaluation and write results.csv."""
    model, tokenizer = load_model()

    results_df = run_against_set(
        "adversarial_set.csv",
        model,
        tokenizer
    )

    results_df.to_csv("results.csv", index=False)

    overall_accuracy = results_df["correct"].mean()

    print("Saved results.csv")
    print(f"Overall accuracy: {overall_accuracy:.2%}")
    print()
    print("Per-category accuracy:")
    print(results_df.groupby("hypothesis_category")["correct"].mean())


if __name__ == "__main__":
    main()